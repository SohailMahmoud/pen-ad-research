#!/usr/bin/env python3
"""Script to test Matbaafix pricing calculation"""
import requests
import re
from urllib.parse import urlencode

session = requests.Session()

# Set headers to mimic browser
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7',
})

# First visit main page
print("Fetching main page...")
try:
    r = session.get('https://www.matbafix.com/', timeout=10)
    print(f"Main page status: {r.status_code}")
    print(f"Cookies: {session.cookies.get_dict()}")
except Exception as e:
    print(f"Error fetching main page: {e}")

# Try the calculator page
print("\nFetching calculator page...")
try:
    r = session.get('https://www.matbafix.com/hesapla/hesap.php?hesap=3', timeout=10)
    print(f"Calculator page status: {r.status_code}")
    print(f"Response length: {len(r.text)}")
    print(f"First 500 chars: {r.text[:500]}")
except Exception as e:
    print(f"Error: {e}")

# Try POST request with user's parameters
print("\nTrying POST request...")
params = {
    'ebats': '2',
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

try:
    r = session.post(
        'https://www.matbafix.com/hesapla/hesap.php?hesap=3',
        data=params,
        headers={'Referer': 'https://www.matbafix.com/hesapla/hesap.php?hesap=3'},
        timeout=10
    )
    print(f"POST status: {r.status_code}")
    print(f"Response: {r.text[:1000]}")

    # Extract pricing info
    if 'TL' in r.text:
        prices = re.findall(r'([\d.,]+\s*TL)', r.text)
        print(f"\nFound prices: {prices}")
except Exception as e:
    print(f"Error: {e}")
