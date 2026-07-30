#!/usr/bin/env python3
"""Test Afis sizes with Playwright - using direct JavaScript evaluation"""

import asyncio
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


async def set_form_values(page, params):
    """Set all form values using JavaScript"""
    js = '''
    (params) => {
        // Set select values
        for (const [name, value] of Object.entries(params)) {
            const select = document.querySelector(`select[name="${name}"]`);
            if (select) {
                select.value = value;
                select.dispatchEvent(new Event('change', {bubbles: true}));
                continue;
            }

            // Try input
            const input = document.querySelector(`input[name="${name}"]`);
            if (input) {
                input.value = value;
                input.dispatchEvent(new Event('input', {bubbles: true}));
                continue;
            }

            // Try by ID
            const el = document.getElementById(name);
            if (el) {
                el.value = value;
                if (el.tagName === 'SELECT') {
                    el.dispatchEvent(new Event('change', {bubbles: true}));
                } else {
                    el.dispatchEvent(new Event('input', {bubbles: true}));
                }
            }
        }

        // Try to trigger calculation by clicking submit
        const form = document.querySelector('form[action*="hesap"]');
        if (form) {
            const submitBtn = form.querySelector('button[type="submit"], input[type="submit"]');
            if (submitBtn) {
                submitBtn.click();
            } else {
                form.dispatchEvent(new Event('submit', {bubbles: true}));
            }
        }

        // Alternative: trigger calculation if there's a specific function
        if (typeof hesapla === 'function') {
            hesapla();
        }

        return 'Form filled and submitted';
    }
    '''
    return await page.evaluate(js, params)


async def extract_pricing(page):
    """Extract pricing data using JavaScript"""
    js = '''
    () => {
        const pricing = {};

        // Function to parse Turkish price format
        function parsePrice(text) {
            if (!text) return 0;
            const cleaned = text.replace(/\./g, '').replace(',', '.');
            return parseFloat(cleaned) || 0;
        }

        // Try to get general total
        const genelTutar = document.getElementById('geneltutar');
        if (genelTutar) {
            pricing.nakittutar = parsePrice(genelTutar.textContent || genelTutar.innerText);
        }

        // Look for pricing rows
        const rows = document.querySelectorAll('.row, .pricing-row, tr');
        rows.forEach(row => {
            const label = row.querySelector('.col-lg-7, .col-lg-8, .col-xs-7, label, td:first-child');
            const value = row.querySelector('.col-lg-4, .col-lg-5, .col-xs-5, td:last-child, [style*="text-align: right"]');

            if (label && value) {
                const labelText = (label.textContent || label.innerText || '').toLowerCase();
                const valueText = value.textContent || value.innerText || '';

                if (labelText.includes('kâğit') || labelText.includes('kagit')) {
                    pricing.kagittutar = parsePrice(valueText);
                } else if (labelText.includes('baskı') && !labelText.includes('tiraj')) {
                    pricing.baskitutar = parsePrice(valueText);
                } else if (labelText.includes('tiraj')) {
                    pricing.baskitirajtutar = parsePrice(valueText);
                } else if (labelText.includes('mücellit') || labelText.includes('mucellit')) {
                    pricing.mucellittutar = parsePrice(valueText);
                }
            }
        });

        // Try spans with specific IDs
        document.querySelectorAll('span[id]').forEach(span => {
            const id = span.id.toLowerCase();
            const value = parsePrice(span.textContent || span.innerText);
            if (id.includes('kagit')) pricing.kagittutar = pricing.kagittutar || value;
            if (id.includes('baski')) pricing.baskitutar = pricing.baskitutar || value;
            if (id.includes('tiraj')) pricing.baskitirajtutar = pricing.baskitirajtutar || value;
            if (id.includes('mucellit')) pricing.mucellittutar = pricing.mucellittutar || value;
        });

        // Debug: return page HTML snippet
        pricing.debugHTML = document.body.innerHTML.substring(0, 2000);

        return pricing;
    }
    '''
    return await page.evaluate(js)


async def test_size(page, size_config):
    """Test a single size configuration"""
    ebat = size_config['ebat']
    name = size_config['name']

    print(f"\nTesting ebat={ebat} ({name})...")

    # Combine base params with current size
    params = {**BASE_PARAMS, 'ebat': ebat}

    # Set form values
    await set_form_values(page, params)

    # Wait for calculation
    await asyncio.sleep(2)

    # Extract pricing
    pricing = await extract_pricing(page)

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
    print("AFIS SIZE MULTIPLIER TEST (Playwright v2)")
    print("=" * 100)
    print("Base config: adet=2500, baskitipi=2, kagitcinsi=2, kagitgramaj=135")
    print("=" * 100)

    results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # Use headed mode to debug
        context = await browser.new_context(
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        )
        page = await context.new_page()

        try:
            # Navigate to Afis page
            print("Navigating to Afis page...")
            await page.goto('https://www.matbafix.com/afis-baski-fiyatlari', wait_until='networkidle')
            print("Page loaded, waiting 2 seconds...")
            await asyncio.sleep(2)

            # Get initial page structure
            initial_html = await page.evaluate('() => document.body.innerHTML.substring(0, 5000)')
            print(f"Initial page length: {len(initial_html)} chars")

            # Test each size
            for size_config in SIZES:
                result = await test_size(page, size_config)
                results.append(result)

                # Small delay between tests
                await asyncio.sleep(1)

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
