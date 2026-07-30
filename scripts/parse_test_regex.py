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

    <div class="row gri toplamtutar"  style="color: red;background: white;border: 1px solid #000;" >
        <div class="col-lg-6 col-xs-6">
            <div >Nakit Tutarı: </div>
        </div>
        <div class="col-lg-6 col-sm-6 col-xs-6 fiyatgizle">
            <div style=" text-align: right;"><span id="geneltutar">12.575,00 <i class="fa fa-try" aria-hidden="true"></i></span> <span id="fiyatkdv"  style="font-size: 11px;">+ %20 KDV </span></div>
        </div>
    </div>

    <div class="row gri toplamtutar" style="font-weight: bold ;
    border: 1px solid #000; border-top: none " >
        <div class="col-lg-6 col-xs-6">
            <div >K.Kartı  Tutarı <span style="font-size: 12px">%10 </span>  : </div>
        </div>
        <div class="col-lg-6 col-sm-6 col-xs-6 fiyatgizle">
            <div   style="text-align: right;" >13.832,50 <i class="fa fa-try" aria-hidden="true"></i>  <span id="fiyatkdv" style="font-size: 11px;">+ %20 KDV </span></div>
        </div>
    </div>
"""

def clean_html(text):
    text = re.sub(r'<[^>]*>', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def parse_price_response_regex(html: str):
    prices = {}
    parts = re.split(r'<div\s+[^>]*class="row[^"]*"[^>]*>', html, flags=re.IGNORECASE)
    for i, part in enumerate(parts[1:], 1):
        print(f"\nPart {i}:")
        col1_match = re.search(r'<div\s+class="col-(?:lg|xs)-([67])\s+col-(?:lg|xs)-\1"[^>]*>(.*?)</div>', part, re.DOTALL | re.IGNORECASE)
        if col1_match:
            label = clean_html(col1_match.group(2)).replace(':', '').strip()
            label = re.sub(r'\s+', ' ', label)
            print(f"  Col 1 Label: {repr(label)}")
            
            # Start search for col2 after col1 ends
            col2_part = part[col1_match.end():]
            
            # Extract value from second column (which has class col-lg-5, col-lg-6, etc.)
            col2_match = re.search(r'<div\s+class="col-lg-([56])\s+col-(?:sm|xs)-\1\s*(?:col-xs-\1)?\s*(?:fiyatgizle)?"[^>]*>(.*?)</div>\s*</div>', col2_part, re.DOTALL | re.IGNORECASE)
            
            if col2_match:
                print(f"  Col 2 Matched specific col-lg-{col2_match.group(1)}")
                val_text = clean_html(col2_match.group(2))
            else:
                col2_fallback = re.search(r'<div\s+class="col-[^"]*"\s*>(.*?)</div>\s*</div>', col2_part, re.DOTALL | re.IGNORECASE)
                if col2_fallback:
                    print("  Col 2 Matched fallback generic col-...")
                    val_text = clean_html(col2_fallback.group(1))
                else:
                    print("  Col 2 No match at all")
                    val_text = ""
                    
            print(f"  Col 2 Cleaned Val: {repr(val_text)}")
            match = re.search(r'([0-9.,]+)', val_text)
            if match:
                price_str = match.group(1).replace('.', '').replace(',', '.')
                try:
                    prices[label] = float(price_str)
                    print(f"  Result -> {label}: {prices[label]}")
                except ValueError:
                    pass
        else:
            print("  Col 1 No match")
    return prices

parse_price_response_regex(html_katalog)
