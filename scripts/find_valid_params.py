#!/usr/bin/env python3
"""Find valid parameter values for Matbaafix calculator"""
import requests
import re

session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Accept': 'text/html',
})

# Get initial session
r = session.get('https://www.matbafix.com/', timeout=10)
print(f"Session cookie: {session.cookies.get_dict()}")

# Test different ebats values
print("\n=== Testing ebats values ===")
base_params = {
    'adet': '500',
    'icsayfaadet': '4',
    'icsayfacinsi': '1',
    'icsayfagramaji': '90',
    'besrenk': '0',
    'icsayfavernik': '0',
    'katalogcilt': '4'
}

for ebats in range(0, 50):
    params = base_params.copy()
    params['ebats'] = str(ebats)

    r = session.post(
        'https://www.matbafix.com/hesapla/hesap.php?hesap=3',
        data=params,
        headers={'Referer': 'https://www.matbafix.com/'},
        timeout=10
    )

    if r.status_code == 200 and 'ebaterror' not in r.text:
        print(f"ebats={ebats}: SUCCESS!")
        print(f"Response preview: {r.text[:500]}")
        break
else:
    print("No valid ebats found in 0-49")

# Test katalogcilt values
print("\n=== Testing katalogcilt values ===")
test_params = base_params.copy()
test_params['ebats'] = '2'  # Use user's value

for cilt in range(0, 20):
    params = test_params.copy()
    params['katalogcilt'] = str(cilt)

    r = session.post(
        'https://www.matbafix.com/hesapla/hesap.php?hesap=3',
        data=params,
        headers={'Referer': 'https://www.matbafix.com/'},
        timeout=10
    )

    if r.status_code == 200 and 'ebaterror' not in r.text:
        print(f"katalogcilt={cilt}: SUCCESS!")
        break
