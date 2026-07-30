import requests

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
    'Referer': 'https://www.matbafix.com/katalog-baski-fiyatlari',
}

data = {
    "adet": "500",
    "ebat": "1",
    "kapak": "2",
    "kapakkagit": "1",
    "kapakgramaj": "270",
    "kapak5renk": "1",
    "kapakicbaski": "1",
    "kapakselefon": "1",
    "kapaklak": "1",
    "yapraksayisi": "20",
    "kagitcinsi": "1",
    "kagitgramaj": "60",
    "baskirengi": "1",
    "baskitipi": "1",
    "cilttipi": "0"
}

r = requests.post(
    'https://www.matbafix.com/hesapla/hesap.php?hesap=10',
    cookies=COOKIES,
    headers=HEADERS,
    data=data
)

print(r.text)
