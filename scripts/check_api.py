#!/usr/bin/env python3
"""Try different API approaches"""
import requests
import json

session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'X-Requested-With': 'XMLHttpRequest',
})

# Get session
r = session.get('https://www.matbafix.com/', timeout=10)
print(f"Session: {session.cookies.get_dict()}")

# Try with AJAX headers
params = {
    'ebat': '2',
    'adet': '500',
    'icsayfaadet': '4',
    'icsayfacinsi': '1',
    'icsayfagramaji': '90',
    'besrenk': '0',
    'icsayfavernik': '0',
    'katalogcilt': '4'
}

r = session.post(
    'https://www.matbafix.com/hesapla/hesap.php?hesap=3',
    data=params,
    headers={
        'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'Referer': 'https://www.matbafix.com/insert-baski-fiyatlari'
    },
    timeout=10
)

print(f"Status: {r.status_code}")
print(f"Response: {r.text[:2000]}")
print(f"Headers: {dict(r.headers)}")
