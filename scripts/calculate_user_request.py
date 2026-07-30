import requests
import re
import json

COOKIES = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526'
}

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'Origin': 'https://www.matbafix.com',
    'Referer': 'https://www.matbafix.com/kapakli-bloknot-baski-fiyatlari',
}

params = {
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

def clean_key(s):
    s = s.lower()
    for k, v in {'â':'a', 'ı':'i', 'ğ':'g', 'ö':'o', 'ü':'u', 'ş':'s', 'ç':'c', 'i̇':'i'}.items():
        s = s.replace(k, v)
    return ''.join(c for c in s if c.isalnum())

def main():
    r = requests.post(
        'https://www.matbafix.com/hesapla/hesap.php?hesap=10',
        cookies=COOKIES,
        headers=HEADERS,
        data=params
    )

    html = r.text
    if html.strip() == 'uyeerror':
        print("ERROR: Matbaafix session expired. Please verify PHPSESSID.")
        return
    if html.strip() == 'Yetkisiz kaynak':
        print("ERROR: Request blocked by Origin/Referer verification.")
        return

    # Parse rows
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
            prices[clean_key(label)] = val

    # Fallbacks for totals
    match_genel = re.search(r'id="geneltutar"[^>]*>([0-9.,]+)', html)
    if match_genel:
        prices['geneltutar'] = float(match_genel.group(1).replace('.', '').replace(',', '.'))
    
    match_kk = re.search(r'K\.Kartı.*?([0-9.,]+)\s*<i', html, re.DOTALL) or re.search(r'K\.Kartı[^<]*>([0-9.,]+)', html)
    if match_kk:
        val = (match_kk.group(1) or match_kk.group(2) if match_kk.lastindex and match_kk.lastindex >= 2 else match_kk.group(1)).replace('.', '').replace(',', '.')
        prices['kkarti'] = float(val)

    print("=========================================")
    print("PYTHON LIVE CALCULATION RESULT")
    print("=========================================")
    for k, v in prices.items():
        if k not in ['geneltutar', 'kkarti']:
            print(f"  - {k.padEnd if hasattr(k, 'padEnd') else k:<25}: {v:>10.2f} TL")
    print("-----------------------------------------")
    print(f"Subtotal (Nakit)       : {prices.get('geneltutar', 0.0):.2f} ₺")
    print(f"Credit Card (K.Karti)  : {prices.get('kkarti', 0.0):.2f} ₺")
    print("=========================================")

if __name__ == '__main__':
    main()
