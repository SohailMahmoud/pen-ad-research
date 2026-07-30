from bs4 import BeautifulSoup
import re

html_katalog = """
                    <div class="row" style="background: #efeeee91;">
                        <div class="col-lg-7 col-xs-7">
                            Kapak Kağıt Tutarı :
                        </div>
                        <div class="col-lg-5 col-sm-5 col-xs-5">
                        <div style="text-align: right;" >231,00 <i class="fa fa-try" aria-hidden="true"></i></div>
                        </div>
                    </div>
                    <div class="row" style="background: #efeeee91;">
                        <div class="col-lg-7 col-xs-7">
                            Kapak Baskı Tutarı :
                        </div>
                        <div class="col-lg-5 col-sm-5 col-xs-5">
                        <div style="text-align: right;" >2.369,00 <i class="fa fa-try" aria-hidden="true"></i></div>
                        </div>
                    </div>
            <div class="row" style="background: #efeeee91;">
            <div class="col-lg-7 col-xs-7">
                Kapak İç Baskı Tutarı :
            </div>
            <div class="col-lg-5 col-sm-5 col-xs-5">
                <div style="text-align: right;" ><span id="kapakbaskitutari">2.369,00 <i class="fa fa-try" aria-hidden="true"></i></span></div>
            </div>
        </div>
                <div class="row" id="kapakbesincirenkhidden" style="background: #efeeee91; " >
                    <div class="col-lg-7 col-xs-7">
                        Kapak 5. Renk Tutarı :
                    </div>
                    <div class="col-lg-5 col-sm-5 col-xs-5">
                        <div style="text-align: right;" >258,75 <i class="fa fa-try" aria-hidden="true"></i></div>
                    </div>
                </div>
                        <div class="row" id="kapakselefonhidden" style="background: #efeeee91;" >
                            <div class="col-lg-7 col-xs-7">
                                Kapak Laminasyon Tutarı :
                            </div>
                            <div class="col-lg-5 col-sm-5 col-xs-5">
                        <div style="text-align: right;" >419,75 <i class="fa fa-try" aria-hidden="true"></i></div>
                            </div>
                        </div>
                        <div class="row" id="kapaklakhidden" style="background: #efeeee91;" >
                            <div class="col-lg-7 col-xs-7">
                                Kapak Lak Tutarı :
                            </div>
                            <div class="col-lg-5 col-sm-5 col-xs-5">
                        <div style="text-align: right;" >2.530,00 <i class="fa fa-try" aria-hidden="true"></i></div>
                            </div>
                        </div>
                                            <div class="row iplikdikishidden" >
                            <div class="col-lg-7 col-xs-7">
                                İplik Dikiş Tutarı  :
                            </div>
                            <div class="col-lg-5 col-sm-5 col-xs-5">
                                <div style="text-align: right;" >143,75 <i class="fa fa-try" aria-hidden="true"></i></div>
                            </div>
                        </div>
                <div class="row">
                    <div class="col-lg-7 col-xs-7">
                        Forma Kırım Tutarı :
                    </div>
                    <div class="col-lg-5 col-sm-5 col-xs-5">
                        <div style="text-align: right;" >51,75 <i class="fa fa-try" aria-hidden="true"></i></div>
                    </div>
                </div>
                <div class="row">
                    <div class="col-lg-7 col-xs-7">
                                                    Tel Dikiş Tutarı :
                                            </div>
                    <div class="col-lg-5 col-sm-5 col-xs-5">
                        <div style="text-align: right;" >862,50 <i class="fa fa-try" aria-hidden="true"></i></div>
                    </div>
                </div>
"""

def clean_label(text):
    text = text.replace(':', '').strip()
    # Normalize spaces
    text = re.sub(r'\s+', ' ', text)
    return text

def parse_html_bs4(html):
    soup = BeautifulSoup(html, 'html.parser')
    results = {}
    
    # Find all divs with class row
    for row in soup.find_all('div', class_='row'):
        cols = row.find_all('div', recursive=False)
        if len(cols) >= 2:
            label_col = cols[0]
            val_col = cols[1]
            
            label = clean_label(label_col.get_text())
            if not label:
                continue
                
            # Extract price from val_col
            val_text = val_col.get_text().strip()
            # Find numbers like 1.234,56 or 123,45
            match = re.search(r'([0-9.,]+)', val_text)
            if match:
                price_str = match.group(1).replace('.', '').replace(',', '.')
                try:
                    results[label] = float(price_str)
                except ValueError:
                    pass
    return results

print("Parsed BS4:")
for k, v in parse_html_bs4(html_katalog).items():
    print(f"  {k}: {v}")
