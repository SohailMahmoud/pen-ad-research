// Browser Console Script to Test Afis Sizes
// Run this on https://www.matbafix.com/afis-baski-fiyatlari in browser console

(async function testAfisSizes() {
    // Size configurations to test
    const sizes = [
        {ebat: '6', name: '19.5 x 27 cm'},
        {ebat: '7', name: '21 x 30 cm (A4)'},
        {ebat: '8', name: '24 x 34 cm'},
        {ebat: '9', name: '30 x 42 cm (Baseline)'},
        {ebat: '10', name: '34 x 48 cm'},
        {ebat: '11', name: '31.5 x 68 cm'}
    ];

    // Base parameters (constant across all tests)
    const baseParams = {
        adet: '2500',
        baskitipi: '2',  // Double Side
        kagitcinsi: '2',  // Mat Kuşe
        kagitgramaj: '135',
        selefon: '0',
        uygulama: '0',
        cilttipi: '1'
    };

    const results = [];

    // Function to parse price text (Turkish format: 1.234,56)
    function parsePrice(text) {
        if (!text) return 0;
        return parseFloat(text.replace(/\./g, '').replace(',', '.'));
    }

    // Function to extract pricing from the page
    function extractPricing() {
        const pricing = {};

        // Try to find pricing rows in the results section
        const rows = document.querySelectorAll('.row, .pricing-row, tr');
        rows.forEach(row => {
            const label = row.querySelector('.col-lg-7, .col-lg-8, label, td:first-child');
            const value = row.querySelector('.col-lg-4, .col-lg-5, .price, td:last-child, [style*="text-align: right"]');

            if (label && value) {
                const labelText = label.textContent.trim();
                const valueText = value.textContent.trim();

                // Match key pricing components
                if (labelText.includes('Kâğıt')) pricing.kagittutar = parsePrice(valueText);
                else if (labelText.includes('Baskı') && !labelText.includes('Tiraj')) pricing.baskitutar = parsePrice(valueText);
                else if (labelText.includes('Tiraj')) pricing.baskitirajtutar = parsePrice(valueText);
                else if (labelText.includes('Mücellit')) pricing.mucellittutar = parsePrice(valueText);
            }
        });

        // Get totals
        const genelTutar = document.getElementById('geneltutar');
        if (genelTutar) {
            pricing.nakittutar = parsePrice(genelTutar.textContent);
        }

        // Alternative: Try to find spans with specific IDs
        const spans = document.querySelectorAll('span[id]');
        spans.forEach(span => {
            const id = span.id;
            const value = parsePrice(span.textContent);
            if (id.includes('kagit')) pricing.kagittutar = value;
            if (id.includes('baski')) pricing.baskitutar = value;
            if (id.includes('tiraj')) pricing.baskitirajtutar = value;
            if (id.includes('mucellit')) pricing.mucellittutar = value;
        });

        return pricing;
    }

    // Function to submit form and wait for results
    async function submitAndGetPricing(params) {
        const form = document.querySelector('form[action*="hesap"]');
        if (!form) return null;

        // Set form values
        for (const [key, value] of Object.entries(params)) {
            const input = form.querySelector(`[name="${key}"]`);
            if (input) {
                input.value = value;
                // Trigger change event for select elements
                if (input.tagName === 'SELECT') {
                    input.dispatchEvent(new Event('change', {bubbles: true}));
                }
            }
        }

        // Find and click submit/calculate button
        const submitBtn = form.querySelector('button[type="submit"], input[type="submit"], [onclick*="hesapla"]');
        if (submitBtn) {
            submitBtn.click();
        }

        // Wait for results to load
        await new Promise(r => setTimeout(r, 1500));

        return extractPricing();
    }

    console.log('='.repeat(80));
    console.log('AFIS SIZE MULTIPLIER TEST');
    console.log('='.repeat(80));
    console.log('Base config: adet=2500, baskitipi=2, kagitcinsi=2, kagitgramaj=135');
    console.log('='.repeat(80));

    for (const size of sizes) {
        console.log(`\nTesting ebat=${size.ebat} (${size.name})...`);

        const params = {...baseParams, ebat: size.ebat};
        const pricing = await submitAndGetPricing(params);

        if (pricing) {
            results.push({
                size: size.name,
                ebat: size.ebat,
                ...pricing
            });

            console.log(`  Kâğıt Tutarı: ${pricing.kagittutar || 'N/A'}`);
            console.log(`  Baskı Tutarı: ${pricing.baskitutar || 'N/A'}`);
            console.log(`  Baskı Tiraj Tutarı: ${pricing.baskitirajtutar || 'N/A'}`);
            console.log(`  Mücellit Tutarı: ${pricing.mucellittutar || 'N/A'}`);
            console.log(`  Nakit Tutarı: ${pricing.nakittutar || 'N/A'}`);
        } else {
            console.log('  Failed to extract pricing');
        }

        // Small delay between requests
        await new Promise(r => setTimeout(r, 500));
    }

    // Calculate multipliers relative to ebat=9 (30x42cm)
    const baseline = results.find(r => r.ebat === '9');

    console.log('\n\n' + '='.repeat(80));
    console.log('SIZE COMPARISON TABLE (Multipliers relative to ebat=9)');
    console.log('='.repeat(80));

    if (baseline) {
        console.log(`\n{'Size':<25} {'Kâğıt':>12} {'Baskı':>12} {'Tiraj':>12} {'Mücellit':>12} {'Nakit':>12} {'Nakit Mult':>12}`);
        console.log('-'.repeat(100));

        for (const r of results) {
            const kagitMult = baseline.kagittutar ? r.kagittutar / baseline.kagittutar : 'N/A';
            const baskiMult = baseline.baskitutar ? r.baskitutar / baseline.baskitutar : 'N/A';
            const tirajMult = baseline.baskitirajtutar ? r.baskitirajtutar / baseline.baskitirajtutar : 'N/A';
            const mucellitMult = baseline.mucellittutar ? r.mucellittutar / baseline.mucellittutar : 'N/A';
            const nakitMult = baseline.nakittutar ? r.nakittutar / baseline.nakittutar : 'N/A';

            console.log(`${r.size.substring(0, 24):<25} ${r.kagittutar || 0:>12.2f} ${r.baskitutar || 0:>12.2f} ${r.baskitirajtutar || 0:>12.2f} ${r.mucellittutar || 0:>12.2f} ${r.nakittutar || 0:>12.2f} ${typeof nakitMult === 'number' ? nakitMult.toFixed(2) + 'x' : nakitMult:>12}`);
        }
    }

    // Copy results to clipboard
    const resultsStr = JSON.stringify(results, null, 2);
    await navigator.clipboard.writeText(resultsStr);
    console.log('\n' + '='.repeat(80));
    console.log('Results copied to clipboard!');
    console.log('='.repeat(80));

    return results;
})();
