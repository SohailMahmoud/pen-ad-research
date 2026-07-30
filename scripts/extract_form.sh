#!/bin/bash

echo "=== FORM STRUCTURE FOR INSERT BASKI FIYATLARI ==="
echo ""
echo "FORM ID: hesaplama"
echo "METHOD: POST"
echo "ACTION: (none - uses AJAX)"
echo ""
echo "=== CALCULATION ENDPOINT ==="
echo "URL: https://www.matbafix.com/hesapla/hesap.php?hesap=3"
echo ""
echo "=== ORDER ENDPOINT ==="
echo "URL: https://www.matbafix.com/hesapla/hesap.php?hesap=3&siparis=1"
echo ""
echo "=== FIELD DEPENDENCIES ==="
echo "1. Initially disabled fields (class='hesapinput'):"
echo "   - hesaplamaadet (adet)"
echo "   - hesaplamaicsayfaadet (icsayfaadet)"
echo "   - icsayfacinsi (icsayfacinsi)"
echo "   - icsayfagramaji (icsayfagramaji)"
echo "   - 5renk (besrenk)"
echo "   - icsayfavernik (icsayfavernik)"
echo "   - katalogcilt (katalogcilt)"
echo "   - grafiktutari"
echo "   - grafiktutari2"
echo "   - extratutari"
echo "   - extratutari2"
echo ""
echo "2. Enable logic:"
echo "   Event: change on #hesaplamaebat"
echo "   Action: \$(\".hesapinput\").removeAttr('disabled');"
echo ""

# Extract form fields
echo "=== ALL FORM FIELDS ==="
echo ""

grep -A 200 '<form id="hesaplama"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep -E '<select|<input|<textarea|<button' | head -30

echo ""
echo "=== SELECT FIELD DETAILS ==="
echo ""

# Ebat field
echo "FIELD: ebat (id=hesaplamaebat)"
echo "Label: Ebat"
echo "Type: select"
echo "Options:"
grep -A 10 'id="hesaplamaebat"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep '<option' | sed 's/^[[:space:]]*/  /'
echo ""

# Adet field
echo "FIELD: adet (id=hesaplamaadet)"
echo "Label: Adet"
echo "Type: select"
echo "Options (first 10):"
grep -A 200 'id="hesaplamaadet"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep '<option' | head -10 | sed 's/^[[:space:]]*/  /'
echo "... (continues up to 100.000 Adet)"
echo ""

# Ic sayfa adet
echo "FIELD: icsayfaadet (class=hesaplamaicsayfaadet)"
echo "Label: İç Sayfa Sayısı"
echo "Type: select"
echo "Options:"
grep -A 15 'name="icsayfaadet"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep '<option' | sed 's/^[[:space:]]*/  /'
echo ""

# Ic sayfa cinsi
echo "FIELD: icsayfacinsi (id=icsayfacinsi)"
echo "Label: İç Kağıt Cinsi"
echo "Type: select"
echo "Options:"
grep -A 6 'name="icsayfacinsi"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep '<option' | sed 's/^[[:space:]]*/  /'
echo ""

# Ic sayfa gramaji
echo "FIELD: icsayfagramaji (class=icsayfagramaji)"
echo "Label: İç Kağıt Gramajı"
echo "Type: select"
echo "Options:"
grep -A 10 'name="icsayfagramaji"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep '<option' | sed 's/^[[:space:]]*/  /'
echo ""

# 5 Renk
echo "FIELD: besrenk (id=5renk)"
echo "Label: 5. Renk (Altın ve Gümüş Yaldız)"
echo "Type: select"
echo "Options:"
grep -A 4 'name="besrenk"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep '<option' | sed 's/^[[:space:]]*/  /'
echo ""

# Ic sayfa vernik
echo "FIELD: icsayfavernik (id=icsayfavernik)"
echo "Label: İç Sayfa Vernik"
echo "Type: select"
echo "Options:"
grep -A 4 'name="icsayfavernik"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep '<option' | sed 's/^[[:space:]]*/  /'
echo ""

# Katalog cilt
echo "FIELD: katalogcilt (id=katalogcilt)"
echo "Label: Cilt Tipi"
echo "Type: select"
echo "Options:"
grep -A 4 'name="katalogcilt"' /Users/sohail/Downloads/matbaafix-scrabing/insert_page.html | grep '<option' | sed 's/^[[:space:]]*/  /'
echo ""

# Input fields
echo "=== INPUT TEXT FIELDS ==="
echo ""
echo "FIELD: grafiktutari"
echo "Label: Sayfa Grafik Ücreti"
echo "Placeholder: Sayfa ₺"
echo "Description: Her sayfa başı grafik bedeli"
echo ""
echo "FIELD: grafiktutari2"
echo "Label: Toplam Grafik Ücreti"
echo "Placeholder: Toplam ₺"
echo "Description: Toplam grafik bedeli"
echo ""
echo "FIELD: extratutari"
echo "Label: Toplam Kar Ücreti"
echo "Placeholder: % ₺"
echo "Description: İşten yapacağınız toplam kar"
echo ""
echo "FIELD: extratutari2"
echo "Label: Yüzde Kar Ücreti"
echo "Placeholder: Toplam ₺"
echo "Description: İşin kar yüzdesi"
echo ""

# Submit buttons
echo "=== SUBMIT BUTTONS ==="
echo ""
echo "BUTTON: hesapla-btn (class=hesapla-btn)"
echo "Text: HESAPLA"
echo "Action: AJAX POST to hesap.php?hesap=3"
echo ""
echo "BUTTON: siparisverbtn (class=siparisverbtn)"
echo "Text: (shown after calculation)"
echo "Action: AJAX POST to hesap.php?hesap=3&siparis=1"

