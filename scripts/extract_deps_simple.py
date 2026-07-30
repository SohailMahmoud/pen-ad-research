#!/usr/bin/env python3
"""Extract field dependencies - simple approach"""

import requests
import re
import json

COOKIES = {'PHPSESSID': '7glakgm3d9hkr0g5betenotk83', 'modal_shown2': 'yes', 'user': '14526'}

PRODUCTS = [
    (1, "1", "katalog-baski-fiyatlari", "Katalog"),
    (2, "3", "insert-baski-fiyatlari", "Insert"),
    (3, "4", "afis-baski-fiyatlari", "Afiş"),
    (4, "5", "brosur-baski-fiyatlari", "Broşür"),
    (5, "8", "cepli-teklif-dosya-baski-fiyatlari", "Cepli Teklif Dosya"),
    (6, "9", "bloknot-baski-fiyatlari", "Bloknot"),
    (7, "10", "kapakli-bloknot-baski-fiyatlari", "Kapaklı Bloknot"),
    (8, "14", "kitap-baski-fiyatlari", "Kitap"),
    (9, "17", "etiket-baski-fiyatlari", "Etiket"),
    (10, "19", "antetli-baski-fiyatlari", "Antetli"),
    (11, "20", "karton-canta-baski-fiyatlari", "Karton Çanta"),
    (12, "21", "kapi-kolu-askisi-baski-fiyatlari", "Kapı Kolu Askısı"),
    (13, "25", "magnet-baski-fiyatlari", "Magnet"),
    (14, "26", "kup-bloknot-baski-fiyatlari", "Küp Bloknot"),
    (15, "27", "spiralli-defter-baski-fiyatlari", "Spiralli Defter"),
    (16, "29", "masa-sumeni-baski-fiyatlari", "Masa Sümeni")
]


def get_disabled_fields(html):
    """Extract all disabled field names"""
    disabled = []
    # Match: <select ... class="...hesapinput..." ... disabled name="fieldname">
    pattern = r'<(?:select|input)[^>]*class="[^"]*hesapinput[^"]*"[^>]*disabled[^>]*name="([^"]+)"'
    for match in re.finditer(pattern, html, re.IGNORECASE):
        disabled.append(match.group(1))
    return disabled


def get_trigger_fields(html):
    """Find trigger fields that enable others"""
    triggers = []
    # Match: $("#field1,#field2").on('change',function(){ $(".hesapinput").removeAttr('disabled'); })
    pattern = r'\$\([\'"]((?:[^\'"]+,)?[^\'"]*)[\'"]\)\s*\.on\s*\(\s*[\'"]change[\'"]'
    for match in re.finditer(pattern, html):
        trigger_list = match.group(1)
        # Split by comma and clean
        fields = [f.strip('#\'"') for f in trigger_list.split(',')]
        triggers.extend(fields)
    return list(set(triggers))


def get_auto_calculations(html):
    """Find auto-calculated fields"""
    calculations = []
    # Match: $('#source').keyup(function(){ $('#target').val(...); })
    pattern = r'\$\([\'"]#([^\'"]+)[\'"]\)\.(?:keyup|change)\([^)]*\)\{[^}]*\$\([\'"]#([^\'"]+)[\'"]\)\.val'
    for match in re.finditer(pattern, html, re.DOTALL):
        calculations.append({"source": match.group(1), "target": match.group(2)})
    return calculations


def analyze(pid, hesap, url, name):
    print(f"Analyzing {name}...")

    try:
        resp = requests.get(f"https://www.matbafix.com/{url}", cookies=COOKIES, timeout=30)
        html = resp.text

        return {
            "id": pid,
            "hesap_param": hesap,
            "name_tr": name,
            "url": url,
            "dependencies": {
                "initially_disabled": get_disabled_fields(html),
                "trigger_fields": get_trigger_fields(html),
                "auto_calculations": get_auto_calculations(html)
            }
        }
    except Exception as e:
        print(f"  Error: {e}")
        return None


# Run
results = []
for p in PRODUCTS:
    result = analyze(*p)
    if result:
        results.append(result)

# Save
with open('matbaafix_dependencies.json', 'w', encoding='utf-8') as f:
    json.dump({"products": results}, f, ensure_ascii=False, indent=2)

print(f"\nSaved {len(results)} products to matbaafix_dependencies.json")
