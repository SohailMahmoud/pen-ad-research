#!/usr/bin/env python3
"""
Test Afis sizes with Playwright - More robust version
This script properly handles form interactions and waits for AJAX responses
"""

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
    'baskitipi': '2',
    'kagitcinsi': '2',
    'kagitgramaj': '135',
    'selefon': '0',
    'uygulama': '0',
    'cilttipi': '1'
}


async def test_size(page, size_config, attempt=1):
    """Test a single size configuration with retry logic"""
    ebat = size_config['ebat']
    name = size_config['name']

    print(f"\nTesting ebat={ebat} ({name})...")

    # Reload page to ensure clean state
    await page.reload(wait_until='networkidle')
    await asyncio.sleep(1)

    # Use JavaScript to set form values
    result = await page.evaluate('''
    (params) => {
        function parsePrice(text) {
            if (!text) return 0;
            const cleaned = text.replace(/\\./g, '').replace(',', '.');
            return parseFloat(cleaned) || 0;
        }

        // Set form values
        for (const [key, value] of Object.entries(params)) {
            const select = document.querySelector(`select[name="${key}"]`);
            if (select) {
                select.value = value;
                select.dispatchEvent(new Event('change', {bubbles: true}));
                continue;
            }
        }

        // Wait a bit
        return new Promise(resolve => {
            setTimeout(() => {
                // Try to find and click submit button
                const form = document.querySelector('form[action*="hesap"]');
                if (form) {
                    const btn = form.querySelector('button[type="submit"]');
                    if (btn) btn.click();
                }

                // Wait for pricing to update
                setTimeout(() => {
                    const pricing = {};

                    // Get general total
                    const genelTutar = document.getElementById('geneltutar');
                    if (genelTutar) {
                        pricing.nakittutar = parsePrice(genelTutar.textContent);
                    }

                    // Look for all pricing components
                    const allElements = document.querySelectorAll('*');
                    allElements.forEach(el => {
                        const text = el.textContent || '';
                        const id = el.id || '';

                        if (id.includes('kagit')) {
                            pricing.kagittutar = pricing.kagittutar || parsePrice(text);
                        }
                        if (id.includes('baski') && !id.includes('tiraj')) {
                            pricing.baskitutar = pricing.baskitutar || parsePrice(text);
                        }
                        if (id.includes('tiraj')) {
                            pricing.baskitirajtutar = pricing.baskitirajtutar || parsePrice(text);
                        }
                        if (id.includes('mucellit')) {
                            pricing.mucellittutar = pricing.mucellittutar || parsePrice(text);
                        }
                    });

                    resolve(pricing);
                }, 1000);
            }, 100);
        });
    }
    ''', {**BASE_PARAMS, 'ebat': ebat})

    print(f"  Kâğıt Tutarı: {result.get('kagittutar', 'N/A')}")
    print(f"  Baskı Tutarı: {result.get('baskitutar', 'N/A')}")
    print(f"  Baskı Tiraj Tutarı: {result.get('baskitirajtutar', 'N/A')}")
    print(f"  Mücellit Tutarı: {result.get('mucellittutar', 'N/A')}")
    print(f"  Nakit Tutarı: {result.get('nakittutar', 'N/A')}")

    return {
        'size': name,
        'ebat': ebat,
        **result
    }


async def main():
    print("=" * 100)
    print("AFIS SIZE MULTIPLIER TEST (Playwright v3)")
    print("=" * 100)
    print("Base config: adet=2500, baskitipi=2, kagitcinsi=2, kagitgramaj=135")
    print("=" * 100)

    results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=500)
        context = await browser.new_context(
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            viewport={'width': 1280, 'height': 800}
        )
        page = await context.new_page()

        try:
            print("Navigating to Afis page...")
            await page.goto('https://www.matbafix.com/afis-baski-fiyatlari')
            await asyncio.sleep(2)

            print("Waiting for user to verify page is loaded...")
            print("If browser window doesn't show the Afis page, please wait...")

            # Wait for page to fully load
            await page.wait_for_load_state('networkidle')
            await asyncio.sleep(2)

            # Check if we're on the right page
            page_title = await page.title()
            print(f"Page title: {page_title}")

            # Test each size
            for i, size_config in enumerate(SIZES):
                print(f"\n{'='*60}")
                print(f"Test {i+1}/{len(SIZES)}")
                print(f"{'='*60}")

                result = await test_size(page, size_config)
                results.append(result)

                # Brief pause between tests
                await asyncio.sleep(1)

        finally:
            print("\nKeeping browser open for 5 seconds for inspection...")
            await asyncio.sleep(5)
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
