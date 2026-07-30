import requests
import re
import json

COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526'
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'Origin': 'https://www.matbafix.com',
    'Referer': 'https://www.matbafix.com/afis-baski-fiyatlari',
}

# Base parameters for Afis (hesap=4)
BASE_PARAMS = {
    "ebat": "9",        # 30x42cm
    "baskitipi": "2",   # Double Side
    "kagitcinsi": "2",  # Mat Kuşe
    "kagitgramaj": "135",
    "selefon": "0",
    "uygulama": "0",
    "cilttipi": "1"
}

# Quantities to test
QUANTITIES = [500, 1000, 5000, 10000, 50000]


def clean_key(s):
    """Normalize Turkish characters for consistent keys."""
    s = s.lower()
    for k, v in {'â':'a', 'ı':'i', 'ğ':'g', 'ö':'o', 'ü':'u', 'ş':'s', 'ç':'c', 'i̇':'i'}.items():
        s = s.replace(k, v)
    return ''.join(c for c in s if c.isalnum())


def parse_response(html, adet):
    """Parse the HTML response and extract pricing components."""
    if html.strip() == 'uyeerror':
        return {'error': 'Session expired'}
    if html.strip() == 'Yetkisiz kaynak':
        return {'error': 'Unauthorized source'}

    prices = {'adet': adet}

    # Parse rows
    rows = html.split('<div class="row')
    for row in rows:
        # Match label
        label_match = re.search(r'class="col-lg-[78] col-xs-7">\s*([^:<]+?)\s*[:]?\s*</div>', row)
        # Match value (try multiple patterns)
        value_match = (
            re.search(r'style="text-align: right;"\s*>\s*(?:<span[^>]*>)?\s*([0-9.,]+)', row) or
            re.search(r'style="text-align: right;"\s*>\s*([0-9.,]+)', row) or
            re.search(r'<span id="[^"]+">([0-9.,]+)', row)
        )
        if label_match and value_match:
            label = label_match.group(1).strip()
            val = float(value_match.group(1).replace('.', '').replace(',', '.'))
            prices[clean_key(label)] = val

    # Extract totals
    match_genel = re.search(r'id="geneltutar"[^>]*>([0-9.,]+)', html)
    if match_genel:
        prices['nakit_toplam'] = float(match_genel.group(1).replace('.', '').replace(',', '.'))

    match_kk = re.search(r'K\.Kartı.*?([0-9.,]+)\s*<i', html, re.DOTALL) or re.search(r'K\.Kartı[^<]*>([0-9.,]+)', html)
    if match_kk:
        val = match_kk.group(1).replace('.', '').replace(',', '.')
        prices['kkarti_toplam'] = float(val)

    return prices


def calculate_unit_prices(prices):
    """Calculate unit prices for each component."""
    adet = prices.get('adet', 1)
    unit_prices = {'adet': adet}

    # Known component keys to track
    component_keys = [
        'baskifiyati', 'kagitfiyati', 'ciltfiyati', 'selefonfiyati',
        'fonislahfiyati', 'kalipfiyati', 'tasarimfiyati', 'kulfiyati',
        'nakliyefiyati', 'isfiyati'
    ]

    for key in component_keys:
        if key in prices:
            unit_prices[f'{key}_unit'] = prices[key] / adet

    # Calculate unit totals
    if 'nakit_toplam' in prices:
        unit_prices['nakit_unit'] = prices['nakit_toplam'] / adet
    if 'kkarti_toplam' in prices:
        unit_prices['kkarti_unit'] = prices['kkarti_toplam'] / adet

    return unit_prices


def main():
    results = []

    print("=" * 100)
    print("AFIS (hesap=4) VOLUME DISCOUNT ANALYSIS")
    print("=" * 100)
    print(f"Base config: ebat=9 (30x42cm), baskitipi=2 (Double Side), kagitcinsi=2 (Mat Kuşe),")
    print(f"             kagitgramaj=135, selefon=0, uygulama=0, cilttipi=1")
    print("=" * 100)

    # Create session and first visit the Afis page
    session = requests.Session()
    session.get('https://www.matbaafix.com/afis-baski-fiyatlari', headers=HEADERS)
    session.cookies.update(COOKIES)

    for adet in QUANTITIES:
        params = BASE_PARAMS.copy()
        params['adet'] = str(adet)

        try:
            r = session.post(
                'https://www.matbaafix.com/hesapla/hesap.php?hesap=4',
                headers=HEADERS,
                data=params,
                timeout=30
            )

            prices = parse_response(r.text, adet)

            if 'error' in prices:
                print(f"\nERROR for {adet} units: {prices['error']}")
                continue

            unit_prices = calculate_unit_prices(prices)
            results.append({'prices': prices, 'unit': unit_prices})

            # Print detailed breakdown for this quantity
            print(f"\n{'=' * 100}")
            print(f"QUANTITY: {adet:,} units")
            print(f"{'=' * 100}")

            # Print component amounts
            print("\n--- Component Amounts (Total) ---")
            for k, v in prices.items():
                if k not in ['adet', 'nakit_toplam', 'kkarti_toplam']:
                    print(f"  {k:<30}: {v:>12.2f} TL")

            # Print unit prices
            print("\n--- Component Amounts (Per Unit) ---")
            for k, v in unit_prices.items():
                if k not in ['adet']:
                    print(f"  {k:<30}: {v:>12.4f} TL")

            # Print totals
            print("\n--- Totals ---")
            print(f"  {'Nakit Tutarı (Cash)':<30}: {prices.get('nakit_toplam', 0):>12.2f} TL")
            print(f"  {'Nakit per unit':<30}: {unit_prices.get('nakit_unit', 0):>12.4f} TL")
            print(f"  {'K.Kartı Tutarı (Credit Card)':<30}: {prices.get('kkarti_toplam', 0):>12.2f} TL")
            print(f"  {'K.Kartı per unit':<30}: {unit_prices.get('kkarti_unit', 0):>12.4f} TL")

        except Exception as e:
            print(f"\nERROR for {adet} units: {e}")

    # Print summary comparison table
    print("\n\n")
    print("=" * 100)
    print("SUMMARY: UNIT PRICE COMPARISON ACROSS QUANTITIES")
    print("=" * 100)

    if results:
        # Table header
        print(f"\n{'Quantity':<15} {'Nakit Unit':>15} {'K.Kartı Unit':>15} {'Savings %':>15}")
        print("-" * 100)

        baseline_unit = results[0]['unit'].get('nakit_unit', 0)

        for r in results:
            adet = r['prices']['adet']
            nakit_unit = r['unit'].get('nakit_unit', 0)
            kk_unit = r['unit'].get('kkarti_unit', 0)
            savings_pct = ((baseline_unit - nakit_unit) / baseline_unit * 100) if baseline_unit > 0 else 0

            print(f"{adet:>15,} {nakit_unit:>15.4f} TL {kk_unit:>15.4f} TL {savings_pct:>14.2f}%")

        # Identify discount tiers
        print("\n" + "=" * 100)
        print("VOLUME DISCOUNT TIERS IDENTIFIED")
        print("=" * 100)

        prev_unit = results[0]['unit'].get('nakit_unit', 0)
        for i, r in enumerate(results[1:], 1):
            curr_unit = r['unit'].get('nakit_unit', 0)
            prev_adet = results[i-1]['prices']['adet']
            curr_adet = r['prices']['adet']

            if curr_unit < prev_unit:
                discount_pct = ((prev_unit - curr_unit) / prev_unit * 100)
                print(f"Tier {i}: {prev_adet:,} -> {curr_adet:,} units: {discount_pct:.2f}% discount per unit")
            else:
                print(f"Tier {i}: {prev_adet:,} -> {curr_adet:,} units: No additional discount")

    # Save results to JSON
    output_file = '/Users/sohail/Downloads/matbaafix-scrabing/data/afis_volume_analysis.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\nResults saved to: {output_file}")


if __name__ == '__main__':
    main()
