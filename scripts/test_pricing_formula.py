#!/usr/bin/env python3
"""Test Matbaafix pricing API to reverse engineer formula"""

import requests
import re
import json

COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526'
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Content-Type': 'application/x-www-form-urlencoded',
    'X-Requested-With': 'XMLHttpRequest',
    'Referer': 'https://www.matbafix.com/insert-baski-fiyatlari'
}

BASE_URL = "https://www.matbafix.com/hesapla/hesap.php"


def parse_response(html):
    """Parse pricing response HTML"""
    prices = {}

    # Try various patterns for price components
    patterns = {
        'kagit_tutari': r'İç Sayfa Kâğıt Tutarı[^>]*>([0-9.,]+)',
        'baski_tutari': r'İç Sayfa Baskı Tutarı[^>]*>([0-9.,]+)',
        'kirim_tutari': r'Kırım Tutarı[^>]*>([0-9.,]+)',
        'genel_tutar': r'id="geneltutar"[^>]*>([0-9.,]+)',
        'kkarti_tutari': r'K\.Kartı.*?>([0-9.,]+)',
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, html)
        if match:
            val = match.group(1).replace('.', '').replace(',', '.')
            try:
                prices[key] = float(val)
            except:
                pass

    return prices


def calculate_price(params):
    """Submit calculation request"""
    response = requests.post(
        f"{BASE_URL}?hesap=3",
        data=params,
        cookies=COOKIES,
        headers=HEADERS,
        timeout=30
    )

    if response.status_code == 200:
        return parse_response(response.text), response.text
    return None, response.text


def format_results(results):
    """Format test results"""
    print("\n" + "="*80)
    print(f"{'Test':25} | {'Paper':>10} | {'Print':>10} | {'Folding':>10} | {'Total':>10}")
    print("="*80)

    for result in results:
        print(f"{result['name']:25} | {result.get('kagit_tutari', 0):>10.2f} | {result.get('baski_tutari', 0):>10.2f} | {result.get('kirim_tutari', 0):>10.2f} | {result.get('genel_tutar', 0):>10.2f}")


def main():
    base_params = {
        'ebat': '2',           # A5: 15x21cm
        'adet': '500',         # Will vary
        'icsayfaadet': '4',    # 4 pages
        'icsayfacinsi': '1',   # Parlak Kuşe (Glossy)
        'icsayfagramaji': '90', # 90 grammage
        'besrenk': '0',        # No foil
        'icsayfavernik': '0',  # No varnish
        'katalogcilt': '4',    # Tek Kırım (Single Fold)
        'grafiktutari2': '',
        'grafiktutari': '',
        'extratutari2': '',
        'extratutari': ''
    }

    all_results = []

    # Test 1: Quantity variations
    print("\n=== TEST 1: QUANTITY VARIATIONS ===")
    print("Testing: 100, 500, 1000, 2000, 5000, 10000 units")
    print("Fixed: A5, 4 pages, Glossy 90gr, Single Fold")

    quantities = ['100', '500', '1000', '2000', '5000', '10000']
    for qty in quantities:
        params = base_params.copy()
        params['adet'] = qty
        prices, raw = calculate_price(params)

        if prices:
            prices['name'] = f"Quantity: {qty}"
            all_results.append(prices)
            print(f"  {qty}: Total={prices.get('genel_tutar', 0):.2f} TL")

    # Test 2: Paper type variations
    print("\n=== TEST 2: PAPER TYPE VARIATIONS ===")
    print("Testing: Glossy, Matte, Uncoated")
    print("Fixed: A5, 500 units, 4 pages, 90gr, Single Fold")

    paper_types = {'1': 'Glossy', '2': 'Matte', '3': 'Uncoated'}
    for ptype, pname in paper_types.items():
        params = base_params.copy()
        params['adet'] = '500'
        params['icsayfacinsi'] = ptype
        prices, raw = calculate_price(params)

        if prices:
            prices['name'] = f"Paper: {pname}"
            all_results.append(prices)
            print(f"  {pname}: Total={prices.get('genel_tutar', 0):.2f} TL")

    # Test 3: Grammage variations
    print("\n=== TEST 3: GRAMMAGE VARIATIONS ===")
    print("Testing: 90, 115, 135, 150, 170, 200, 250 gr")
    print("Fixed: A5, 500 units, 4 pages, Glossy, Single Fold")

    grammages = ['90', '115', '135', '150', '170', '200', '250']
    for gram in grammages:
        params = base_params.copy()
        params['adet'] = '500'
        params['icsayfagramaji'] = gram
        prices, raw = calculate_price(params)

        if prices:
            prices['name'] = f"Grammage: {gram}gr"
            all_results.append(prices)
            print(f"  {gram}gr: Total={prices.get('genel_tutar', 0):.2f} TL")

    # Test 4: Page count variations
    print("\n=== TEST 4: PAGE COUNT VARIATIONS ===")
    print("Testing: 4, 8, 12, 16, 24, 32, 48 pages")
    print("Fixed: A5, 500 units, Glossy 90gr, Single Fold")

    page_counts = ['4', '8', '12', '16', '24', '32', '48']
    for pages in page_counts:
        params = base_params.copy()
        params['adet'] = '500'
        params['icsayfaadet'] = pages
        prices, raw = calculate_price(params)

        if prices:
            prices['name'] = f"Pages: {pages}"
            all_results.append(prices)
            print(f"  {pages} pages: Total={prices.get('genel_tutar', 0):.2f} TL")

    # Test 5: Size variations
    print("\n=== TEST 5: SIZE VARIATIONS ===")
    print("Testing: A5, A4, A3, custom sizes")
    print("Fixed: 500 units, 4 pages, Glossy 90gr, Single Fold")

    sizes = {'2': 'A5 (15x21)', '5': 'A4 (21x29.7)', '11': 'A3 (30x42)', '1': '13.5x19.5'}
    for ebat, sname in sizes.items():
        params = base_params.copy()
        params['ebat'] = ebat
        prices, raw = calculate_price(params)

        if prices:
            prices['name'] = f"Size: {sname}"
            all_results.append(prices)
            print(f"  {sname}: Total={prices.get('genel_tutar', 0):.2f} TL")

    # Test 6: Binding type variations
    print("\n=== TEST 6: BINDING TYPE VARIATIONS ===")
    print("Testing: Single Fold vs Double Fold")
    print("Fixed: A5, 500 units, 4 pages, Glossy 90gr")

    bindings = {'4': 'Tek Kırım (Single)', '5': 'Çift Kırım (Double)'}
    for bind, bname in bindings.items():
        params = base_params.copy()
        params['katalogcilt'] = bind
        prices, raw = calculate_price(params)

        if prices:
            prices['name'] = f"Binding: {bname}"
            all_results.append(prices)
            print(f"  {bname}: Total={prices.get('genel_tutar', 0):.2f} TL")

    # Test 7: Foil option
    print("\n=== TEST 7: FOIL OPTION ===")
    print("Testing: With and without Gold/Silver foil")
    print("Fixed: A5, 500 units, 4 pages, Glossy 90gr, Single Fold")

    for foil in ['0', '1']:
        params = base_params.copy()
        params['besrenk'] = foil
        prices, raw = calculate_price(params)

        if prices:
            prices['name'] = f"Foil: {'Yes' if foil == '1' else 'No'}"
            all_results.append(prices)
            print(f"  Foil={foil}: Total={prices.get('genel_tutar', 0):.2f} TL")

    # Test 8: Varnish option
    print("\n=== TEST 8: VARNISH OPTION ===")
    print("Testing: With and without varnish")
    print("Fixed: A5, 500 units, 4 pages, Glossy 90gr, Single Fold")

    for vernik in ['0', '1']:
        params = base_params.copy()
        params['icsayfavernik'] = vernik
        prices, raw = calculate_price(params)

        if prices:
            prices['name'] = f"Varnish: {'Yes' if vernik == '1' else 'No'}"
            all_results.append(prices)
            print(f"  Varnish={vernik}: Total={prices.get('genel_tutar', 0):.2f} TL")

    # Display all results
    format_results(all_results)

    # Save results
    output = {
        'base_test_params': base_params,
        'results': all_results,
        'summary': {
            'total_tests': len(all_results)
        }
    }

    with open('pricing_test_results.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Tested {len(all_results)} combinations")
    print("✓ Results saved to pricing_test_results.json")

    return all_results


if __name__ == '__main__':
    main()
