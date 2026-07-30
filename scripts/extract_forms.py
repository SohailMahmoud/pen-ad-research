#!/usr/bin/env python3
"""Extract form fields without BeautifulSoup"""

import requests
import re
import json

COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526'
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html',
    'Accept-Language': 'tr-TR,tr;q=0.9',
    'Referer': 'https://www.matbafix.com/'
}

PRODUCTS = [
    {"id": 1, "hesap": "1", "url": "katalog-baski-fiyatlari", "name": "Katalog"},
    {"id": 2, "hesap": "3", "url": "insert-baski-fiyatlari", "name": "Insert"},
    {"id": 3, "hesap": "4", "url": "afis-baski-fiyatlari", "name": "Afiş"},
    {"id": 4, "hesap": "5", "url": "brosur-baski-fiyatlari", "name": "Broşür"},
    {"id": 5, "hesap": "8", "url": "cepli-teklif-dosya-baski-fiyatlari", "name": "Cepli Teklif Dosya"},
    {"id": 6, "hesap": "9", "url": "bloknot-baski-fiyatlari", "name": "Bloknot"},
    {"id": 7, "hesap": "10", "url": "kapakli-bloknot-baski-fiyatlari", "name": "Kapaklı Bloknot"},
    {"id": 8, "hesap": "14", "url": "kitap-baski-fiyatlari", "name": "Kitap"},
    {"id": 9, "hesap": "17", "url": "etiket-baski-fiyatlari", "name": "Etiket"},
    {"id": 10, "hesap": "19", "url": "antetli-baski-fiyatlari", "name": "Antetli"},
    {"id": 11, "hesap": "20", "url": "karton-canta-baski-fiyatlari", "name": "Karton Çanta"},
    {"id": 12, "hesap": "21", "url": "kapi-kolu-askisi-baski-fiyatlari", "name": "Kapı Kolu Askısı"},
    {"id": 13, "hesap": "25", "url": "magnet-baski-fiyatlari", "name": "Magnet"},
    {"id": 14, "hesap": "26", "url": "kup-bloknot-baski-fiyatlari", "name": "Küp Bloknot"},
    {"id": 15, "hesap": "27", "url": "spiralli-defter-baski-fiyatlari", "name": "Spiralli Defter"},
    {"id": 16, "hesap": "29", "url": "masa-sumeni-baski-fiyatlari", "name": "Masa Sümeni"}
]

EXCLUDE = {'adsoyad', 'email', 'ceptelefon', 'telefon', 'isim', 'soyisim', 'referans',
           'meslek', 'faturaunvan', 'aktivekodu', 'btnaktive', 'kvkk', 'sifre',
           'sifretekrar', 'kayin', 'il', 'ilce', 'ulke', 'yabanciil', 'yabanciilce',
           'search', 'rating', 'phone', 'abstract', 'host', 'url', 'google',
           'copyright', 'description', 'generator', 'author', 'city', 'contact',
           'country', 'language', 'reply', 'revisit', 'robots', 'subject',
           'twitter', 'viewport', 'web_author', 'zipcode', 'Designer', 'Publisher',
           'distribution'}


def extract_selects(html):
    """Extract all select elements with their options"""
    selects = {}

    # Find all select blocks
    pattern = r'<select[^>]*name="([^"]+)"[^>]*>(.*?)</select>'
    for match in re.finditer(pattern, html, re.DOTALL):
        field_name = match.group(1)
        if field_name in EXCLUDE:
            continue

        options_html = match.group(2)

        # Extract options
        options = []
        opt_pattern = r'<option[^>]*value="([^"]*)"[^>]*>([^<]*)</option>'
        for opt_match in re.finditer(opt_pattern, options_html):
            value = opt_match.group(1)
            text = opt_match.group(2).strip()
            if text:  # Only add non-empty options
                options.append({"value": value, "label": text})

        if options:
            selects[field_name] = {"type": "select", "options": options}

    return selects


def extract_inputs(html):
    """Extract text/number input fields"""
    inputs = {}

    # Find input elements (text, number, etc.)
    pattern = r'<input[^>]*type="(text|number|tel|email)"[^>]*name="([^"]+)"[^>]*>'
    for match in re.finditer(pattern, html):
        input_type = match.group(1)
        field_name = match.group(2)

        if field_name in EXCLUDE or field_name in inputs:
            continue

        # Extract other attributes
        placeholder = ""
        ph_match = re.search(r'placeholder="([^"]*)"', match.group(0))
        if ph_match:
            placeholder = ph_match.group(1)

        inputs[field_name] = {
            "type": input_type,
            "placeholder": placeholder
        }

    return inputs


def extract_product(url, product_name):
    """Extract form data from a product page"""
    print(f"Fetching {product_name}...")

    try:
        response = requests.get(
            f"https://www.matbafix.com/{url}",
            cookies=COOKIES,
            headers=HEADERS,
            timeout=30
        )

        if response.status_code != 200:
            print(f"  Error: HTTP {response.status_code}")
            return None

        html = response.text

        # Extract form fields
        form_fields = {}
        form_fields.update(extract_selects(html))
        form_fields.update(extract_inputs(html))

        result = {
            "product_name": product_name,
            "url": url,
            "form_fields": form_fields
        }

        print(f"  Found {len(form_fields)} fields")
        for field in list(form_fields.keys())[:5]:
            print(f"    - {field}")
        if len(form_fields) > 5:
            print(f"    ... and {len(form_fields) - 5} more")

        return result

    except Exception as e:
        print(f"  Error: {e}")
        return None


def main():
    all_data = []

    for product in PRODUCTS:
        data = extract_product(product['url'], product['name'])
        if data:
            all_data.append({
                "id": product['id'],
                "hesap_param": product['hesap'],
                "name_tr": product['name'],
                "url": product['url'],
                "endpoint": f"/hesapla/hesap.php?hesap={product['hesap']}",
                "form_fields": data['form_fields']
            })

    output = {
        "products": all_data,
        "metadata": {
            "total_products": len(all_data),
            "timestamp": "2025-07-21"
        }
    }

    with open('matbaafix_all_products.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Saved {len(all_data)} products to matbaafix_all_products.json")


if __name__ == '__main__':
    main()
