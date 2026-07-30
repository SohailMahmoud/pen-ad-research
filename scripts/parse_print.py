import re

part = """
                    <div class="row" style="background: #efeeee91;">
                        <div class="col-lg-7 col-xs-7">
                            Kapak Kağıt Tutarı :
                        </div>
                        <div class="col-lg-5 col-sm-5 col-xs-5">
                        <div style="text-align: right;" >231,00 <i class="fa fa-try" aria-hidden="true"></i></div>
                        </div>
                    </div>
"""

def clean_html(text):
    text = re.sub(r'<[^>]*>', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

col2_match = re.search(r'<div\s+class="col-lg-([56])\s+col-(?:sm|xs)-\1\s*(?:col-xs-\1)?\s*(?:fiyatgizle)?"[^>]*>(.*?)</div>\s*</div>', part, re.DOTALL | re.IGNORECASE)
if col2_match:
    print("Matched:")
    print("  Group 1 (size indicator):", repr(col2_match.group(1)))
    print("  Group 2 (content):", repr(col2_match.group(2)))
    val_text = clean_html(col2_match.group(2))
    print("  Cleaned:", repr(val_text))
    match = re.search(r'([0-9.,]+)', val_text)
    if match:
        print("  Price string:", repr(match.group(1)))
else:
    print("No match")
