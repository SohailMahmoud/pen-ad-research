#!/bin/bash

COOKIE="PHPSESSID=7glakgm3d9hkr0g5betenotk83; modal_shown2=yes; user=14526"

# Product list: "url_slug:hesap_id:product_name"
declare -a PRODUCTS=(
    "katalog-baski-fiyatlari:1:Katalog"
    "insert-baski-fiyatlari:3:Insert"
    "afis-baski-fiyatlari:4:Afiş"
    "brosur-baski-fiyatlari:5:Broşür"
    "cepli-teklif-dosya-baski-fiyatlari:8:CepliTeklifDosya"
    "bloknot-baski-fiyatlari:9:Bloknot"
    "kapakli-bloknot-baski-fiyatlari:10:KapaklıBloknot"
    "kitap-baski-fiyatlari:14:Kitap"
    "etiket-baski-fiyatlari:17:Etiket"
    "antetli-baski-fiyatlari:19:Antetli"
    "karton-canta-baski-fiyatlari:20:KartonÇanta"
    "kapi-kolu-askisi-baski-fiyatlari:21:KapıKoluAskısı"
    "magnet-baski-fiyatlari:25:Magnet"
    "kup-bloknot-baski-fiyatlari:26:KüpBloknot"
    "spiralli-defter-baski-fiyatlari:27:SpiralliDefter"
    "masa-sumeni-baski-fiyatlari:29:MasaSümeni"
)

echo '{"products": [' > matbaafix_all_products.json

first=true
for product in "${PRODUCTS[@]}"; do
    IFS=':' read -r url hesap name <<< "$product"

    echo "Processing $name ($url)..." >&2

    if [ "$first" = true ]; then
        first=false
    else
        echo "," >> matbaafix_all_products.json
    fi

    # Fetch page and extract select options
    html=$(curl -s "https://www.matbafix.com/$url" \
        -H "Cookie: $COOKIE" \
        -H "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36")

    # Start product object
    echo '{"id":' >> matbaafix_all_products.json

    # Extract product number from position
    idx=0
    for p in "${PRODUCTS[@]}"; do
        if [ "$p" = "$product" ]; then
            echo $((idx + 1)) >> matbaafix_all_products.json
            break
        fi
        idx=$((idx + 1))
    done

    echo ',"hesap_param": "'$hesap'","name_tr": "'$name'","url": "'$url'","endpoint": "/hesapla/hesap.php?hesap='$hesap'","form_fields": {' >> matbaafix_all_products.json

    # Extract unique select field names
    fields=$(echo "$html" | grep -oE 'name="([a-z0-9_]+)"' | sed 's/name="//' | grep -vE '(adsoyad|email|ceptelefon|telefon|isim|soyisim|referans|meslek|faturaunvan|aktivekodu|btnaktive|btnhizlikayitkaydet|kvkk|sifre|sifretekrar|kayin|il|ilce|ulke|yabanciil|yabanciilce|search|rating|phone|abstract|host|url|google|copyright|description|generator|author|city|contact|country|language|reply|revisit|robots|subject|twitter|viewport|web_author|zipcode|Designer|Publisher|distribution)' | sort -u)

    field_first=true
    for field in $fields; do
        # Check if this field has a select element
        if echo "$html" | grep -q '<select[^>]*name="'"$field"'"'; then
            if [ "$field_first" = true ]; then
                field_first=false
            else
                echo "," >> matbaafix_all_products.json
            fi

            echo '"'$field'": {"type": "select", "options": [' >> matbaafix_all_products.json

            # Extract options for this select
            options=$(echo "$html" | grep -A 100 'name="'"$field"'"' | grep -oE '<option[^>]*>.*?</option>' | head -1)

            if [ -n "$options" ]; then
                # Parse options
                opt_first=true
                echo "$html" | grep -A 200 'name="'"$field"'"' | grep -oE '<option[^>]*>.*?</option>' | while read -r opt; do
                    if [ "$opt_first" = true ]; then
                        opt_first=false
                    else
                        echo "," >> matbaafix_all_products.json
                    fi

                    value=$(echo "$opt" | sed -n 's/.*value="\([^"]*\)".*/\1/p')
                    text=$(echo "$opt" | sed -n 's/.*>\([^<]*\)<.*/\1/p')

                    echo '{"value": "'$value'", "label": "'$text'"}' >> matbaafix_all_products.json
                done
            fi

            echo ']}' >> matbaafix_all_products.json
        fi
    done

    echo '}}' >> matbaafix_all_products.json
done

echo ']}' >> matbaafix_all_products.json

echo "✓ Extraction complete!" >&2
