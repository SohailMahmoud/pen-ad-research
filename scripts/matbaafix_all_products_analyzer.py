#!/usr/bin/env python3
"""
Comprehensive Matbaafix pricing analyzer for all products
Tests each product to reverse engineer pricing formulas
"""

import requests
import re
import json
import time
import os
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Any
from collections import defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(SCRIPT_DIR) == 'scripts':
    DATA_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..', 'data'))
else:
    DATA_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, 'data'))
    if not os.path.exists(DATA_DIR):
        DATA_DIR = SCRIPT_DIR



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
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Dest': 'empty',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept-Encoding': 'gzip, deflate, br',
}

BASE_URL = "https://www.matbafix.com/hesapla/hesap.php"


@dataclass
class ProductInfo:
    """Product information"""
    id: int
    hesap_param: str
    name_tr: str
    url: str
    form_fields: Dict[str, Any]


@dataclass
class PriceResult:
    """Price calculation result"""
    total: float
    credit: float
    components: Dict[str, float]
    raw_html: str = ""


def load_products() -> List[ProductInfo]:
    """Load all products from JSON file"""
    json_path = os.path.join(DATA_DIR, 'matbaafix_all_products.json')
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    products = []
    for p in data.get('products', []):
        products.append(ProductInfo(
            id=p['id'],
            hesap_param=p['hesap_param'],
            name_tr=p['name_tr'],
            url=p['url'],
            form_fields=p.get('form_fields', {})
        ))
    return products


def clean_html(text):
    text = re.sub(r'<[^>]*>', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def parse_price_response(html: str) -> Dict[str, float]:
    """Parse price response HTML - extract all components"""
    raw_components = {}
    
    # Split by div starting with class="row..." (allowing other attributes)
    parts = re.split(r'<div\s+[^>]*class="row[^"]*"[^>]*>', html, flags=re.IGNORECASE)
    for part in parts[1:]:
        # Extract label from first column (col-lg-7, col-lg-6, etc.)
        col1_match = re.search(r'<div\s+class="col-(?:lg|xs)-([67])\s+col-(?:lg|xs)-\1"[^>]*>(.*?)</div>', part, re.DOTALL | re.IGNORECASE)
        if col1_match:
            label = clean_html(col1_match.group(2)).replace(':', '').strip()
            label = re.sub(r'\s+', ' ', label)
            if not label:
                continue
                
            # Start search for col2 after col1 ends
            col2_part = part[col1_match.end():]
            
            # Extract value from second column (which has class col-lg-5, col-lg-6, etc.)
            col2_match = re.search(r'<div\s+class="col-lg-([56])\s+col-(?:sm|xs)-\1\s*(?:col-xs-\1)?\s*(?:fiyatgizle)?"[^>]*>(.*?)</div>\s*</div>', col2_part, re.DOTALL | re.IGNORECASE)
            
            if col2_match:
                val_text = clean_html(col2_match.group(2))
            else:
                col2_fallback = re.search(r'<div\s+class="col-[^"]*"\s*>(.*?)</div>\s*</div>', col2_part, re.DOTALL | re.IGNORECASE)
                if col2_fallback:
                    val_text = clean_html(col2_fallback.group(1))
                else:
                    val_text = ""
                    
            match = re.search(r'([0-9.,]+)', val_text)
            if match:
                price_str = match.group(1).replace('.', '').replace(',', '.')
                try:
                    raw_components[label] = float(price_str)
                except ValueError:
                    pass

    # Map Turkish keys to standard keys
    key_mapping = {
        'kapak kağıt tutarı': 'kapak_kagit',
        'kapak kağit tutari': 'kapak_kagit',
        'kapak kağıt': 'kapak_kagit',
        'kapak baskı tutarı': 'kapak_baski',
        'kapak baski tutari': 'kapak_baski',
        'kapak iç baskı tutarı': 'kapak_ic_baski',
        'kapak iç baski tutari': 'kapak_ic_baski',
        'kapak 5. renk tutarı': 'kapak_5renk',
        'kapak 5. renk tutari': 'kapak_5renk',
        'kapak laminasyon tutarı': 'kapak_selefon',
        'kapak laminasyon tutari': 'kapak_selefon',
        'kapak lak tutarı': 'kapak_lak',
        'kapak lak tutari': 'kapak_lak',
        'iplik dikiş tutarı': 'iplik_dikis',
        'iplik dikiş tutari': 'iplik_dikis',
        'iplik dikim': 'iplik_dikis',
        'forma kırım tutarı': 'forma_kirim',
        'forma kirim tutari': 'forma_kirim',
        'kırım tutarı': 'kirim',
        'kırım tutari': 'kirim',
        'kirim': 'kirim',
        'tel dikiş tutarı': 'tel_dikis',
        'tel dikiş tutari': 'tel_dikis',
        'tel dikim': 'tel_dikis',
        'iç sayfa kâğıt tutarı': 'icsayfa_kagit',
        'iç sayfa kağıt tutarı': 'icsayfa_kagit',
        'iç sayfa kagit tutari': 'icsayfa_kagit',
        'iç sayfa baskı tutarı': 'icsayfa_baski',
        'iç sayfa baski tutari': 'icsayfa_baski',
        'sayfa kâğıt tutarı': 'sayfa_kagit',
        'sayfa kağıt tutarı': 'sayfa_kagit',
        'sayfa kagit tutari': 'sayfa_kagit',
        'sayfa baskı tutarı': 'sayfa_baski',
        'sayfa baski tutari': 'sayfa_baski',
        'baskı tutarı': 'baski_tutari',
        'baski tutari': 'baski_tutari',
        'mücellit tutarı': 'mucellit_tutari',
        'mücellit tutari': 'mucellit_tutari',
        'nakit tutarı': 'nakit_tutar',
        'nakit tutari': 'nakit_tutar',
        'k.kartı tutarı %10': 'kkarti_tutar',
        'k.karti tutari': 'kkarti_tutar',
        'laminasyon': 'laminasyon',
        'selefon': 'selefon',
        'vernik': 'vernik',
        'extra': 'extra',
        'cilt': 'cilt',
        'zimba': 'zimba',
        'kose': 'kose',
    }

    prices = {}
    def norm(s):
        s = s.lower()
        for k, v in {'â':'a', 'ı':'i', 'ğ':'g', 'ö':'o', 'ü':'u', 'ş':'s', 'ç':'c', 'i̇':'i'}.items():
            s = s.replace(k, v)
        return ''.join(c for c in s if c.isalnum())

    for raw_key, val in raw_components.items():
        norm_key = norm(raw_key)
        mapped = False
        for k_mapped, english_key in key_mapping.items():
            norm_mapped = norm(k_mapped)
            if norm_mapped == norm_key:
                prices[english_key] = val
                mapped = True
                break
        if not mapped:
            prices[norm_key] = val

    # Extract general tutar and kkarti explicitly as fallback or confirmation
    match = re.search(r'id="geneltutar"[^>]*>([0-9.,]+)', html)
    if match:
        prices['genel_tutar'] = float(match.group(1).replace('.', '').replace(',', '.'))
    elif 'nakit_tutar' in prices:
        prices['genel_tutar'] = prices['nakit_tutar']
        
    match_kk = re.search(r'K\.Kartı[^<]*>([0-9.,]+)|K\.Kartı.*?([0-9.,]+)\s*<i', html, re.DOTALL | re.IGNORECASE)
    if match_kk:
        val = (match_kk.group(1) or match_kk.group(2)).replace('.', '').replace(',', '.')
        prices['kkarti'] = float(val)
    elif 'kkarti_tutar' in prices:
        prices['kkarti'] = prices['kkarti_tutar']

    return prices


def calculate_price(product: ProductInfo, params: Dict[str, str]) -> Optional[PriceResult]:
    """Calculate price for a product"""
    url = f"{BASE_URL}?hesap={product.hesap_param}"
    product_url = f"https://www.matbafix.com/{product.url}"

    try:
        # Use session to maintain context
        session = requests.Session()
        # First, visit the product page to establish session context
        session.get(product_url, headers={'User-Agent': HEADERS['User-Agent']}, timeout=30)
        session.cookies.update(COOKIES)

        # Add empty strings for optional fields that might be expected
        params = params.copy()
        if 'grafiktutari2' not in params:
            params['grafiktutari2'] = ''
        if 'extratutari2' not in params:
            params['extratutari2'] = ''
        if 'extratutari' not in params:
            params['extratutari'] = ''

        # Then make the API call with proper referer
        headers = HEADERS.copy()
        headers['Referer'] = product_url

        response = session.post(
            url,
            data=params,
            headers=headers,
            timeout=30
        )

        if response.status_code != 200:
            return None

        # Check for errors
        if response.text.strip() == 'uyeerror':
            return None
        if response.text.strip() == 'ebaterror':
            return None

        prices = parse_price_response(response.text)

        return PriceResult(
            total=prices.get('genel_tutar', 0),
            credit=prices.get('kkarti', prices.get('genel_tutar', 0) * 1.1),
            components=prices,
            raw_html=response.text[:500]  # Store first 500 chars for debugging
        )

    except Exception as e:
        print(f"Error calculating price for {product.name_tr}: {e}")
        return None


def get_default_params(product: ProductInfo) -> Dict[str, str]:
    """Get default parameters for a product"""
    params = {}

    # Find default quantity if present
    if 'adet' in product.form_fields:
        options = product.form_fields['adet'].get('options', [])
        opt_values = [opt.get('value') for opt in options if opt.get('value')]
        if '500' in opt_values:
            params['adet'] = '500'
        elif '1000' in opt_values:
            params['adet'] = '1000'
        elif opt_values:
            params['adet'] = opt_values[0]
        else:
            params['adet'] = '500'

    # Set default custom dimensions if present (for products like Etiket, Magnet)
    if 'abaten' in product.form_fields:
        params['abaten'] = '10'
    if 'ebatboy' in product.form_fields:
        params['ebatboy'] = '10'

    # For each field, find a valid default value
    for field_name, field_data in product.form_fields.items():
        # Skip if already set
        if field_name in params:
            continue
            
        if field_data.get('type') == 'select':
            options = field_data.get('options', [])
            # Skip fields that look optional (grafiktutari, extratutari)
            if 'grafiktutari' in field_name or 'extratutari' in field_name:
                continue

            # For size (ebat), find first valid non-zero option
            if field_name == 'ebat':
                for opt in options:
                    val = opt.get('value', '')
                    label = opt.get('label', '')
                    if val and val != '0' and 'SEÇ' not in label.upper():
                        params[field_name] = val
                        break
            # For fields with 0 as a valid option (selefon, uygulama, etc.), prefer 0
            elif field_name in ['selefon', 'uygulama', 'cilttipi', 'varakyaldiz', 'gofre', 'ozelkesim', 'cdtutacagi']:
                params[field_name] = '0'
            # For paper type, grammage, binding - use first valid option
            else:
                for opt in options:
                    val = opt.get('value', '')
                    if val and val != '0':
                        params[field_name] = val
                        break

    return params


def test_product_basic(product: ProductInfo) -> Dict[str, Any]:
    """Test a product with basic parameters"""
    print(f"\n{'='*70}")
    print(f"Testing: {product.name_tr} (hesap={product.hesap_param})")
    print(f"{'='*70}")

    # Get default parameters
    params = get_default_params(product)

    print(f"Default params: {params}")

    # Calculate price
    result = calculate_price(product, params)

    if result:
        print(f"✓ Total: {result.total:.2f} TL")
        print(f"✓ Credit: {result.credit:.2f} TL")
        print(f"✓ Components: {list(result.components.keys())}")

        return {
            'product': product.name_tr,
            'hesap_id': product.hesap_param,
            'success': True,
            'total': result.total,
            'components': result.components,
            'params': params
        }
    else:
        print(f"✗ Failed to calculate price")
        return {
            'product': product.name_tr,
            'hesap_id': product.hesap_param,
            'success': False,
            'error': 'No response'
        }


def analyze_quantity_effect(product: ProductInfo, base_params: Dict[str, str]) -> List[Dict]:
    """Analyze quantity effect for a product"""
    if 'adet' not in product.form_fields:
        return []

    # Get available quantities from form fields
    options = product.form_fields['adet'].get('options', [])
    available_quantities = [opt.get('value') for opt in options if opt.get('value')]
    
    # Select up to 6 representative quantities to test
    if len(available_quantities) <= 6:
        quantities = available_quantities
    else:
        # Take a selection of quantities
        indices = [0, min(1, len(available_quantities)-1), min(2, len(available_quantities)-1), 
                   min(len(available_quantities)//2, len(available_quantities)-1), 
                   min(len(available_quantities)*3//4, len(available_quantities)-1),
                   len(available_quantities)-1]
        indices = sorted(list(set(indices)))
        quantities = [available_quantities[idx] for idx in indices]

    results = []
    print(f"\n  Quantity test:")
    for qty in quantities:
        params = base_params.copy()
        params['adet'] = qty

        result = calculate_price(product, params)
        if result:
            results.append({
                'quantity': int(qty),
                'total': result.total,
                'components': result.components
            })
            print(f"    {qty}: {result.total:.2f} TL")

    return results


def main():
    """Main analysis function"""
    print("="*80)
    print("MATBAAFIX ALL PRODUCTS PRICING ANALYZER")
    print("="*80)

    # Load products
    products = load_products()
    print(f"Loaded {len(products)} products")

    print(f"Analyzing {len(products)} products...")

    all_results = []

    for i, product in enumerate(products, 1):
        print(f"\n[{i}/{len(products)}] {product.name_tr}")

        # Basic test
        basic_result = test_product_basic(product)
        all_results.append(basic_result)

        if not basic_result['success']:
            continue

        # Quantity effect test
        qty_results = analyze_quantity_effect(product, basic_result['params'])
        basic_result['quantity_effects'] = qty_results

        # Small delay between requests
        time.sleep(0.5)

    # Save results
    output = {
        'timestamp': '2025-07-21',
        'total_products_tested': len(products),
        'successful': sum(1 for r in all_results if r.get('success')),
        'results': all_results
    }

    out_path = os.path.join(DATA_DIR, 'all_products_pricing_results.json')
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print(f"Products tested: {len(products)}")
    print(f"Successful: {output['successful']}")
    print(f"Failed: {len(products) - output['successful']}")
    print("\nResults saved to all_products_pricing_results.json")

    # Print successful products
    print("\n✓ Successfully tested:")
    for r in all_results:
        if r.get('success'):
            print(f"  - {r['product']}: {r['total']:.2f} TL (base price)")


if __name__ == '__main__':
    main()
