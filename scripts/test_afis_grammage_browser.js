// Browser Console Script to Test Afis (hesap=4) Grammage Multipliers
// Run this on https://www.matbaafix.com/afis-baski-fiyatlari in browser console

(async function testAfisGrammage() {
    const grammages = [90, 115, 135, 150, 170];
    const baseParams = {
        ebat: 9,        // 30x42cm
        adet: 2500,
        baskitipi: 2,   // Double Side
        kagitcinsi: 2,  // Mat Kuşe
        selefon: 0,
        uygulama: 0,
        cilttipi: 1
    };

    const results = [];

    for (const grammage of grammages) {
        console.log(`Testing grammage: ${grammage}gr...`);

        // Fill the form
        const form = document.querySelector('form[action*="hesapla"]');
        if (!form) {
            console.error('Form not found!');
            return;
        }

        // Set parameters
        if (form.elements['ebat']) form.elements['ebat'].value = baseParams.ebat;
        if (form.elements['adet']) form.elements['adet'].value = baseParams.adet;
        if (form.elements['baskitipi']) form.elements['baskitipi'].value = baseParams.baskitipi;
        if (form.elements['kagitcinsi']) form.elements['kagitcinsi'].value = baseParams.kagitcinsi;
        if (form.elements['kagitgramaj']) form.elements['kagitgramaj'].value = grammage;
        if (form.elements['selefon']) form.elements['selefon'].value = baseParams.selefon;
        if (form.elements['uygulama']) form.elements['uygulama'].value = baseParams.uygulama;
        if (form.elements['cilttipi']) form.elements['cilttipi'].value = baseParams.cilttipi;

        // Trigger change events and calculate
        form.querySelectorAll('select, input').forEach(el => {
            el.dispatchEvent(new Event('change', { bubbles: true }));
        });

        // Wait for calculation
        await new Promise(r => setTimeout(r, 1000));

        // Extract prices
        const result = {
            grammage: grammage,
            kagit_tutari: null,
            baski_tutari: null,
            nakit_tutari: null,
            kk_tutari: null,
            geneltutar: null
        };

        // Look for price elements - try multiple selectors
        const priceSelectors = [
            // Kâğıt Tutarı
            'span[id*="kagit"]',
            'span[id*="kagit"]',
            'div:contains("Kâğıt") + span',
            // Baskı Tutarı
            'span[id*="baski"]',
            // Nakit Tutarı
            'span[id*="nakit"]',
            // Genel Toplam
            '#geneltutar',
            'span[id="geneltutar"]'
        ];

        // Try to find elements by text content
        const allText = document.body.innerText;
        const regexKagit = /Kâğıt[:\s]+([0-9.,]+)\s*TL/;
        const regexBaski = /Baskı[:\s]+([0-9.,]+)\s*TL/;
        const regexNakit = /Nakit[:\s]+([0-9.,]+)\s*TL/;
        const regexGenel = /Genel[:\s]+([0-9.,]+)\s*TL/;
        const regexKK = /K\.Kartı[:\s]+([0-9.,]+)\s*TL/;

        const kagitMatch = allText.match(regexKagit);
        const baskiMatch = allText.match(regexBaski);
        const nakitMatch = allText.match(regexNakit);
        const genelMatch = allText.match(regexGenel);
        const kkMatch = allText.match(regexKK);

        if (kagitMatch) result.kagit_tutari = kagitMatch[1];
        if (baskiMatch) result.baski_tutari = baskiMatch[1];
        if (nakitMatch) result.nakit_tutari = nakitMatch[1];
        if (genelMatch) result.geneltutar = genelMatch[1];
        if (kkMatch) result.kk_tutari = kkMatch[1];

        // Also try to get from specific elements
        const genelEl = document.getElementById('geneltutar');
        if (genelEl) result.geneltutar = genelEl.textContent.trim();

        results.push(result);

        console.log(`  Result:`, result);
    }

    // Calculate multipliers relative to 135gr (baseline)
    const baseline = results.find(r => r.grammage === 135);
    if (baseline) {
        results.forEach(r => {
            const parsePrice = (str) => {
                if (!str) return null;
                return parseFloat(str.replace(/\./g, '').replace(',', '.'));
            };

            const kagit = parsePrice(r.kagit_tutari || r.geneltutar);
            const baselineKagit = parsePrice(baseline.kagit_tutari || baseline.geneltutar);

            if (kagit && baselineKagit) {
                r.multiplier_vs_135gr = (kagit / baselineKagit).toFixed(3);
            }
        });
    }

    // Display summary table
    console.log('\n=== GRAMMAGE COMPARISON SUMMARY ===');
    console.table(results);

    // Copy results to clipboard
    const resultsStr = JSON.stringify(results, null, 2);
    await navigator.clipboard.writeText(resultsStr);
    console.log('\nResults copied to clipboard!');
    console.log(resultsStr);

    return results;
})();
