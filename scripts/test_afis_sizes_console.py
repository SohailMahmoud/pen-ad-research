#!/usr/bin/env python3
"""
Test Afis sizes using browser console script
This script generates JavaScript code to run in the browser console
"""

import json

SIZES = [
    {'ebat': '6', 'name': '19.5 x 27 cm'},
    {'ebat': '7', 'name': '21 x 30 cm (A4)'},
    {'ebat': '8', 'name': '24 x 34 cm'},
    {'ebat': '9', 'name': '30 x 42 cm (Baseline)'},
    {'ebat': '10', 'name': '34 x 48 cm'},
    {'ebat': '11', 'name': '31.5 x 68 cm'}
]

BASE_PARAMS = {
    'adet': '2500',
    'baskitipi': '2',
    'kagitcinsi': '2',
    'kagitgramaj': '135',
    'selefon': '0',
    'uygulama': '0',
    'cilttipi': '1'
}

javascript_code = '''
(async function testAfisSizes() {
    const sizes = ''' + json.dumps(SIZES) + ''';
    const baseParams = ''' + json.dumps(BASE_PARAMS) + ''';

    const results = [];

    function parsePrice(text) {
        if (!text) return 0;
        return parseFloat(text.replace(/\\./g, '').replace(',', '.'));
    }

    function extractPricing() {
        const pricing = {};

        // Get general total
        const genelTutar = document.getElementById('geneltutar');
        if (genelTutar) {
            pricing.nakittutar = parsePrice(genelTutar.textContent);
        }

        // Look for pricing rows
        document.querySelectorAll('.row, tr').forEach(row => {
            const label = row.querySelector('.col-lg-7, .col-lg-8, .col-xs-7, label, td:first-child');
            const value = row.querySelector('.col-lg-4, .col-lg-5, .col-xs-5, td:last-child, [style*="text-align: right"]');

            if (label && value) {
                const labelText = label.textContent.toLowerCase();
                const valueText = value.textContent;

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

        return pricing;
    }

    async function setAndCalculate(params) {
        // Set form values
        for (const [key, value] of Object.entries(params)) {
            const select = document.querySelector(`select[name="${key}"]`);
            if (select) {
                select.value = value;
                select.dispatchEvent(new Event('change', {bubbles: true}));
                continue;
            }

            const input = document.querySelector(`input[name="${key}"]`);
            if (input) {
                input.value = value;
                input.dispatchEvent(new Event('input', {bubbles: true}));
            }
        }

        // Trigger calculation
        await new Promise(r => setTimeout(r, 500));

        const form = document.querySelector('form');
        if (form) {
            form.dispatchEvent(new Event('submit', {bubbles: true}));
        }

        await new Promise(r => setTimeout(r, 1500));
        return extractPricing();
    }

    console.log('Testing Afis sizes...');

    for (const size of sizes) {
        console.log(`Testing ebat=${size.ebat} (${size.name})...`);

        const params = {...baseParams, ebat: size.ebat};
        const pricing = await setAndCalculate(params);

        results.push({
            size: size.name,
            ebat: size.ebat,
            ...pricing
        });

        console.log(`  Kâğıt: ${pricing.kagittutar || 'N/A'}`);
        console.log(`  Baskı: ${pricing.baskitutar || 'N/A'}`);
        console.log(`  Nakit: ${pricing.nakittutar || 'N/A'}`);
    }

    // Calculate multipliers
    const baseline = results.find(r => r.ebat === '9');

    console.log('\\n=== SIZE COMPARISON TABLE ===');
    if (baseline) {
        console.log(`\\n${'Size'.padEnd(25)} ${'Kâğıt'.padStart(10)} ${'Baskı'.padStart(10)} ${'Nakit'.padStart(10)} ${'Multiplier'.padStart(10)}`);
        console.log('-'.repeat(70));

        for (const r of results) {
            const mult = baseline.nakittutar ? (r.nakittutar / baseline.nakittutar).toFixed(2) + 'x' : 'N/A';
            console.log(`${r.size.padEnd(25)} ${(r.kagittutar || 0).toFixed(2).padStart(10)} ${(r.baskitutar || 0).toFixed(2).padStart(10)} ${(r.nakittutar || 0).toFixed(2).padStart(10)} ${mult.padStart(10)}`);
        }
    }

    // Copy to clipboard
    await navigator.clipboard.writeText(JSON.stringify(results, null, 2));
    console.log('\\nResults copied to clipboard!');
    console.log(JSON.stringify(results, null, 2));

    return results;
})();
'''

print("=" * 100)
print("AFIS SIZE TEST - BROWSER CONSOLE SCRIPT")
print("=" * 100)
print("\n1. Open https://www.matbafix.com/afis-baski-fiyatlari in your browser")
print("2. Open Developer Console (F12 or Cmd+Option+I)")
print("3. Paste and run the JavaScript code below")
print("4. Results will be displayed and copied to clipboard")
print("\n" + "=" * 100)
print("JAVASCRIPT CODE:")
print("=" * 100)
print(javascript_code)
print("\n" + "=" * 100)
print("\nOr save this script to a file:")
print(f"echo '{javascript_code}' > /tmp/afis_size_test.js")
print("=" * 100)

# Also save to file
with open('/tmp/afis_size_test.js', 'w') as f:
    f.write(javascript_code)

print(f"\nJavaScript code saved to: /tmp/afis_size_test.js")
print("You can copy it from there or paste directly into browser console.")
