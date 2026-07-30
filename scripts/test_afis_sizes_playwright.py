#!/usr/bin/env python3
"""Test Afis sizes with Playwright browser automation"""

import asyncio
import re
import json
from playwright.async_api import async_playwright

# Size configurations to test
SIZES = [
    {'ebat': '6', 'name': '19.5 x 27 cm'},
    {'ebat': '7', 'name': '21 x 30 cm (A4)'},
    {'ebat': '8', 'name': '24 x 34 cm'},
    {'ebat': '9', 'name': '30 x 42 cm (Baseline)'},
    {'ebat': '10', 'name': '34 x 48 cm'},
    {'ebat': '11', 'name': '31.5 x 68 cm'}
]

# Base parameters (constant across all tests)
BASE_PARAMS = {
    'adet': '2500',
    'baskitipi': '2',  # Double Side
    'kagitcinsi': '2',  # Mat Kuşe
    'kagitgramaj': '135',
    'selefon': '0',
    'uygulama': '0',
    'cilttipi': '1'
}


def parse_price(text):
    """Parse price from Turkish format (1.234,56)"""
    if not text:
        return 0
    # Remove all dots and replace comma with dot
    cleaned = text.replace('.', '').replace(',', '.')
    try:
        return float(cleaned)
    except ValueError:
        return 0


async def test_size(page, size_config):
    """Test a single size configuration"""
    ebat = size_config['ebat']
    name = size_config['name']

    print(f"\nTesting ebat={ebat} ({name})...")

    # Fill form with base parameters plus size
    params = {**BASE_PARAMS, 'ebat': ebat}

    # Fill each form field
    for field_name, value in params.items():
        try:
            # Try select element first
            select = await page.query_selector(f'select[name="{field_name}"]')
            if select:
                await select.select_option(value)
                continue

            # Try input element
            input_el = await page.query_selector(f'input[name="{field_name}"]')
            if input_el:
                await input_el.fill(value)
                continue

            # Try by ID
            by_id = await page.query_selector(f'#{field_name}')
            if by_id:
                tag_name = await by_id.evaluate('el => el.tagName')
                if tag_name == 'SELECT':
                    await by_id.select_option(value)
                else:
                    await by_id.fill(value)
        except Exception as e:
            print(f"  Warning: Could not set {field_name} to {value}: {e}")

    # Wait a bit for any dynamic updates
    await asyncio.sleep(0.5)

    # Find and click the calculate button
    try:
        button = await page.query_selector('button[type="submit"], input[type="submit"]')
        if button:
            await button.click()
    except Exception as e:
        print(f"  Warning: Could not click calculate button: {e}")

    # Wait for results
    await asyncio.sleep(2)

    # Extract pricing data
    pricing = {}

    # Try to find the general total
    try:
        genel_tutar = await page.wait_for_selector('#geneltutar', timeout=5000)
        if genel_tutar:
            pricing['nakittutar'] = parse_price(await genel_tutar.inner_text())
    except:
        pass

    # Try to find individual pricing components in the results
    # Look for rows with labels and values
    try:
        rows = await page.query_selector_all('.row')
        for row in rows:
            try:
                # Get label
                label = await row.query_selector('.col-lg-7, .col-lg-8, .col-xs-7, label')
                value = await row.query_selector('.col-lg-4, .col-lg-5, .col-xs-5, [style*="text-align: right"]')

                if label and value:
                    label_text = await label.inner_text()
                    value_text = await value.inner_text()

                    label_lower = label_text.lower()
                    if 'kâğit' in label_lower or 'kagit' in label_lower:
                        pricing['kagittutar'] = parse_price(value_text)
                    elif 'baskı' in label_lower and 'tiraj' not in label_lower:
                        pricing['baskitutar'] = parse_price(value_text)
                    elif 'tiraj' in label_lower:
                        pricing['baskitirajtutar'] = parse_price(value_text)
                    elif 'mücellit' in label_lower or 'mucellit' in label_lower:
                        pricing['mucellittutar'] = parse_price(value_text)
            except:
                continue
    except:
        pass

    # Alternative: Try to find spans with specific IDs
    try:
        kagit_span = await page.query_selector('span[id*="kagit"]')
        if kagit_span:
            pricing['kagittutar'] = parse_price(await kagit_span.inner_text())

        baski_span = await page.query_selector('span[id*="baski"]')
        if baski_span:
            pricing['baskitutar'] = parse_price(await baski_span.inner_text())

        tiraj_span = await page.query_selector('span[id*="tiraj"]')
        if tiraj_span:
            pricing['baskitirajtutar'] = parse_price(await tiraj_span.inner_text())
    except:
        pass

    print(f"  Kâğıt Tutarı: {pricing.get('kagittutar', 'N/A')}")
    print(f"  Baskı Tutarı: {pricing.get('baskitutar', 'N/A')}")
    print(f"  Baskı Tiraj Tutarı: {pricing.get('baskitirajtutar', 'N/A')}")
    print(f"  Mücellit Tutarı: {pricing.get('mucellittutar', 'N/A')}")
    print(f"  Nakit Tutarı: {pricing.get('nakittutar', 'N/A')}")

    return {
        'size': name,
        'ebat': ebat,
        **pricing
    }


async def main():
    print("=" * 100)
    print("AFIS SIZE MULTIPLIER TEST (Playwright)")
    print("=" * 100)
    print("Base config: adet=2500, baskitipi=2, kagitcinsi=2, kagitgramaj=135")
    print("=" * 100)

    results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        )
        page = await context.new_page()

        try:
            # Navigate to Afis page
            print("Navigating to Afis page...")
            await page.goto('https://www.matbafix.com/afis-baski-fiyatlari', wait_until='networkidle')
            await asyncio.sleep(2)

            # Test each size
            for size_config in SIZES:
                result = await test_size(page, size_config)
                results.append(result)

        finally:
            await browser.close()

    # Calculate multipliers relative to ebat=9 (30x42cm)
    baseline = next((r for r in results if r['ebat'] == '9'), None)

    print("\n\n" + "=" * 100)
    print("SIZE COMPARISON TABLE (Multipliers relative to ebat=9)")
    print("=" * 100)

    if baseline:
        print(f"\n{'Size':<25} {'Kâğıt':>12} {'Baskı':>12} {'Tiraj':>12} {'Mücellit':>12} {'Nakit':>12} {'Nakit Mult':>12}")
        print("-" * 100)

        for r in results:
            kagit = r.get('kagittutar', 0)
            baski = r.get('baskitutar', 0)
            tiraj = r.get('baskitirajtutar', 0)
            mucellit = r.get('mucellittutar', 0)
            nakit = r.get('nakittutar', 0)

            kagit_mult = kagit / baseline.get('kagittutar', 1) if baseline.get('kagittutar') and kagit else 'N/A'
            baski_mult = baski / baseline.get('baskitutar', 1) if baseline.get('baskitutar') and baski else 'N/A'
            tiraj_mult = tiraj / baseline.get('baskitirajtutar', 1) if baseline.get('baskitirajtutar') and tiraj else 'N/A'
            mucellit_mult = mucellit / baseline.get('mucellittutar', 1) if baseline.get('mucellittutar') and mucellit else 'N/A'
            nakit_mult = nakit / baseline.get('nakittutar', 1) if baseline.get('nakittutar') and nakit else 'N/A'

            print(f"{r['size'][:24]:<25} {kagit:>12.2f} {baski:>12.2f} {tiraj:>12.2f} {mucellit:>12.2f} {nakit:>12.2f} {nakit_mult if isinstance(nakit_mult, str) else f'{nakit_mult:.2f}x':>12}")

    # Save results to JSON
    output_file = '/Users/sohail/Downloads/matbaafix-scrabing/data/afis_size_analysis.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\n" + "=" * 100)
    print(f"Results saved to: {output_file}")
    print("=" * 100)


if __name__ == '__main__':
    asyncio.run(main())
