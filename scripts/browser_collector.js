// Browser Console Script to Collect Pricing Data
// Run this on https://www.matbafix.com/[product-page] in browser console

(async function collectPricingData() {
    const products = [
        {name: 'Afiş', url: 'afis-baski-fiyatlari', hesap: 4},
        {name: 'Broşür', url: 'brosur-baski-fiyatlari', hesap: 5},
        {name: 'Antetli', url: 'antetli-baski-fiyatlari', hesap: 19},
        {name: 'Katalog', url: 'katalog-baski-fiyatlari', hesap: 1},
    ];

    const results = [];

    for (const product of products) {
        console.log(`Testing ${product.name}...`);

        // Visit the page
        window.location.href = `https://www.matbafix.com/${product.url}`;
        await new Promise(r => setTimeout(r, 2000));

        // Find and fill the form
        const form = document.querySelector('form[action*="hesapla"]');
        if (!form) {
            console.log(`No form found for ${product.name}`);
            continue;
        }

        // Select first valid option for each select
        form.querySelectorAll('select').forEach(select => {
            if (select.name && select.options.length > 1) {
                select.selectedIndex = 1;
                select.dispatchEvent(new Event('change'));
            }
        });

        // Trigger calculation
        await new Promise(r => setTimeout(r, 1000));

        // Get price
        const priceEl = document.getElementById('geneltutar');
        const price = priceEl ? priceEl.textContent.trim() : 'N/A';

        results.push({
            product: product.name,
            price: price,
            fields: Array.from(form.querySelectorAll('select[name]')).map(s => ({
                name: s.name,
                value: s.value
            }))
        });

        console.log(`${product.name}: ${price}`);
    }

    // Copy results to clipboard
    const resultsStr = JSON.stringify(results, null, 2);
    await navigator.clipboard.writeText(resultsStr);
    console.log('Results copied to clipboard!');
    console.log(resultsStr);

    return results;
})();
