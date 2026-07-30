#!/usr/bin/env python3
"""Test Afis grammage multipliers by making API calls"""

import requests
import json
import re
from html.parser import HTMLParser

# Session cookies - will get fresh session
COOKIES = {
    'PHPSESSID': 'v9rcbln63o9c76qfcsasdmddv2',
    'modal_shown2': 'yes',
    'user': '14526'
}

# Common parameters for all tests
COMMON_PARAMS = {
    'ebat': '9',           # 30x42cm
    'adet': '2500',
    'baskitipi': '2',      # Double Side
    'kagitcinsi': '2',     # Mat Kuşe
    'selefon': '0',
    'uygulama': '0',
    'cilttipi': '1'
}

# Grammage values to test
GRAMMAJ_VALUES = ['90', '115', '150', '170', '200']

# Headers
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'X-Requested-With': 'XMLHttpRequest',
    'Origin': 'https://www.matbaafix.com',
    'Referer': 'https://www.matbaafix.com/afis-baski-fiyatlari'
}

def clean_key(s):
    """Clean Turkish characters from key"""
    s = s.lower()
    for k, v in {'â':'a', 'ı':'i', 'ğ':'g', 'ö':'o', 'ü':'u', 'ş':'s', 'ç':'c', 'i̇':'i'}.items():
        s = s.replace(k, v)
    return ''.join(c for c in s if c.isalnum())

def parse_html_response(html_text):
    """Parse HTML response to extract pricing values"""
    result = {}

    # Check for error responses
    if html_text.strip() in ['uyeerror', 'Yetkisiz kaynak']:
        print(f"Error response: {html_text.strip()}")
        return {'error': html_text.strip()}

    # Parse rows like in calculate_user_request.py
    rows = html_text.split('<div class="row')

    for row in rows:
        label_match = re.search(r'class="col-lg-[78] col-xs-7">\s*([^:<]+?)\s*[:]?\s*</div>', row)
        value_match = (
            re.search(r'style="text-align: right;"\s*>\s*(?:<span[^>]*>)?\s*([0-9.,]+)', row) or
            re.search(r'style="text-align: right;"\s*>\s*([0-9.,]+)', row) or
            re.search(r'<span id="[^"]+">([0-9.,]+)', row)
        )
        if label_match and value_match:
            label = label_match.group(1).strip()
            val = float(value_match.group(1).replace('.', '').replace(',', '.'))
            result[clean_key(label)] = val

    # Fallbacks for totals using specific patterns
    match_genel = re.search(r'id="geneltutar"[^>]*>([0-9.,]+)', html_text)
    if match_genel:
        result['geneltutar'] = float(match_genel.group(1).replace('.', '').replace(',', '.'))

    match_kk = re.search(r'K\.Kartı.*?([0-9.,]+)\s*<i', html_text, re.DOTALL) or re.search(r'K\.Kartı[^<]*>([0-9.,]+)', html_text)
    if match_kk:
        val = (match_kk.group(1) or match_kk.group(2) if match_kk.lastindex and match_kk.lastindex >= 2 else match_kk.group(1)).replace('.', '').replace(',', '.')
        result['kkarti'] = float(val)

    return result

def test_grammage(grammaj):
    """Test API with specific grammage value"""
    params = COMMON_PARAMS.copy()
    params['kagitgramaj'] = grammaj

    # Empty price fields for calculation
    for field in ['kagittutari', 'baskitutari', 'baskitirajtutari', 'geneltutar', 'toplamtutar']:
        params[field] = ''

    try:
        response = requests.post(
            'https://www.matbaafix.com/hesapla/hesap.php?hesap=4',
            data=params,
            cookies=COOKIES,
            headers=HEADERS,
            timeout=30
        )

        print(f"\n--- Grammaj {grammaj} gr ---")
        print(f"Status: {response.status_code}")

        if response.status_code == 200 and response.text:
            # Try to parse JSON response first
            try:
                result = response.json()
                print(f"JSON Response: {result}")
                return result
            except json.JSONDecodeError:
                # Parse HTML response
                result = parse_html_response(response.text)
                print(f"Parsed values: {result}")
                return result

        return None

    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    print("=" * 60)
    print("Testing Afis Grammage Multipliers")
    print("=" * 60)
    print(f"Parameters: {COMMON_PARAMS}")
    print(f"Testing grammages: {GRAMMAJ_VALUES}")

    results = {}

    for grammaj in GRAMMAJ_VALUES:
        result = test_grammage(grammaj)
        if result:
            results[grammaj] = result

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)

    # Check if we got valid results
    if not results or all(v == {} for v in results.values()):
        print("\nERROR: No valid pricing values extracted from responses.")
        print("Session may require additional authentication.")
        print(f"\nSample response structure:")
        for grammaj, data in list(results.items())[:1]:
            print(f"  Grammaj {grammaj}: {list(data.keys()) if data else 'empty'}")
        return

    # Generate comparison table
    print("\n| Grammaj | Kâğıt Tutarı | Baskı Tutarı | Baskı Tiraj Tutarı | Nakit Tutarı | Multiplier |")
    print("|---------|--------------|--------------|-------------------|--------------|-------------|")

    baseline_paper = 2789  # 135gr baseline from user

    for grammaj in GRAMMAJ_VALUES:
        if grammaj in results:
            r = results[grammaj]
            paper = r.get('kagittutari', r.get('kagit_tutari', 'N/A'))
            printing = r.get('baskitutari', r.get('baski_tutari', 'N/A'))
            tiraj = r.get('baskitirajtutari', 'N/A')
            cash = r.get('geneltutar', r.get('nakit_tutar', 'N/A'))

            # Calculate multiplier
            try:
                multiplier = float(paper) / baseline_paper if paper != 'N/A' else 'N/A'
            except:
                multiplier = 'N/A'

            print(f"| {grammaj} gr | {paper} | {printing} | {tiraj} | {cash} | {multiplier} |")
        else:
            print(f"| {grammaj} gr | FAILED | | | | |")

if __name__ == "__main__":
    main()
