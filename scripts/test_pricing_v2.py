#!/usr/bin/env python3
"""Test Matbaafix pricing with correct parameter names"""
import requests
import re
import json

session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Accept': 'text/html',
    'Referer': 'https://www.matbafix.com/insert-baski-fiyatlari'
})

# Get initial session
r = session.get('https://www.matbafix.com/', timeout=10)
print(f"Session cookie: {session.cookies.get_dict()}")

# Valid parameter options from form structure
EBAT_OPTIONS = {
    '1': '13,5 x 19,5 (cm)',
    '2': '15 x 21 (cm) - (A5)',
    '3': '17 x 24 (cm)',
    '4': '19,5 x 27 (cm)',
    '5': '21 x 29,7 (cm) - (A4)',
    '7': '21,5 x 31 (cm)',
    '11': '30 x 42 (cm) - (A3)',
    '12': '24 x 34 (cm)'
}

ADET_OPTIONS = ['500', '1000', '2000', '5000', '10000']

ICSAYFA_ADET_OPTIONS = ['4', '8', '12', '16', '20', '24', '28', '32', '36', '40', '44', '48']

ICSAYFA_CINSI_OPTIONS = {
    '1': 'Parlak Kuşe',
    '2': 'Mat Kuşe',
    '3': '1.Hamur'
}

ICSAYFA_GRAMAJ_OPTIONS = ['90', '115', '135', '150', '170', '200', '250']

KATALOG_CILT_OPTIONS = {
    '4': 'Tek Kırım',
    '5': 'Çift Kırım'
}


def parse_price_response(html):
    """Parse price from HTML response"""
    result = {}

    # Try multiple patterns for prices
    patterns = {
        'kagit_tutari': (r'İç Sayfa Kâğıt Tutarı[^>]*>.*?<span[^>]*>([\d,]+)', r'kâğıt tutarı.*?([\d,]+)'),
        'baski_tutari': (r'İç Sayfa Baskı Tutarı[^>]*>.*?<span[^>]*>([\d,]+)', r'baskı tutarı.*?([\d,]+)'),
        'kirim_tutari': (r'Kırım Tutarı[^>]*>.*?<span[^>]*>([\d,]+)', r'kırım.*?([\d,]+)'),
        'nakit_tutar': (r'Nakit Tutarı[^>]*>.*?<span[^>]*>([\d,]+)', r'nakit.*?([\d,]+)'),
        'kkarti_tutar': (r'K\.Kartı Tutarı[^>]*>.*?<span[^>]*>([\d,]+)', r'k\.kartı.*?([\d,]+)'),
    }

    for key, pattern_list in patterns.items():
        for pattern in pattern_list:
            match = re.search(pattern, html, re.IGNORECASE | re.DOTALL)
            if match:
                value = match.group(1).replace('.', '').replace(',', '.')
                result[key] = float(value)
                break

    # Also extract all prices with TL
    all_prices = re.findall(r'([\d,]+)\s*TL', html)
    if all_prices:
        result['all_prices'] = all_prices

    return result


def calculate_price(params):
    """Make calculation request"""
    response = session.post(
        'https://www.matbafix.com/hesapla/hesap.php?hesap=3',
        data=params,
        timeout=10
    )

    if response.status_code != 200:
        return {'error': f'HTTP {response.status_code}'}

    if 'ebaterror' in response.text:
        return {'error': 'ebaterror'}

    if 'uyeerror' in response.text:
        return {'error': 'uyeerror'}

    return parse_price_response(response.text)


# Test 1: Base request with user's parameters (corrected)
print("\n=== TEST 1: Base request (user's parameters with corrected field names) ===")
base_params = {
    'ebat': '2',
    'adet': '500',
    'icsayfaadet': '4',
    'icsayfacinsi': '1',
    'icsayfagramaji': '90',
    'besrenk': '0',
    'icsayfavernik': '0',
    'katalogcilt': '4',
    'grafiktutari2': '',
    'grafiktutari': '',
    'extratutari2': '',
    'extratutari': ''
}

result = calculate_price(base_params)
print(f"Result: {json.dumps(result, indent=2)}")

# Test 2: Quantity variations
print("\n=== TEST 2: Quantity variations ===")
qty_results = []
for qty in ADET_OPTIONS:
    params = base_params.copy()
    params['adet'] = qty
    result = calculate_price(params)
    result['adet'] = qty
    qty_results.append(result)
    print(f"Adet {qty}: {result}")

# Test 3: Page count variations
print("\n=== TEST 3: Page count variations ===")
page_results = []
for pages in ICSAYFA_ADET_OPTIONS[:6]:  # Test first 6
    params = base_params.copy()
    params['icsayfaadet'] = pages
    result = calculate_price(params)
    result['icsayfaadet'] = pages
    page_results.append(result)
    print(f"Sayfa {pages}: {result}")

# Test 4: Paper type variations
print("\n=== TEST 4: Paper type variations ===")
paper_results = []
for ptype, name in ICSAYFA_CINSI_OPTIONS.items():
    params = base_params.copy()
    params['icsayfacinsi'] = ptype
    result = calculate_price(params)
    result['icsayfacinsi'] = f"{ptype} ({name})"
    paper_results.append(result)
    print(f"Kağıt {name}: {result}")

# Test 5: Grammage variations
print("\n=== TEST 5: Grammage variations ===")
gram_results = []
for gram in ICSAYFA_GRAMAJ_OPTIONS:
    params = base_params.copy()
    params['icsayfagramaji'] = gram
    result = calculate_price(params)
    result['grammaj'] = gram
    gram_results.append(result)
    print(f"Gramaj {gram}: {result}")

# Test 6: Size variations
print("\n=== TEST 6: Size (ebat) variations ===")
ebat_results = []
for ebat, name in EBAT_OPTIONS.items():
    params = base_params.copy()
    params['ebat'] = ebat
    result = calculate_price(params)
    result['ebat'] = f"{ebat} ({name})"
    ebat_results.append(result)
    print(f"Ebat {name}: {result}")

# Test 7: Binding variations
print("\n=== TEST 7: Binding (cilt) variations ===")
cilt_results = []
for cilt, name in KATALOG_CILT_OPTIONS.items():
    params = base_params.copy()
    params['katalogcilt'] = cilt
    result = calculate_price(params)
    result['katalogcilt'] = f"{cilt} ({name})"
    cilt_results.append(result)
    print(f"Cilt {name}: {result}")

# Save all results
all_results = {
    'base': result,
    'quantity_tests': qty_results,
    'page_count_tests': page_results,
    'paper_type_tests': paper_results,
    'grammage_tests': gram_results,
    'size_tests': ebat_results,
    'binding_tests': cilt_results
}

with open('pricing_analysis_results.json', 'w') as f:
    json.dump(all_results, f, indent=2)

print("\n=== Results saved to pricing_analysis_results.json ===")
