#!/usr/bin/env python3
"""Simple Matbaafix pricing analyzer - debug version"""

import requests
import re
import json

COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526',
    '_ga': 'GA1.1.1138427595.1784617842',
    '_gcl_au': '1.1.1455662105.1784617842.457694324.1784618206.1784618205.1733175879.1784618206.1784618205',
    '_ga_1V268BXSX8': 'GS2.1.s1784626385$o2$g1$t1784626386$j59$l0$h1250899501'
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'X-Requested-With': 'XMLHttpRequest',
    'Accept': '*/*',
    'Origin': 'https://www.matbafix.com',
    'Referer': 'https://www.matbafix.com/',
}


def get_price(hesap_id, params, referer_url):
    """Get price for a product"""
    session = requests.Session()
    session.cookies.update(COOKIES)

    # Visit product page first
    try:
        session.get(f'https://www.matbafix.com/{referer_url}', headers={'User-Agent': HEADERS['User-Agent']}, timeout=30)
    except:
        pass

    # Make API call
    headers = HEADERS.copy()
    headers['Referer'] = f'https://www.matbafix.com/{referer_url}'

    response = session.post(
        f'https://www.matbafix.com/hesapla/hesap.php?hesap={hesap_id}',
        data=params,
        headers=headers,
        timeout=30
    )

    return response


def parse_price(html):
    """Parse price from HTML"""
    m = re.search(r'id="geneltutar"[^>]*>([0-9.,]+)', html)
    if m:
        return m.group(1)
    return None


# Load products
with open('matbaafix_all_products.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("="*80)
print("MATBAAFIX PRICING ANALYZER - SIMPLE VERSION")
print("="*80)

products_to_test = [
    ('1', 'Katalog', 'katalog-baski-fiyatlari'),
    ('4', 'Afiş', 'afis-baski-fiyatlari'),
    ('5', 'Broşür', 'brousur-baski-fiyatlari'),
    ('19', 'Antetli', 'antetli-baski-fiyatlari'),
    ('26', 'Küp Bloknot', 'kup-bloknot-baski-fiyatlari'),
]

results = []

for hesap_id, name, url in products_to_test:
    print(f"\n[{name}] Testing...")

    # Get minimal params
    product_data = next((p for p in data['products'] if p['hesap_param'] == hesap_id), None)
    if not product_data:
        print(f"  Product not found")
        continue

    # Build minimal params (ebat + adet)
    params = {'grafiktutari2': '', 'extratutari2': '', 'extratutari': ''}

    # Find ebat option
    for field_name, field_data in product_data.get('form_fields', {}).items():
        if field_name == 'ebat':
            for opt in field_data.get('options', []):
                if opt.get('value') and opt.get('value') != '0':
                    params['ebat'] = opt['value']
                    break
        elif field_name == 'adet':
            params['adet'] = '500'
        elif field_name == 'kapak' and 'kapak' not in params:
            params['kapak'] = '0'  # Try no cover first
        elif field_name in ['selefon', 'uygulama', 'cilttipi', 'varakyaldiz', 'gofre', 'ozelkesim']:
            params[field_name] = '0'
        elif opt := next((o for o in field_data.get('options', []) if o.get('value') and o.get('value') != '0'), None):
            if field_name not in params:
                params[field_name] = opt['value']

    print(f"  Params: {list(params.keys())[:5]}...")

    # Get price
    response = get_price(hesap_id, params, url)

    if response.status_code == 200 and 'geneltutar' in response.text:
        price = parse_price(response.text)
        print(f"  ✅ {price} TL")
        results.append({'name': name, 'hesap_id': hesap_id, 'price': price, 'success': True})
    else:
        print(f"  ❌ Status: {response.status_code}")
        if 'uyeerror' in response.text:
            print(f"     Session error")
        results.append({'name': name, 'hesap_id': hesap_id, 'success': False})

print("\n" + "="*80)
print("SUMMARY")
print("="*80)
print(f"Tested: {len(results)}")
print(f"Success: {sum(1 for r in results if r['success'])}")
print(f"Failed: {sum(1 for r in results if not r['success'])}")
