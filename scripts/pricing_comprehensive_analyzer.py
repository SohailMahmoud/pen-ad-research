#!/usr/bin/env python3
"""Comprehensive pricing formula analyzer for Matbaafix with fixed parsing"""

import requests
import re
import json
from collections import defaultdict

COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526',
    '_ga': 'GA1.1.1138427595.1784617842',
    '_gcl_au': '1.1.1455662105.1784617842.457694324.1784618206.1784618205.1733175879.1784618206.1784618205',
    '_ga_1V268BXSX8': 'GS2.1.s1784617842$o1$g1$t1784618285$j53$l0$h260844048'
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Content-Type': 'application/x-www-form-urlencoded',
    'X-Requested-With': 'XMLHttpRequest',
    'Referer': 'https://www.matbafix.com/insert-baski-fiyatlari'
}

BASE_URL = "https://www.matbafix.com/hesapla/hesap.php"


def parse_response_detailed(html):
    """Parse detailed pricing response HTML with correct patterns"""
    prices = {}

    # Use id-based patterns for accuracy
    patterns = {
        'kagit_tutari': r'id="icsayfakagittutari"[^>]*>([0-9.,]+)',
        'baski_tutari': r'id="icsayfatutari"[^>]*>([0-9.,]+)',
        'kirim_tutari': r'Kırım Tutarı[^>]*>.*?([0-9.,]+)',
        'genel_tutar': r'id="geneltutar"[^>]*>([0-9.,]+)',
        'nakit_tutar': r'Nakit Tutarı[^>]*>.*?([0-9.,]+)',
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, html, re.DOTALL)
        if match:
            val = match.group(1).replace('.', '').replace(',', '.')
            try:
                prices[key] = float(val)
            except:
                prices[key] = 0.0

    # Ensure nakit_tutar equals genel_tutar if not found
    if 'genel_tutar' in prices and 'nakit_tutar' not in prices:
        prices['nakit_tutar'] = prices['genel_tutar']

    # Calculate credit card price (genel_tutar * 1.10)
    if 'genel_tutar' in prices:
        prices['kkarti_tutari'] = prices['genel_tutar'] * 1.10

    return prices


def calculate_price(params, hesap_id=3):
    """Submit calculation request"""
    response = requests.post(
        f"{BASE_URL}?hesap={hesap_id}",
        data=params,
        cookies=COOKIES,
        headers=HEADERS,
        timeout=30
    )

    if response.status_code == 200:
        return parse_response_detailed(response.text), response.text
    return None, response.text


def print_row(name, prices):
    """Print a formatted result row"""
    print(f"{name:25} | {prices.get('kagit_tutari',0):>8.2f} | "
          f"{prices.get('baski_tutari',0):>8.2f} | "
          f"{prices.get('kirim_tutari',0):>8.2f} | "
          f"{prices.get('genel_tutar',0):>8.2f}")


def main():
    """Main comprehensive analysis"""
    print("="*90)
    print("MATBAAFIX PRICING FORMULA - COMPREHENSIVE ANALYSIS")
    print("="*90)
    print("Product: Insert (hesap=3)")
    print("="*90)

    print(f"{'Test':25} | {'Paper':>8} | {'Print':>8} | {'Folding':>8} | {'Total':>8}")
    print("-"*90)

    all_results = {}

    # ========================================
    # TEST 1: QUANTITY EFFECT (Critical)
    # ========================================
    print("\n### TEST 1: QUANTITY EFFECT ###")
    base_params = {
        'ebat': '2',  # A5
        'icsayfaadet': '4',
        'icsayfacinsi': '1',  # Glossy
        'icsayfagramaji': '90',
        'besrenk': '0',
        'icsayfavernik': '0',
        'katalogcilt': '4',
    }

    qty_results = []
    for qty in ['100', '250', '500', '1000', '2000', '3000', '5000', '10000', '20000', '50000']:
        params = base_params.copy()
        params['adet'] = qty
        prices, _ = calculate_price(params)
        if prices and prices.get('genel_tutar', 0) > 0:
            qty_results.append({**prices, 'quantity': int(qty)})
            print_row(f"Qty: {qty}", prices)

    all_results['quantity'] = qty_results

    # ========================================
    # TEST 2: PAGE COUNT EFFECT
    # ========================================
    print("\n### TEST 2: PAGE COUNT EFFECT ###")
    base_params['adet'] = '500'

    pages_results = []
    for pages in ['4', '8', '12', '16', '20', '24', '28', '32', '40', '48', '56', '64']:
        params = base_params.copy()
        params['icsayfaadet'] = pages
        prices, _ = calculate_price(params)
        if prices:
            pages_results.append({**prices, 'pages': int(pages)})
            print_row(f"Pages: {pages}", prices)

    all_results['pages'] = pages_results

    # ========================================
    # TEST 3: GRAMMAGE EFFECT
    # ========================================
    print("\n### TEST 3: GRAMMAGE EFFECT ###")
    base_params['icsayfaadet'] = '4'

    grammage_results = []
    for gram in ['80', '90', '115', '135', '150', '170', '200', '250', '300']:
        params = base_params.copy()
        params['icsayfagramaji'] = gram
        prices, _ = calculate_price(params)
        if prices:
            grammage_results.append({**prices, 'grammage': int(gram)})
            print_row(f"Gram: {gram}gr", prices)

    all_results['grammage'] = grammage_results

    # ========================================
    # TEST 4: PAPER TYPE EFFECT
    # ========================================
    print("\n### TEST 4: PAPER TYPE EFFECT ###")
    base_params['icsayfagramaji'] = '90'

    paper_results = []
    paper_names = {'1': 'Glossy', '2': 'Matte', '3': 'Uncoated'}
    for ptype in ['1', '2', '3']:
        params = base_params.copy()
        params['icsayfacinsi'] = ptype
        prices, _ = calculate_price(params)
        if prices:
            paper_results.append({**prices, 'paper_type': paper_names[ptype]})
            print_row(f"Paper: {paper_names[ptype]}", prices)

    all_results['paper_type'] = paper_results

    # ========================================
    # TEST 5: SIZE EFFECT
    # ========================================
    print("\n### TEST 5: SIZE EFFECT ###")

    size_results = []
    size_names = {
        '1': '13.5x19.5',
        '2': '15x21 (A5)',
        '3': '16x23',
        '4': '19x27',
        '5': '21x29.7 (A4)',
        '6': '23x33',
        '7': '25x35',
        '8': '28x40',
        '9': '30x42',
        '10': '31x44',
        '11': '32x45 (A3)',
        '12': '35x50',
    }
    for ebat, name in size_names.items():
        params = base_params.copy()
        params['ebat'] = ebat
        prices, _ = calculate_price(params)
        if prices:
            size_results.append({**prices, 'size_code': ebat, 'size_name': name})
            print_row(f"Size: {name[:15]}", prices)

    all_results['sizes'] = size_results

    # ========================================
    # TEST 6: FOLDING TYPE
    # ========================================
    print("\n### TEST 6: FOLDING TYPE ###")
    base_params['ebat'] = '2'

    folding_results = []
    folding_names = {'4': 'Single Fold', '5': 'Double Fold'}
    for fold, name in folding_names.items():
        params = base_params.copy()
        params['katalogcilt'] = fold
        prices, _ = calculate_price(params)
        if prices:
            folding_results.append({**prices, 'folding': name})
            print_row(f"Folding: {name}", prices)

    all_results['folding'] = folding_results

    # ========================================
    # TEST 7: FOIL OPTION
    # ========================================
    print("\n### TEST 7: FOIL OPTION ###")
    base_params['katalogcilt'] = '4'

    foil_results = []
    for foil in ['0', '1']:
        params = base_params.copy()
        params['besrenk'] = foil
        prices, _ = calculate_price(params)
        if prices:
            foil_results.append({**prices, 'foil': foil == '1'})
            print_row(f"Foil: {'Yes' if foil=='1' else 'No'}", prices)

    all_results['foil'] = foil_results

    # ========================================
    # TEST 8: VARNISH OPTION
    # ========================================
    print("\n### TEST 8: VARNISH OPTION ###")
    base_params['besrenk'] = '0'

    varnish_results = []
    varnish_names = {'0': 'None', '1': 'Matte', '2': 'Glossy'}
    for vernik in ['0', '1', '2']:
        params = base_params.copy()
        params['icsayfavernik'] = vernik
        prices, _ = calculate_price(params)
        if prices:
            varnish_results.append({**prices, 'varnish': varnish_names[vernik]})
            print_row(f"Varnish: {varnish_names[vernik]}", prices)

    all_results['varnish'] = varnish_results

    # ========================================
    # FORMULA DERIVATION
    # ========================================
    print("\n" + "="*90)
    print("FORMULA DERIVATION")
    print("="*90)

    # Paper cost per page analysis
    if pages_results:
        p4 = next((p for p in pages_results if p['pages'] == 4), None)
        p8 = next((p for p in pages_results if p['pages'] == 8), None)
        p12 = next((p for p in pages_results if p['pages'] == 12), None)

        if p4 and p8:
            paper_per_page = (p8['kagit_tutari'] - p4['kagit_tutari']) / 4
            print_per_page = (p8['baski_tutari'] - p4['baski_tutari']) / 4

            print(f"\n--- Paper Cost ---")
            print(f"Base paper cost (4 pages): {p4['kagit_tutari']:.2f} TL")
            print(f"Paper cost per page: {paper_per_page:.4f} TL")
            print(f"Verification: 4 pages = {p4['kagit_tutari']:.2f}, 8 pages = {p8['kagit_tutari']:.2f}")

            print(f"\n--- Print Cost ---")
            print(f"Base print cost (4 pages): {p4['baski_tutari']:.2f} TL")
            print(f"Print cost per page: {print_per_page:.4f} TL")
            print(f"Verification: 4 pages = {p4['baski_tutari']:.2f}, 8 pages = {p8['baski_tutari']:.2f}")

            if p12:
                expected_paper = p4['kagit_tutari'] + (12 - 4) * paper_per_page
                expected_print = p4['baski_tutari'] + (12 - 4) * print_per_page
                print(f"\n12 pages verification:")
                print(f"  Paper: Expected {expected_paper:.2f}, Actual {p12['kagit_tutari']:.2f}, Diff: {p12['kagit_tutari'] - expected_paper:.2f}")
                print(f"  Print: Expected {expected_print:.2f}, Actual {p12['baski_tutari']:.2f}, Diff: {p12['baski_tutari'] - expected_print:.2f}")

    # Quantity scaling analysis
    if qty_results:
        print(f"\n--- Quantity Scaling ---")
        print(f"{'Qty':>6} | {'Total':>10} | {'Per Unit':>10} | {'Discount%':>10}")
        print("-"*45)

        base_qty = qty_results[0]
        base_per_unit = base_qty['genel_tutar'] / base_qty['quantity']

        for r in qty_results:
            per_unit = r['genel_tutar'] / r['quantity']
            discount = (1 - per_unit / base_per_unit) * 100 if base_per_unit > 0 else 0
            print(f"{r['quantity']:>6} | {r['genel_tutar']:>10.2f} | {per_unit:>10.4f} | {discount:>9.1f}%")

    # Grammage effect analysis
    if grammage_results:
        print(f"\n--- Grammage Effect ---")
        base_90 = next((g for g in grammage_results if g['grammage'] == 90), None)
        if base_90:
            print(f"{'Gram':>6} | {'Paper Cost':>12} | {'Print Cost':>12} | {'Total':>12} | {'Diff from 90':>12}")
            print("-"*65)
            for g in grammage_results:
                diff = g['genel_tutar'] - base_90['genel_tutar']
                print(f"{g['grammage']:>6} | {g['kagit_tutari']:>12.2f} | {g['baski_tutari']:>12.2f} | {g['genel_tutar']:>12.2f} | {diff:>+12.2f}")

    # Size effect analysis
    if size_results:
        print(f"\n--- Size Effect ---")
        base_a5 = next((s for s in size_results if s['size_code'] == '2'), None)
        if base_a5:
            print(f"{'Size':>15} | {'Paper':>10} | {'Print':>10} | {'Folding':>10} | {'Total':>10} | {'Diff':>10}")
            print("-"*75)
            for s in size_results:
                diff = s['genel_tutar'] - base_a5['genel_tutar']
                print(f"{s['size_name'][:15]:>15} | {s['kagit_tutari']:>10.2f} | {s['baski_tutari']:>10.2f} | {s['kirim_tutari']:>10.2f} | {s['genel_tutar']:>10.2f} | {diff:>+10.2f}")

    # Save results
    output = {
        'timestamp': '2025-07-21',
        'product': 'Insert (hesap=3)',
        'base_params': {
            'ebat': '2 (A5)',
            'adet': '500',
            'icsayfaadet': '4',
            'icsayfacinsi': '1 (Glossy)',
            'icsayfagramaji': '90',
            'besrenk': '0',
            'icsayfavernik': '0',
            'katalogcilt': '4 (Single Fold)',
        },
        'results': all_results,
    }

    with open('pricing_comprehensive_results.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Analysis complete!")
    print("✓ Results saved to pricing_comprehensive_results.json")

    return all_results


if __name__ == '__main__':
    main()
