#!/usr/bin/env python3
"""Extract field dependencies - improved version"""

import requests
import re
import json

COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526'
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
    """Find initially disabled fields with class 'hesapinput'"""
    disabled = []

    # Pattern 1: disabled attribute in tags
    pattern = r'(?:select|input)[^>]*class="[^"]*hesapinput[^"]*"[^>]*disabled[^>]*name="([^"]+)"'
    for match in re.finditer(pattern, html, re.IGNORECASE):
        disabled.append(match.group(1))

    # Pattern 2: disabled attribute with class in different order
    pattern = r'(?:select|input)[^>]*disabled[^>]*class="[^"]*hesapinput[^"]*"[^>]*name="([^"]+)"'
    for match in re.finditer(pattern, html, re.IGNORECASE):
        if match.group(1) not in disabled:
            disabled.append(match.group(1))

    return disabled


def find_trigger_and_enabled_fields(html):
    """Find trigger field and which fields it enables"""
    trigger = None
    enabled_fields = []

    # Look for: $('#field').change(function() { $('.class').removeAttr('disabled'); })
    pattern = r'\$\([\'"]#([^\'+]+)[\'"]\)\.change\s*\([^)]*\)\s*\{[^}]*\$\([\'"\.](.+?)[\'"\.]\)[^}]*removeAttr\s*\(\s*[\'"]disabled[\'"]\s*\)'

    for match in re.finditer(pattern, html, re.DOTALL):
        trigger = match.group(1)
        target_class = match.group(2)

        # Find all fields with this class
        field_pattern = rf'(?:select|input)[^>]*class="[^"]*{re.escape(target_class)}[^"]*"[^>]*name="([^"]+)"'
        for field_match in re.finditer(field_pattern, html):
            enabled_fields.append(field_match.group(1))

    return trigger, enabled_fields


def find_conditional_disables(html):
    """Find fields that get conditionally enabled/disabled based on other selections"""
    conditionals = []

    # Look for patterns like: if(value == X) { $('#field').removeAttr('disabled'); }
    pattern = r'if\s*\([^)]*value\s*==\s*[\'"]?([^\'"\)]+)[\'"]?[^)]*\)\s*\{[^}]*\$\([\'"]#([^\'+]+)[\'"]\)[^}]*(?:removeAttr|attr)\s*\(\s*[\'"]disabled[\'"]\s*\)'

    for match in re.finditer(pattern, html):
        condition_value = match.group(1)
        target_field = match.group(2)
        conditionals.append({
            "condition": f"value == {condition_value}",
            "target_field": target_field,
            "action": "enable_disable"
        })

    return conditionals


def find_dynamic_option_loaders(html):
    """Find AJAX calls that dynamically load options"""
    loaders = []

    # Pattern: $.ajax({ url: '/hesapla/getir.php?tur=...' })
    pattern = r'\$\([\'"]#([^\'+]+)[\'"]\)\.change\s*\([^)]*\)\s*\{[^}]*\.ajax\s*\(\s*\{[^}]*url:\s*[\'"]([^\'"]*getir[^\'"]*)[\'"]'

    for match in re.finditer(pattern, html, re.DOTALL):
        trigger_field = match.group(1)
        endpoint = match.group(2)
        loaders.append({
            "trigger_field": trigger_field,
            "endpoint": endpoint
        })

    return loaders


def extract_auto_calculations(html):
    """Find fields that auto-calculate based on other fields"""
    calculations = []

    # Pattern: $('#source').keyup(function() { $('#target').val(...) })
    pattern = r'\$\([\'"]#([^\'+]+)[\'"]\)\.(?:keyup|change|blur)\s*\([^)]*\)\s*\{[^}]*\$\([\'"]#([^\'+]+)[\'"]\)\.val'

    for match in re.finditer(pattern, html, re.DOTALL):
        source = match.group(1)
        target = match.group(2)
        calculations.append({
            "source": source,
            "target": target,
            "type": "auto_update"
        })

    return calculations


def analyze_product(url, product_name):
    """Extract dependencies from a product page"""
    print(f"Analyzing {product_name}...")

    try:
        response = requests.get(
            f"https://www.matbafix.com/{url}",
            cookies=COOKIES,
            headers={'User-Agent': 'Mozilla/5.0'},
            timeout=30
        )

        if response.status_code != 200:
            print(f"  Error: HTTP {response.status_code}")
            return None

        html = response.text

        disabled = extract_disabled_fields(html)
        trigger, enabled = find_trigger_and_enabled_fields(html)
        conditionals = find_conditional_disables(html)
        loaders = find_dynamic_option_loaders(html)
        calculations = extract_auto_calculations(html)

        result = {
            "product_name": product_name,
            "url": url,
            "field_dependencies": {
                "initially_disabled": disabled,
                "trigger_field": trigger,
                "enabled_by_trigger": enabled,
                "conditional_enables": conditionals,
                "dynamic_option_loaders": loaders,
                "auto_calculations": calculations
            }
        }

        print(f"  Disabled: {len(disabled)}, Trigger: {trigger}")
        print(f"  Dynamic loaders: {len(loaders)}, Auto-calc: {len(calculations)}")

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
                **data
            })

    output = {
        "products": all_data,
        "summary": {
            "total_products": len(all_data),
            "timestamp": "2025-07-21"
        }
    }

    with open('matbaafix_dependencies.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"\n✓ Saved to matbaafix_dependencies.json")


if __name__ == '__main__':
    main()
