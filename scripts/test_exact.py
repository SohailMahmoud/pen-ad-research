import requests

cookies = {
    'PHPSESSID': '7glakgm3d9hkr0g5betenotk83',
    'modal_shown2': 'yes',
    'user': '14526',
    '_ga': 'GA1.1.1138427595.1784617842',
    '_gcl_au': '1.1.1455662105.1784617842.457694324.1784618206.1784618205.1733175879.1784618206.1784618205',
    '_ga_1V268BXSX8': 'GS2.1.s1784626385$o2$g1$t1784626386$j59$l0$h1250899501'
}

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9',
    'X-Requested-With': 'XMLHttpRequest',
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'Origin': 'https://www.matbafix.com',
    'Referer': 'https://www.matbafix.com/kup-bloknot-baski-fiyatlari',
}

data = {
    'ebat': '5',
    'adet': '250',
    'kapak': '0',
    'yapraksayisi': '100',
    'kagitcinsi': '1',
    'kagitgramaj': '70',
    'baskirengi': '1',
    'baskitipi': '1',
    'katalogcilt': '1',
    'grafiktutari2': '',
    'extratutari2': '',
    'extratutari': ''
}

r = requests.post(
    'https://www.matbafix.com/hesapla/hesap.php?hesap=26',
    cookies=cookies,
    headers=headers,
    data=data
)

print("Status Code:", r.status_code)
print("Response Text:")
print(r.text)
