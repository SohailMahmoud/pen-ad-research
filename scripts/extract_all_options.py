#!/usr/bin/env python3
"""
Extract all dropdown options for all 16 Matbaafix products
"""

import requests
import re
import json
from bs4 import BeautifulSoup
from typing import Dict, List, Any

# User's session cookie
COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    '_ga': 'GA1.1.1138427595.1784617842',
    '_gcl_au': '1.1.1455662105.1784617842.457694324.1784618206.1784618205.1733175879.1784618206.1784618205',
    'user': '14526',
    '_ga_1V268BXSX8': 'GS2.1.s1784617842$o1$g1$t1784618285$j53$l0$h260844048'
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'tr-TR,tr;q=0.9,en-US;q=0.8,en;q=0.7',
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

# Common non-form field names to exclude
EXCLUDE_FIELDS = {
    'Designer', 'Publisher', 'copyright', 'description', 'distribution', 'generator',
    'google-site-verification', 'author', 'city', 'contact', 'country', 'language',
    'reply-to', 'revisit', 'robots', 'subject', 'twitter', 'viewport', 'web_author',
    'zipcode', 'il', 'ilce', 'ulke', 'yabanciil', 'yabanciilce', 'isim', 'soyisim',
    'adsoyad', 'email', 'eposta', 'ceptelefon', 'telefon', 'faturaunvan', 'meslek',
    'referans', 'aktivekodu', 'btnaktive', 'btnhizlikayitkaydet', 'kvkk', 'sifre',
    'sifretekrar', 'kayin', 'search', 'rating', 'phone', 'abstract', 'host',
    'url', 'google'
}


def extract_label(soup, field_name):
    """Find the label for a field"""
    # Try to find label by for attribute
    label = soup.find('label', {'for': field_name})
    if label:
        return label.get_text(strip=True)

    # Try to find label near the input
    input_elem = soup.find({'select': True, 'input': True}, {'name': field_name})
    if input_elem:
        parent = input_elem.find_parent(['div', 'p', 'li'])
        if parent:
            label_text = parent.get_text(strip=True)
            # Remove the input element's text from label
            if input_elem.get_text(strip=True):
                label_text = label_text.replace(input_elem.get_text(strip=True), '').strip()
            return label_text
    return ""


def extract_select_options(soup, select):
    """Extract options from a select element"""
    options = []
    for opt in select.find_all('option'):
        value = opt.get('value', '')
        text = opt.get_text(strip=True)
        selected = opt.has_attr('selected')
        options.append({
            'value': value,
            'label': text,
            'selected': selected
        })
    return options


def extract_product_form(url, product_name):
    """Extract all form fields and options from a product page"""
    print(f"Fetching {product_name}...")

    response = requests.get(
        f"https://www.matbafix.com/{url}",
        cookies=COOKIES,
        headers=HEADERS,
        timeout=30
    )

    if response.status_code != 200:
        print(f"  Error: HTTP {response.status_code}")
        return None

    soup = BeautifulSoup(response.text, 'html.parser')

    form_data = {
        'product_name': product_name,
        'url': url,
        'form_fields': {}
    }

    # Find the main form
    main_form = soup.find('form', {'id': 'hesaplama'}) or soup.find('form')

    if main_form:
        # Extract all select fields
        for select in main_form.find_all('select'):
            field_name = select.get('name')
            if not field_name or field_name in EXCLUDE_FIELDS:
                continue

            field_id = select.get('id', '')
            label = extract_label(soup, field_name) or field_name

            field_data = {
                'name': field_name,
                'id': field_id,
                'type': 'select',
                'label': label,
                'options': extract_select_options(soup, select),
                'disabled': select.has_attr('disabled'),
                'required': select.has_attr('required')
            }

            form_data['form_fields'][field_name] = field_data
            print(f"  ✓ {field_name}: {len(field_data['options'])} options")

        # Extract all input fields (text, number, etc.)
        for inp in main_form.find_all('input'):
            field_name = inp.get('name')
            if not field_name or field_name in EXCLUDE_FIELDS:
                continue

            if inp.get('type') in ['hidden', 'submit', 'button']:
                continue

            field_id = inp.get('id', '')
            label = extract_label(soup, field_name) or field_name

            field_data = {
                'name': field_name,
                'id': field_id,
                'type': inp.get('type', 'text'),
                'label': label,
                'placeholder': inp.get('placeholder', ''),
                'value': inp.get('value', ''),
                'disabled': inp.has_attr('disabled'),
                'required': inp.has_attr('required')
            }

            if field_name not in form_data['form_fields']:
                form_data['form_fields'][field_name] = field_data
                print(f"  ✓ {field_name}: text input")

    print(f"  Total fields: {len(form_data['form_fields'])}")
    return form_data


def main():
    all_products = {}

    for product in PRODUCTS:
        form_data = extract_product_form(product['url'], product['name'])
        if form_data:
            all_products[product['url'][:-16]] = {  # Remove -baski-fiyatlari suffix
                'id': product['id'],
                'hesap_param': product['hesap'],
                'name_tr': product['name'],
                'url': product['url'],
                'endpoint': f"/hesapla/hesap.php?hesap={product['hesap']}",
                'form_fields': form_data['form_fields']
            }

    # Save to JSON
    output = {
        'products': list(all_products.values()),
        'metadata': {
            'total_products': len(all_products),
            'timestamp': '2025-07-21'
        }
    }

    with open('matbaafix_all_products.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Extracted {len(all_products)} products")
    print("✓ Saved to matbaafix_all_products.json")


if __name__ == '__main__':
    main()
