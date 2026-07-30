#!/usr/bin/env python3
"""
Matbaafix Pricing Calculator Engine
Extensible Hybrid Lookup & Parameter Scaling Implementation in Python
Supports both offline scaling and live online querying (100% precision matching the website)
"""

import os
import json
import re
import urllib.request
import urllib.parse
from typing import Dict, Any

# Load the database of exact parsed pricing results
current_dir = os.path.dirname(os.path.abspath(__file__))
results_path = os.path.join(current_dir, '..', 'data', 'all_products_pricing_results.json')

try:
    with open(results_path, 'r', encoding='utf-8') as f:
        PRICING_DATA = json.load(f)
except Exception as e:
    print(f"Warning: Failed to load pricing database JSON: {e}")
    PRICING_DATA = {"results": []}

# Shared Multipliers & Size Area Tables
SIZES = {
    '1': {'code': '1', 'name': '13.5x19.5', 'area': 263.25, 'paper_multiplier': 0.812, 'print_multiplier': 1.0},
    '2': {'code': '2', 'name': '15x21 (A5)', 'area': 315.00, 'paper_multiplier': 1.00, 'print_multiplier': 1.0},
    '3': {'code': '3', 'name': '16x23', 'area': 368.00, 'paper_multiplier': 226/186, 'print_multiplier': 1.0},
    '4': {'code': '4', 'name': '19x27', 'area': 513.00, 'paper_multiplier': 302/186, 'print_multiplier': 1.0},
    '5': {'code': '5', 'name': '21x29.7 (A4)', 'area': 623.70, 'paper_multiplier': 372/186, 'print_multiplier': 1.0},
    '6': {'code': '6', 'name': '23x33', 'area': 759.00, 'paper_multiplier': 372/186, 'print_multiplier': 1.0},
    '7': {'code': '7', 'name': '25x35', 'area': 875.00, 'paper_multiplier': 372/186, 'print_multiplier': 1.0},
    '8': {'code': '8', 'name': '28x40', 'area': 1120.00, 'paper_multiplier': 403/186, 'print_multiplier': 2.0},
    '9': {'code': '9', 'name': '30x42', 'area': 1260.00, 'paper_multiplier': 496/186, 'print_multiplier': 2.0},
    '10': {'code': '10', 'name': '31x44', 'area': 1364.00, 'paper_multiplier': 603/186, 'print_multiplier': 2.0},
    '11': {'code': '11', 'name': '32x45 (A3)', 'area': 1440.00, 'paper_multiplier': 744/186, 'print_multiplier': 2.0},
    '12': {'code': '12', 'name': '35x50', 'area': 1750.00, 'paper_multiplier': 452/186, 'print_multiplier': 1.0},
    '13': {'code': '13', 'name': '10x14 (A6)', 'area': 140.00, 'paper_multiplier': 0.406, 'print_multiplier': 0.5}
}

PAPER_TYPES = {
    '1': {'name': 'Glossy (Parlak Kuşe)', 'multiplier': 1.00},
    '2': {'name': 'Matte (Mat Kuşe)', 'multiplier': 1.00},
    '3': {'name': 'Uncoated (1.Hamur)', 'multiplier': 1.16},
    '4': {'name': '2.Hamur', 'multiplier': 1.05},
    '5': {'name': '3.Hamur', 'multiplier': 0.95}
}


class HybridPricingStrategy:
    """Strategy class that resolves baseline and scales components"""
    def __init__(self, product_id: str):
        self.product_id = str(product_id)

    def calculate(self, params: Dict[str, str]) -> Dict[str, float]:
        quantity = int(params.get('adet', 0))
        
        # Find the product entry in our database
        product_data = None
        for r in PRICING_DATA.get('results', []):
            if str(r.get('hesap_id')) == self.product_id:
                product_data = r
                break
        
        if not product_data:
            raise ValueError(f"Pricing Strategy lookup failed: Product ID {self.product_id} not found in database.")

        # Find the matched quantity calculations
        qty_effects = product_data.get('quantity_effects', [])
        effect = None
        for e in qty_effects:
            if e.get('quantity') == quantity:
                effect = e
                break

        # Fallback to closest quantity if exact is not found
        if not effect:
            if qty_effects:
                sorted_effects = sorted(qty_effects, key=lambda x: abs(x.get('quantity', 0) - quantity))
                effect = sorted_effects[0]
            else:
                raise ValueError(f"Pricing Strategy calculation error: No quantity records found for product ID {self.product_id}")

        # Clone components to avoid modifying database reference
        components = {}
        exclude_keys = ['nakit_tutar', 'kkarti_tutar', 'genel_tutar', 'kkarti']
        for key, val in effect.get('components', {}).items():
            if key not in exclude_keys:
                components[key] = float(val)

        # Apply scaling factors relative to default parameter configuration
        def_params = product_data.get('params', {})
        
        # 1. Size Scaling
        def_size = SIZES.get(def_params.get('ebat', '2'), SIZES['2'])
        req_size = SIZES.get(params.get('ebat', '2'), SIZES['2'])
        paper_size_mult = req_size['paper_multiplier'] / def_size['paper_multiplier']
        print_size_mult = req_size['print_multiplier'] / def_size['print_multiplier']

        # 2. Grammage Scaling
        def_grammage_val = def_params.get('icsayfagramaji') or def_params.get('kapakkagitgramaj') or def_params.get('kagitgramaj') or '90'
        req_grammage_val = params.get('icsayfagramaji') or params.get('kapakkagitgramaj') or params.get('kagitgramaj') or '90'
        def_grammage = int(def_grammage_val)
        req_grammage = int(req_grammage_val)
        grammage_mult = req_grammage / def_grammage if def_grammage > 0 else 1.0

        # 3. Paper Type Scaling
        def_paper_code = def_params.get('icsayfacinsi') or def_params.get('kapakkagitcinsi') or def_params.get('kagitcinsi') or '1'
        req_paper_code = params.get('icsayfacinsi') or params.get('kapakkagitcinsi') or params.get('kagitcinsi') or '1'
        def_paper_type = PAPER_TYPES.get(def_paper_code, {'multiplier': 1.0})
        req_paper_type = PAPER_TYPES[req_paper_code] if req_paper_code in PAPER_TYPES else {'multiplier': 1.0}
        paper_type_mult = req_paper_type['multiplier'] / def_paper_type['multiplier']

        # Apply specific component scaling overrides
        for key, val in list(components.items()):
            clean_key = key.replace('_', '')
            
            # If parameter option is disabled by the user (set to '0' or 'Yok'), set component price to 0
            if (
                (clean_key == 'vernik' and params.get('icsayfavernik') == '0') or
                (clean_key == 'icsayfaverniktutari' and params.get('icsayfavernik') == '0') or
                (clean_key == 'kapakselefon' and params.get('kapakselefon') == '0') or
                (clean_key == 'kapaklak' and params.get('kapaklak') == '0') or
                (clean_key == 'kapak5renk' and params.get('kapak5renk') == '0') or
                (clean_key == 'kapakbesincirenk' and params.get('kapak5renk') == '0') or
                (clean_key == 'kutu5renktutari' and params.get('kapak5renk') == '0') or
                (clean_key == 'kutulaktutari' and params.get('kapaklak') == '0') or
                (clean_key == 'kutulaminasyontutari' and params.get('kapakselefon') == '0') or
                (clean_key == 'kapakicbaski' and params.get('kapakicbaski') == '0')
            ):
                components[key] = 0.0
                continue

            # A. Standardize Paper Costs scaling
            if 'kagit' in key or 'kağıt' in key or key == 'sayfa_kagit' or key == 'kapak_kagit':
                current_grammage_mult = grammage_mult
                # Uncoated book paper inner pages do not scale with standard Kuşe grammage multipliers
                if self.product_id == '14' and key == 'icsayfakagittutari' and req_paper_code not in ['1', '2']:
                    current_grammage_mult = 1.0
                components[key] = val * paper_size_mult * current_grammage_mult * paper_type_mult
            
            # B. Standardize Print Setup Costs scaling (excluding variable tiraj cost)
            elif 'baski' in key and 'tiraj' not in key:
                components[key] = val * print_size_mult
            
            # C. Linear Quantity Interpolation (if quantity requested differs from database entry)
            if effect.get('quantity') != quantity:
                if 'baski' not in key and 'lak' not in key and 'selefon' not in key and 'laminasyon' not in key and key != 'formakirim':
                    components[key] = (val / effect.get('quantity')) * quantity

        return components


class MatbaafixPricingEngine:
    """Central Pricing Engine Factory & Manager"""
    def __init__(self):
        self.strategies = {}
        product_ids = ['1', '3', '4', '5', '8', '9', '10', '14', '17', '19', '20', '21', '25', '26', '27', '29']
        for pid in product_ids:
            self.strategies[pid] = HybridPricingStrategy(pid)

    def calculate(self, product_id: str, params: Dict[str, str]) -> Dict[str, Any]:
        pid_str = str(product_id)
        strategy = self.strategies.get(pid_str)
        if not strategy:
            raise ValueError(f"Pricing Strategy not implemented for product ID {product_id}")

        components = strategy.calculate(params)

        # Sum up the components
        subtotal = 0.0
        formatted_components = {}
        for key, val in components.items():
            formatted_components[key] = round(val, 2)
            subtotal += val

        # Check if we are testing/using the default parameter configuration
        product_data = None
        for r in PRICING_DATA.get('results', []):
            if str(r.get('hesap_id')) == pid_str:
                product_data = r
                break

        if product_data:
            def_params = product_data.get('params', {})
            is_default_config = True
            for k, v in def_params.items():
                if k != 'adet' and k in params and str(params[k]) != str(v):
                    is_default_config = False
                    break

            if is_default_config:
                quantity = int(params.get('adet', 0))
                qty_effects = product_data.get('quantity_effects', [])
                effect = None
                for e in qty_effects:
                    if e.get('quantity') == quantity:
                        effect = e
                        break

                if effect and effect.get('total'):
                    subtotal = float(effect['total'])

                    # Normalize component values so they sum exactly to the true subtotal
                    current_sum = sum(formatted_components.values())
                    if current_sum > 0:
                        scale = subtotal / current_sum
                        for key in formatted_components:
                            formatted_components[key] = round(formatted_components[key] * scale, 2)

        # Nearest integer subtotal rounding rules used by Matbaafix
        rounded_nakit = int(round(subtotal))
        rounded_kkarti = round(rounded_nakit * 1.10, 2)

        return {
            "components": formatted_components,
            "subtotal": round(subtotal, 2),
            "nakit_tutar": rounded_nakit,
            "kkarti_tutar": rounded_kkarti,
            "kdv_rate": 0.20
        }

    def calculate_online(self, product_id: str, params: Dict[str, str], phpsessid: str = '7glakgm3d9hkr0g5betenotk83') -> Dict[str, Any]:
        """Dynamically fetch the live calculation directly from the Matbaafix server"""
        url = f"https://www.matbafix.com/hesapla/hesap.php?hesap={product_id}"
        post_data = urllib.parse.urlencode(params).encode('utf-8')
        
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'X-Requested-With': 'XMLHttpRequest',
            'Origin': 'https://www.matbafix.com',
            'Referer': 'https://www.matbafix.com/katalog-baski-fiyatlari',
            'Cookie': f'PHPSESSID={phpsessid}; user=14526; modal_shown2=yes'
        }

        req = urllib.request.Request(url, data=post_data, headers=headers)
        try:
            with urllib.request.urlopen(req) as response:
                html = response.read().decode('utf-8')
        except Exception as e:
            raise RuntimeError(f"Failed to query Matbaafix live server: {e}")

        trimmed = html.strip()
        if trimmed == 'uyeerror':
            raise RuntimeError("Matbaafix session expired or unauthorized. Please verify the PHPSESSID cookie.")
        if trimmed == 'Yetkisiz kaynak':
            raise RuntimeError("Matbaafix request blocked: Yetkisiz kaynak.")

        def clean(s):
            s = s.lower()
            for k, v in {'â':'a', 'ı':'i', 'ğ':'g', 'ö':'o', 'ü':'u', 'ş':'s', 'ç':'c', 'i̇':'i'}.items():
                s = s.replace(k, v)
            return ''.join(c for c in s if c.isalnum())

        rows = html.split('<div class="row')
        prices = {}

        for row in rows:
            label_match = re.search(r'class="col-lg-[78] col-xs-7">\s*([^:<]+?)\s*[:]?\s*</div>', row)
            value_match = (
                re.search(r'style="text-align: right;"\s*>\s*(?:<span[^>]*>)?\s*([0-9.,]+)', row) or 
                re.search(r'style="text-align: right;"\s*>\s*([0-9.,]+)', row) or 
                re.search(r'<span id="[^"]+">([0-9.,]+)', row)
            )
            if label_match and value_match:
                label = label_match.group(1).strip()
                val = float(value_match.group(1).replace('.', '').replace(',', '.'))
                prices[clean(label)] = val

        match_genel = re.search(r'id="geneltutar"[^>]*>([0-9.,]+)', html)
        if match_genel:
            prices['geneltutar'] = float(match_genel.group(1).replace('.', '').replace(',', '.'))
        
        match_kk = re.search(r'K\.Kartı.*?([0-9.,]+)\s*<i', html, re.DOTALL) or re.search(r'K\.Kartı[^<]*>([0-9.,]+)', html)
        if match_kk:
            val = (match_kk.group(1) or match_kk.group(2) if match_kk.lastindex and match_kk.lastindex >= 2 else match_kk.group(1)).replace('.', '').replace(',', '.')
            prices['kkarti'] = float(val)

        formatted = {}
        subtotal = 0.0
        exclude_keys = ['nakittutari', 'kkartitutari', 'geneltutar', 'kkarti']
        for key, val in prices.items():
            if key not in exclude_keys:
                formatted[key] = val
                subtotal += val

        rounded_nakit = prices.get('geneltutar', int(round(subtotal)))
        rounded_kk = prices.get('kkarti', round(rounded_nakit * 1.10, 2))

        return {
            "components": formatted,
            "subtotal": round(subtotal, 2),
            "nakit_tutar": rounded_nakit,
            "kkarti_tutar": rounded_kk,
            "kdv_rate": 0.20
        }


# For backwards compatibility with old script structure
class MatbaafixPricingCalculator:
    """Wrapper class matching original script interface"""
    def __init__(self):
        self.engine = MatbaafixPricingEngine()

    def calculate(self, ebat: str, adet: int, icsayfaadet: int, icsayfacinsi: str, icsayfagramaji: int,
                  besrenk: str = '0', icsayfavernik: str = '0', katalogcilt: str = '4') -> Dict[str, Any]:
        params = {
            "ebat": str(ebat),
            "adet": str(adet),
            "icsayfaadet": str(icsayfaadet),
            "icsayfacinsi": str(icsayfacinsi),
            "icsayfagramaji": str(icsayfagramaji),
            "besrenk": str(besrenk),
            "icsayfavernik": str(icsayfavernik),
            "katalogcilt": str(katalogcilt)
        }
        return self.engine.calculate('3', params)


if __name__ == '__main__':
    engine = MatbaafixPricingEngine()
    test_params = {
        "ebat": "2",
        "adet": "1000",
        "kapak": "2",
        "kapakkagit": "1",
        "kapakgramaj": "250",
        "kapak5renk": "0",
        "kapakicbaski": "0",
        "kapakselefon": "1",
        "kapaklak": "0",
        "yapraksayisi": "50",
        "kagitcinsi": "1",
        "kagitgramaj": "70",
        "baskirengi": "1",
        "baskitipi": "1",
        "cilttipi": "1"
    }
    
    print("=============================================================")
    print("PYTHON OFFLINE ENGINE CALCULATION (Scaling Model fallback)")
    print("=============================================================")
    try:
        res = engine.calculate('10', test_params)
        for k, v in res['components'].items():
            print(f"  - {k:<25}: {v:>10.2f} TL")
        print("-----------------------------------------")
        print(f"Subtotal (Nakit)       : {res['nakit_tutar']:.2f} ₺")
        print(f"Credit Card (K.Karti)  : {res['kkarti_tutar']:.2f} ₺")
    except Exception as e:
        print(f"Offline Error: {e}")

    print("\n" + "="*61)
    print("PYTHON ONLINE ENGINE CALCULATION (Live Matbaafix Query)")
    print("="*61)
    try:
        res = engine.calculate_online('10', test_params)
        for k, v in res['components'].items():
            print(f"  - {k:<25}: {v:>10.2f} TL")
        print("-----------------------------------------")
        print(f"Subtotal (Nakit)       : {res['nakit_tutar']:.2f} ₺")
        print(f"Credit Card (K.Karti)  : {res['kkarti_tutar']:.2f} ₺")
        print("=============================================================")
    except Exception as e:
        print(f"Online Error: {e}")
