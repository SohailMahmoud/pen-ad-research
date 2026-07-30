#!/usr/bin/env python3
"""Test Kapı Kolu Askısı (hesap=21) API with different paper types and grammage"""

import requests
import re

cookies = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526',
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
    'X-Requested-With': 'XMLHttpRequest',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'Origin': 'https://www.matbaafix.com',
    'Referer': 'https://www.matbaafix.com/kapi-kolu-askisi-baski-fiyatlari',
}

BASE_PARAMS = {
    'ebat': '1',           # Standart
    'adet': '1000',
    'kagitgramaj': '135',
    'kagitcinsi': '2',     # Parlak Kuşe (baseline)
    'teknefikir': '0',
    'onizleme': '0',
    'cilt': '0',
    'ciltpilihan': ''
}

PAPER_TYPES = {
    '1': '1.Hamur',
    '2': 'Parlak Kuşe',
    '3': 'Mat Kuşe'
}

GRAMMAJES = ['115', '135', '150', '170']

def parse_turkish_price(price_str):
    """Convert Turkish formatted price (1.234,56) to float"""
    if not price_str:
        return None
    # Remove currency symbols and extra text, keep digits, dots, commas, minus
    price_str = re.sub(r'[^\d.,\-]', '', price_str).strip()
    if not price_str:
        return None
    # Turkish format: 1.234,56 (dots=thousands, comma=decimal)
    # US format: 1,234.56 (commas=thousands, dot=decimal)
    if ',' in price_str and '.' in price_str:
        # Has both - determine format by position
        # Turkish: comma comes last (e.g., "1.234,56")
        # US: dot comes last (e.g., "1,234.56")
        if price_str.rindex(',') > price_str.rindex('.'):
            # Turkish format
            price_str = price_str.replace('.', '').replace(',', '.')
        else:
            # US format
            price_str = price_str.replace(',', '')
    elif ',' in price_str:
        # Could be decimal comma (Turkish/European) or thousand separator (US)
        # If comma is near the end (2-3 chars), it's likely decimal
        parts = price_str.split(',')
        if len(parts) == 2 and len(parts[1]) <= 3:
            # Likely decimal comma
            price_str = price_str.replace(',', '.')
        else:
            # Likely thousand separator
            price_str = price_str.replace(',', '')
    try:
        return float(price_str)
    except ValueError:
        return None

def parse_tutar(html_text, field_id):
    """Extract price from HTML span with id - handles extra whitespace"""
    # Pattern: <span id="kagittutari">558,00 <i ...>
    # Allow optional whitespace around >
    pattern = rf'<span[^>]*id="{field_id}"[^>]*>\s*([^<]+?)\s*<'
    match = re.search(pattern, html_text)
    if match:
        return parse_turkish_price(match.group(1))
    return None

def make_request(params):
    """Make API request and extract pricing"""
    try:
        r = requests.post(
            'https://www.matbaafix.com/hesapla/hesap.php?hesap=21',
            cookies=cookies,
            headers=headers,
            data=params,
            timeout=10
        )
        if r.status_code != 200:
            return None, f"HTTP {r.status_code}"

        kagit_tutari = parse_tutar(r.text, 'kagittutari')
        baski_tutari = parse_tutar(r.text, 'baskitutari')
        # Nakit Tutarı uses 'geneltutar' id, not 'nakittutari'
        geneltutar = parse_tutar(r.text, 'geneltutar')
        toplam_tutar = parse_tutar(r.text, 'toplamtutar')

        return {
            'kagit_tutari': kagit_tutari,
            'baski_tutari': baski_tutari,
            'nakit_tutari': geneltutar,  # Using geneltutar for Nakit Tutarı
            'toplam_tutar': toplam_tutar,
            'geneltutar': geneltutar,
            'raw': r.text
        }, None
    except Exception as e:
        return None, str(e)

def main():
    print("=" * 100)
    print("KAPI KOLU ASKISI (hesap=21) PAPER TYPE & GRAMMAJE TEST")
    print("=" * 100)
    print()

    # Part 1: Test Paper Types (kagitcinsi)
    print("PART 1: PAPER TYPES (kagitcinsi)")
    print("-" * 100)
    print("Base config: ebat=1 (Standart), adet=1000, kagitgramaj=135")
    print("-" * 100)

    paper_type_results = []
    baseline_kagit = None
    baseline_baski = None
    baseline_nakit = None

    for kagit_cinsi, name in PAPER_TYPES.items():
        params = BASE_PARAMS.copy()
        params['kagitcinsi'] = kagit_cinsi

        result, error = make_request(params)

        print(f"\n{kagit_cinsi}. {name} (kagitcinsi={kagit_cinsi}):")
        if error:
            print(f"  ERROR: {error}")
            continue

        print(f"  Kâğıt Tutarı: {result['kagit_tutari']}")
        print(f"  Baskı Tutarı: {result['baski_tutari']}")
        print(f"  Nakit Tutarı: {result['nakit_tutari']}")

        # Store baseline (Parlak Kuşe = 2)
        if kagit_cinsi == '2':
            baseline_kagit = result['kagit_tutari']
            baseline_baski = result['baski_tutari']
            baseline_nakit = result['nakit_tutari']

        paper_type_results.append({
            'cinsi': kagit_cinsi,
            'name': name,
            'kagit': result['kagit_tutari'],
            'baski': result['baski_tutari'],
            'nakit': result['nakit_tutari']
        })

    # Calculate multipliers for paper types
    if baseline_kagit is not None:
        print("\n" + "-" * 100)
        print("PAPER TYPE MULTIPLIERS (vs Parlak Kuşe baseline):")
        print("-" * 100)
        for r in paper_type_results:
            kagit_mult = r['kagit'] / baseline_kagit if baseline_kagit and r['kagit'] else None
            baski_mult = r['baski'] / baseline_baski if baseline_baski and r['baski'] else None
            nakit_mult = r['nakit'] / baseline_nakit if baseline_nakit and r['nakit'] else None
            if kagit_mult:
                print(f"  {r['name']}: Kâğıt x{kagit_mult:.2f}, Baskı x{baski_mult:.2f}, Nakit x{nakit_mult:.2f}")

    # Part 2: Test Grammage (kagitgramaj)
    print("\n\n" + "=" * 100)
    print("PART 2: GRAMMAJE (kagitgramaj)")
    print("-" * 100)
    print("Base config: ebat=1 (Standart), adet=1000, kagitcinsi=2 (Parlak Kuşe)")
    print("-" * 100)

    grammage_results = []
    baseline_g_kagit = None
    baseline_g_baski = None
    baseline_g_nakit = None

    for grammaj in GRAMMAJES:
        params = BASE_PARAMS.copy()
        params['kagitgramaj'] = grammaj

        result, error = make_request(params)

        print(f"\n{grammaj}gr (kagitgramaj={grammaj}):")
        if error:
            print(f"  ERROR: {error}")
            continue

        print(f"  Kâğıt Tutarı: {result['kagit_tutari']}")
        print(f"  Baskı Tutarı: {result['baski_tutari']}")
        print(f"  Nakit Tutarı: {result['nakit_tutari']}")

        # Store baseline (135gr)
        if grammaj == '135':
            baseline_g_kagit = result['kagit_tutari']
            baseline_g_baski = result['baski_tutari']
            baseline_g_nakit = result['nakit_tutari']

        grammage_results.append({
            'grammaj': grammaj,
            'kagit': result['kagit_tutari'],
            'baski': result['baski_tutari'],
            'nakit': result['nakit_tutari']
        })

    # Calculate multipliers for grammage
    if baseline_g_kagit is not None:
        print("\n" + "-" * 100)
        print("GRAMMAJE MULTIPLIERS (vs 135gr baseline):")
        print("-" * 100)
        for r in grammage_results:
            kagit_mult = r['kagit'] / baseline_g_kagit if baseline_g_kagit and r['kagit'] else None
            baski_mult = r['baski'] / baseline_g_baski if baseline_g_baski and r['baski'] else None
            nakit_mult = r['nakit'] / baseline_g_nakit if baseline_g_nakit and r['nakit'] else None
            if kagit_mult:
                print(f"  {r['grammaj']}gr: Kâğıt x{kagit_mult:.2f}, Baskı x{baski_mult:.2f}, Nakit x{nakit_mult:.2f}")

    print("\n" + "=" * 100)
    print("EXPECTED MULTIPLIERS FROM DOCS:")
    print("-" * 100)
    print("Paper Types: 1.Hamur=1.0, Parlak Kuşe=1.2, Mat Kuşe=1.15")
    print("Grammage: 115gr=1.0, 135gr=1.15, 150gr=1.25, 170gr=1.4")
    print("=" * 100)

if __name__ == "__main__":
    main()
