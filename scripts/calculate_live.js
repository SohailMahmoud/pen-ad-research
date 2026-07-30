const http = require('https');
const querystring = require('querystring');

const params = {
  ebat: '2',
  adet: '1000',
  kapak: '2',
  kapakkagit: '1',
  kapakgramaj: '250',
  kapak5renk: '0',
  kapakicbaski: '0',
  kapakselefon: '1',
  kapaklak: '0',
  yapraksayisi: '50',
  kagitcinsi: '1',
  kagitgramaj: '70',
  baskirengi: '1',
  baskitipi: '1',
  cilttipi: '1'
};

const postData = querystring.stringify(params);

const options = {
  hostname: 'www.matbafix.com',
  port: 443,
  path: '/hesapla/hesap.php?hesap=10',
  method: 'POST',
  headers: {
    'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'Content-Length': Buffer.byteLength(postData),
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest',
    'Origin': 'https://www.matbafix.com',
    'Referer': 'https://www.matbafix.com/kapakli-bloknot-baski-fiyatlari',
    'Cookie': 'PHPSESSID=7glakgm3d9hkr0g5betenotk83; user=14526; modal_shown2=yes'
  }
};

const req = http.request(options, (res) => {
  let data = '';
  res.on('data', (chunk) => { data += chunk; });
  res.on('end', () => {
    // Parse using clean regex
    const clean = (s) => {
      s = s.toLowerCase();
      for (const [k, v] of Object.entries({'â':'a', 'ı':'i', 'ğ':'g', 'ö':'o', 'ü':'u', 'ş':'s', 'ç':'c', 'i̇':'i'})) {
        s = s.replace(new RegExp(k, 'g'), v);
      }
      return s.replace(/[^a-z0-9]/g, '');
    };

    const rows = data.split(/<div class="row[^"]*"[^>]*>/);
    const prices = {};

    rows.forEach(row => {
      const labelMatch = row.match(/<div class="col-lg-[78] col-xs-7">\s*([^:<]+?)\s*[:]?\s*<\/div>/);
      const valueMatch = row.match(/<div style="text-align: right;"\s*>\s*(?:<span[^>]*>)?\s*([0-9.,]+)/) || row.match(/<div style="text-align: right;"\s*>\s*([0-9.,]+)/) || row.match(/<span id="[^"]+">([0-9.,]+)/);
      if (labelMatch && valueMatch) {
        const rawLabel = labelMatch[1].trim();
        const val = parseFloat(valueMatch[1].replace(/\./g, '').replace(',', '.'));
        prices[clean(rawLabel)] = val;
      }
    });

    const matchGenel = data.match(/id="geneltutar"[^>]*>([0-9.,]+)/);
    if (matchGenel) {
      prices['geneltutar'] = parseFloat(matchGenel[1].replace(/\./g, '').replace(',', '.'));
    }
    const matchKK = data.match(/K\.Kartı.*?([0-9.,]+)\s*<i/s) || data.match(/K\.Kartı[^<]*>([0-9.,]+)/);
    if (matchKK) {
      prices['kkarti'] = parseFloat((matchKK[1] || matchKK[2]).replace(/\./g, '').replace(',', '.'));
    }

    console.log("=== PARSED COMPONENT BREAKDOWN ===");
    console.log(prices);
  });
});

req.on('error', (e) => {
  console.error(`problem with request: ${e.message}`);
});

req.write(postData);
req.end();
