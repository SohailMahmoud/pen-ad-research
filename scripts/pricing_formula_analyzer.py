#!/usr/bin/env python3
"""Comprehensive pricing formula analyzer for Matbaafix"""

import requests
import re
import json
from math import isclose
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
    """Parse detailed pricing response HTML"""
    prices = {}

    # Extract all price components
    patterns = {
        'kagit_tutari': r'İç Sayfa Kâğıt Tutarı[^>]*>([0-9.,]+)',
        'baski_tutari': r'İç Sayfa Baskı Tutarı[^>]*>([0-9.,]+)',
        'kirim_tutari': r'Kırım Tutarı[^>]*>([0-9.,]+)',
        'genel_tutar': r'id="geneltutar"[^>]*>([0-9.,]+)',
        'kkarti_tutari': r'K\.Kartı[^>]*>([0-9.,]+)',
        'nakit_tutar': r'Nakit Tutarı[^>]*>([0-9.,]+)',
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, html)
        if match:
            val = match.group(1).replace('.', '').replace(',', '.')
            try:
                prices[key] = float(val)
            except:
                prices[key] = 0.0

    # Calculate nakit_tutar if not present
    if 'genel_tutar' in prices and 'nakit_tutar' not in prices:
        prices['nakit_tutar'] = prices['genel_tutar']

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


def get_option_values():
    """Get available option values for Insert product"""
    return {
        'sizes': {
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
        },
        'quantities': ['50', '100', '250', '500', '1000', '2000', '3000', '5000', '10000', '20000', '50000'],
        'pages': ['4', '8', '12', '16', '20', '24', '28', '32', '40', '48', '56', '64'],
        'paper_types': {
            '1': 'Parlak Kuşe (Glossy)',
            '2': 'Mat Kuşe (Matte)',
            '3': '1.Hamur (Uncoated)',
        },
        'grammages': ['80', '90', '115', '135', '150', '170', '200', '250', '300'],
        'foil': {
            '0': 'None',
            '1': 'Gold/Silver',
        },
        'varnish': {
            '0': 'None',
            '1': 'Matte',
            '2': 'Glossy',
        },
        'folding': {
            '4': 'Tek Kırım (Single Fold)',
            '5': 'Çift Kırım (Double Fold)',
        }
    }


def analyze_quantity_effect():
    """Analyze how quantity affects each price component"""
    print("\n" + "="*80)
    print("ANALYZING QUANTITY EFFECT")
    print("="*80)

    base = {
        'ebat': '2',  # A5
        'icsayfaadet': '4',
        'icsayfacinsi': '1',  # Glossy
        'icsayfagramaji': '90',
        'besrenk': '0',
        'icsayfavernik': '0',
        'katalogcilt': '4',
    }

    results = []
    for qty in ['100', '250', '500', '1000', '2000', '5000', '10000', '20000']:
        params = base.copy()
        params['adet'] = qty
        prices, _ = calculate_price(params)
        if prices:
            results.append({**prices, 'quantity': int(qty)})
            print(f"Qty {qty:>6}: Paper={prices.get('kagit_tutari',0):>8.2f} | "
                  f"Print={prices.get('baski_tutari',0):>8.2f} | "
                  f"Folding={prices.get('kirim_tutari',0):>8.2f} | "
                  f"Total={prices.get('genel_tutar',0):>8.2f}")

    return results


def analyze_paper_type_effect():
    """Analyze paper type effect"""
    print("\n" + "="*80)
    print("ANALYZING PAPER TYPE EFFECT")
    print("="*80)

    base = {
        'ebat': '2',  # A5
        'adet': '500',
        'icsayfaadet': '4',
        'icsayfagramaji': '90',
        'besrenk': '0',
        'icsayfavernik': '0',
        'katalogcilt': '4',
    }

    results = []
    for ptype in ['1', '2', '3']:
        params = base.copy()
        params['icsayfacinsi'] = ptype
        prices, _ = calculate_price(params)
        if prices:
            name = {1: 'Glossy', 2: 'Matte', 3: 'Uncoated'}[int(ptype)]
            results.append({**prices, 'paper_type': name})
            print(f"{name:>10}: Paper={prices.get('kagit_tutari',0):>8.2f} | "
                  f"Print={prices.get('baski_tutari',0):>8.2f} | "
                  f"Folding={prices.get('kirim_tutari',0):>8.2f} | "
                  f"Total={prices.get('genel_tutar',0):>8.2f}")

    return results


def analyze_grammage_effect():
    """Analyze grammage effect"""
    print("\n" + "="*80)
    print("ANALYZING GRAMMAGE EFFECT")
    print("="*80)

    base = {
        'ebat': '2',  # A5
        'adet': '500',
        'icsayfaadet': '4',
        'icsayfacinsi': '1',  # Glossy
        'besrenk': '0',
        'icsayfavernik': '0',
        'katalogcilt': '4',
    }

    results = []
    for gram in ['80', '90', '115', '135', '150', '170', '200', '250', '300']:
        params = base.copy()
        params['icsayfagramaji'] = gram
        prices, _ = calculate_price(params)
        if prices:
            results.append({**prices, 'grammage': int(gram)})
            print(f"{gram:>3}gr: Paper={prices.get('kagit_tutari',0):>8.2f} | "
                  f"Print={prices.get('baski_tutari',0):>8.2f} | "
                  f"Folding={prices.get('kirim_tutari',0):>8.2f} | "
                  f"Total={prices.get('genel_tutar',0):>8.2f}")

    return results


def analyze_pages_effect():
    """Analyze page count effect"""
    print("\n" + "="*80)
    print("ANALYZING PAGE COUNT EFFECT")
    print("="*80)

    base = {
        'ebat': '2',  # A5
        'adet': '500',
        'icsayfacinsi': '1',  # Glossy
        'icsayfagramaji': '90',
        'besrenk': '0',
        'icsayfavernik': '0',
        'katalogcilt': '4',
    }

    results = []
    for pages in ['4', '8', '12', '16', '20', '24', '28', '32', '40', '48']:
        params = base.copy()
        params['icsayfaadet'] = pages
        prices, _ = calculate_price(params)
        if prices:
            results.append({**prices, 'pages': int(pages)})
            print(f"{pages:>3} pages: Paper={prices.get('kagit_tutari',0):>8.2f} | "
                  f"Print={prices.get('baski_tutari',0):>8.2f} | "
                  f"Folding={prices.get('kirim_tutari',0):>8.2f} | "
                  f"Total={prices.get('genel_tutar',0):>8.2f}")

    return results


def analyze_size_effect():
    """Analyze size effect"""
    print("\n" + "="*80)
    print("ANALYZING SIZE EFFECT")
    print("="*80)

    base = {
        'adet': '500',
        'icsayfaadet': '4',
        'icsayfacinsi': '1',  # Glossy
        'icsayfagramaji': '90',
        'besrenk': '0',
        'icsayfavernik': '0',
        'katalogcilt': '4',
    }

    sizes = {
        '1': '13.5x19.5',
        '2': '15x21 (A5)',
        '5': '21x29.7 (A4)',
        '9': '30x42',
        '11': '32x45 (A3)',
    }

    results = []
    for ebat, name in sizes.items():
        params = base.copy()
        params['ebat'] = ebat
        prices, _ = calculate_price(params)
        if prices:
            results.append({**prices, 'size': name})
            print(f"{name:>15}: Paper={prices.get('kagit_tutari',0):>8.2f} | "
                  f"Print={prices.get('baski_tutari',0):>8.2f} | "
                  f"Folding={prices.get('kirim_tutari',0):>8.2f} | "
                  f"Total={prices.get('genel_tutar',0):>8.2f}")

    return results


def analyze_options_effect():
    """Analyze foil and varnish effect"""
    print("\n" + "="*80)
    print("ANALYZING OPTIONS EFFECT")
    print("="*80)

    base = {
        'ebat': '2',  # A5
        'adet': '500',
        'icsayfaadet': '4',
        'icsayfacinsi': '1',  # Glossy
        'icsayfagramaji': '90',
        'katalogcilt': '4',
    }

    results = []

    # Test foil
    print("\n--- FOIL EFFECT ---")
    for foil in ['0', '1']:
        params = base.copy()
        params['besrenk'] = foil
        params['icsayfavernik'] = '0'
        prices, _ = calculate_price(params)
        if prices:
            name = 'Yes' if foil == '1' else 'No'
            results.append({**prices, 'option': f'Foil_{name}'})
            print(f"Foil {name:>3}: Paper={prices.get('kagit_tutari',0):>8.2f} | "
                  f"Print={prices.get('baski_tutari',0):>8.2f} | "
                  f"Folding={prices.get('kirim_tutari',0):>8.2f} | "
                  f"Total={prices.get('genel_tutar',0):>8.2f}")

    # Test varnish
    print("\n--- VARNISH EFFECT ---")
    for vernik in ['0', '1', '2']:
        params = base.copy()
        params['besrenk'] = '0'
        params['icsayfavernik'] = vernik
        prices, _ = calculate_price(params)
        if prices:
            name = {0: 'None', 1: 'Matte', 2: 'Glossy'}[int(vernik)]
            results.append({**prices, 'option': f'Varnish_{name}'})
            print(f"Varnish {name:>6}: Paper={prices.get('kagit_tutari',0):>8.2f} | "
                  f"Print={prices.get('baski_tutari',0):>8.2f} | "
                  f"Folding={prices.get('kirim_tutari',0):>8.2f} | "
                  f"Total={prices.get('genel_tutar',0):>8.2f}")

    return results


def derive_formula():
    """Derive pricing formula from collected data"""
    print("\n" + "="*80)
    print("DERIVING PRICING FORMULA")
    print("="*80)

    # Collect all data
    qty_data = analyze_quantity_effect()
    paper_data = analyze_paper_type_effect()
    grammage_data = analyze_grammage_effect()
    pages_data = analyze_pages_effect()
    size_data = analyze_size_effect()
    options_data = analyze_options_effect()

    # Analyze patterns
    print("\n" + "="*80)
    print("FORMULA ANALYSIS")
    print("="*80)

    # 1. Paper Cost Analysis
    print("\n--- PAPER COST FORMULA ---")
    if pages_data:
        base_4 = pages_data[0]
        base_8 = next((p for p in pages_data if p['pages'] == 8), None)

        if base_4 and base_8:
            paper_per_page = (base_8.get('kagit_tutari', 0) - base_4.get('kagit_tutari', 0)) / 4
            print(f"Paper cost per page (500 units, A5, 90gr Glossy): {paper_per_page:.4f} TL")
            print(f"Base paper cost (4 pages): {base_4.get('kagit_tutari', 0):.2f} TL")
            print(f"Expected for 8 pages: {base_4.get('kagit_tutari', 0) + 4 * paper_per_page:.2f} TL")
            print(f"Actual for 8 pages: {base_8.get('kagit_tutari', 0):.2f} TL")

    # 2. Print Cost Analysis
    print("\n--- PRINT COST FORMULA ---")
    if pages_data:
        base_4 = pages_data[0]
        base_8 = next((p for p in pages_data if p['pages'] == 8), None)

        if base_4 and base_8:
            print_per_page = (base_8.get('baski_tutari', 0) - base_4.get('baski_tutari', 0)) / 4
            print(f"Print cost per page (500 units, A5, 90gr Glossy): {print_per_page:.4f} TL")
            print(f"Base print cost (4 pages): {base_4.get('baski_tutari', 0):.2f} TL")

    # 3. Quantity Scaling
    print("\n--- QUANTITY SCALING ---")
    if len(qty_data) >= 2:
        # Calculate per-unit cost
        for r in qty_data:
            per_unit = r.get('genel_tutar', 0) / r['quantity']
            print(f"Qty {r['quantity']:>6}: {r.get('genel_tutar', 0):>8.2f} TL = {per_unit:.4f} TL/unit")

        # Check for economies of scale
        print("\nDiscount analysis (compared to 100 units):")
        base_100 = qty_data[0]
        base_per_unit = base_100.get('genel_tutar', 0) / 100
        for r in qty_data[1:]:
            current_per_unit = r.get('genel_tutar', 0) / r['quantity']
            discount = (1 - current_per_unit / base_per_unit) * 100
            print(f"Qty {r['quantity']:>6}: {discount:>6.1f}% discount")

    return {
        'quantity': qty_data,
        'paper_type': paper_data,
        'grammage': grammage_data,
        'pages': pages_data,
        'size': size_data,
        'options': options_data,
    }


def main():
    """Main execution"""
    print("="*80)
    print("MATBAAFIX PRICING FORMULA ANALYZER")
    print("="*80)
    print("Target: Insert Product (hesap=3)")
    print("Using provided session cookie")

    # Run comprehensive analysis
    all_data = derive_formula()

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
        'data': all_data,
    }

    with open('pricing_formula_detailed.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Analysis complete!")
    print("✓ Results saved to pricing_formula_detailed.json")

    return all_data


if __name__ == '__main__':
    main()
