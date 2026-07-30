#!/usr/bin/env python3
"""Extract field dependencies and JavaScript logic from all product pages"""

import requests
import re
import json

COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526'
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Accept': 'text/html',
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


def extract_disabled_fields(html):
    """Find initially disabled fields"""
    disabled = []
    pattern = r'<select[^>]*class="[^"]*hesapinput[^"]*"[^>]*disabled[^>]*name="([^"]+)"'
    for match in re.finditer(pattern, html):
        disabled.append(match.group(1))

    # Also check input fields
    pattern = r'<input[^>]*class="[^"]*hesapinput[^"]*"[^>]*disabled[^>]*name="([^"]+)"'
    for match in re.finditer(pattern, html):
        disabled.append(match.group(1))

    return disabled


def find_trigger_field(html):
    """Find what field triggers enable of others"""
    # Look for change events that enable fields
    pattern = r'\.change\(\s*\)\s*->[^(]*\([^)]*\)\s*{\s*[^}]*removeAttr\([\'"]disabled[\'"]\)'
    if re.search(pattern, html):
        # Find which element has this change handler
        trigger_pattern = r'\$\([\'"]#([^\'+]+)[\'"]\)\.change'
        match = re.search(trigger_pattern, html)
        if match:
            return match.group(1)

    # Alternative pattern
    trigger_pattern = r'\$\([\'"]#([^\'+]+)[\'"]\)[^}]+\.change\s*\([^)]*\)[^{]+{\s*[^}]*\$\(\'[.]hesapinput\'\)'
    match = re.search(trigger_pattern, html)
    if match:
        return match.group(1)

    return "unknown"


def find_field_dependencies(html):
    """Extract all field dependency logic"""
    dependencies = {
        "initially_disabled": [],
        "trigger_field": None,
        "conditional_enables": [],
        "auto_calculations": [],
        "dynamic_loaders": []
    }

    # Find disabled fields
    disabled = extract_disabled_fields(html)
    dependencies["initially_disabled"] = disabled

    # Find trigger field
    trigger = find_trigger_field(html)
    if trigger:
        dependencies["trigger_field"] = trigger

    # Find auto-calculated fields (keyup/change handlers that update other fields)
    calc_pattern = r'\$\([\'"]#([^\'+]+)[\'"]\)\.keyup\s*\([^)]*\)[^{]+{\s*[^}]*\$\([\'"]#([^\'+]+)[\'"]\)\.val'
    for match in re.finditer(calc_pattern, html):
        dependencies["auto_calculations"].append({
            "source": match.group(1),
            "target": match.group(2),
            "type": "calculation"
        })

    # Find dynamic option loaders (AJAX calls to getir.php)
    ajax_pattern = r'\.ajax\s*\(\s*\{\s*url:[^\'"]*[\'"]([^\'"]+getir[^\'"]*)[\'"]'
    for match in re.finditer(ajax_pattern, html):
        dependencies["dynamic_loaders"].append({
            "endpoint": match.group(1),
            "type": "dynamic_options"
        })

    # Find conditional enables based on select changes
    conditional_pattern = r'\$\([\'"]#([^\'+]+)[\'"]\)\.change\s*\([^)]*\)[^{]+({[^}]*})'
    for match in re.finditer(conditional_pattern, html):
        field_name = match.group(1)
        callback = match.group(2)

        # Check if this enables/disables other fields
        if "disabled" in callback or "removeAttr" in callback or "attr" in callback:
            dependencies["conditional_enables"].append({
                "trigger": field_name,
                "action": "conditional_enable_disable"
            })

    return dependencies


def find_ajax_endpoints(html):
    """Find all AJAX calculation endpoints"""
    endpoints = []

    # Find calculation endpoint
    calc_pattern = r'url:\s*[\'"]([^\'"]*hesap\.php\?hesap=[^\'"]*)[\'"]'
    for match in re.finditer(calc_pattern, html):
        endpoints.append({
            "type": "calculation",
            "url": match.group(1),
            "method": "POST"
        })

    # Find order endpoint
    order_pattern = r'url:\s*[\'"]([^\'"]*hesap\.php\?hesap=[^\'"]*&siparis=1)[\'"]'
    for match in re.finditer(order_pattern, html):
        endpoints.append({
            "type": "order",
            "url": match.group(1),
            "method": "POST"
        })

    return endpoints


def extract_field_validations(html):
    """Extract validation rules and error messages"""
    validations = []

    # Find error response handling
    error_pattern = r'if\s*\(\$\.trim\(donen_veri\)\s*==\s*[\'"]([^\'"]+)[\'"]\)[^{]+({[^}]+})'
    for match in re.finditer(error_pattern, html):
        error_code = match.group(1)
        handler = match.group(2)

        # Extract error message if present
        msg_pattern = r'text:[\'"]\s*([^\'"]+)\s*[\'"]'
        msg_match = re.search(msg_pattern, handler)
        message = msg_match.group(1) if msg_match else ""

        validations.append({
            "error_code": error_code,
            "message": message
        })

    return validations


def analyze_product(url, product_name):
    """Extract dependencies from a product page"""
    print(f"Analyzing {product_name}...")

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

        result = {
            "product_name": product_name,
            "url": url,
            "dependencies": find_field_dependencies(html),
            "ajax_endpoints": find_ajax_endpoints(html),
            "validations": extract_field_validations(html)
        }

        print(f"  Found {len(result['dependencies']['initially_disabled'])} initially disabled fields")
        print(f"  Trigger field: {result['dependencies']['trigger_field']}")
        print(f"  Auto-calculations: {len(result['dependencies']['auto_calculations'])}")
        print(f"  Dynamic loaders: {len(result['dependencies']['dynamic_loaders'])}")

        return result

    except Exception as e:
        print(f"  Error: {e}")
        return None


def main():
    all_data = []

    for product in PRODUCTS:
        data = analyze_product(product['url'], product['name'])
        if data:
            all_data.append({
                "id": product['id'],
                "hesap_param": product['hesap'],
                "name_tr": product['name'],
                "url": product['url'],
                **data
            })

    output = {
        "products": all_data,
        "metadata": {
            "total_products": len(all_data),
            "timestamp": "2025-07-21"
        }
    }

    with open('matbaafix_dependencies.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Saved dependencies to matbaafix_dependencies.json")


if __name__ == '__main__':
    main()
