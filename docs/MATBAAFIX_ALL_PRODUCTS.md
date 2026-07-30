# Matbaafix Products - Complete Form Fields Reference

Generated: 2025-07-21
Session: PHPSESSID=7glakgm3d9hkr0g5betenotk83

---

## Quick Reference

| # | Product | Hesap ID | Form Fields | Key Features |
|---|---------|----------|-------------|--------------|
| 1 | Katalog | 1 | 21 fields | Multi-page, Cover, Binding |
| 2 | Insert | 3 | 12 fields | Inner pages, Folding |
| 3 | Afiş | 4 | 11 fields | Single sheet, Print type |
| 4 | Broşür | 5 | 11 fields | Folded, Print type |
| 5 | Cepli Teklif Dosya | 8 | 26 fields | Pockets, Embossing, Foil |
| 6 | Bloknot | 9 | 11 fields | Notepad, Leaf count |
| 7 | Kapaklı Bloknot | 10 | 18 fields | Notepad with Cover |
| 8 | Kitap | 14 | 21 fields | Book, Cover, Binding |
| 9 | Etiket | 17 | 14 fields | Stickers, Cutting |
| 10 | Antetli | 19 | 7 fields | Letterhead |
| 11 | Karton Çanta | 20 | 11 fields | Paper bags, Dual print |
| 12 | Kapı Kolu Askısı | 21 | 10 fields | Door hangers |
| 13 | Magnet | 25 | 11 fields | Magnets, Coating |
| 14 | Küp Bloknot | 26 | 17 fields | Cube notepad |
| 15 | Spiralli Defter | 27 | 18 fields | Spiral notebook |
| 16 | Masa Sümeni | 29 | 18 fields | Coasters |

---

## Common Fields Across Products

### Universal Fields (All Products)
- **ebat** - Size (select, product-specific options)
- **adet** - Quantity (select, 250-200,000 units depending on product)
- **grafiktutari** - Graphic cost per unit (text input)
- **grafiktutari2** - Total graphic cost (text, auto-calculated)
- **extratutari** - Extra cost percentage (text input)
- **extratutari2** - Total extra cost (text, auto-calculated)

### Common Paper Fields
- **kagitcinsi** - Paper Type (Parlak Kuşe/Glossy, Mat Kuşe/Matte, 1.Hamur/Uncoated, etc.)
- **kagitgramaj** - Grammage (70-350 gsm depending on product)

### Common Print/Finish Fields
- **baskitipi** - Print Type (Tek Yüz/Single, Çift Yüz/Double)
- **baskirengi** - Print Color (4 Renk/CMYK, etc.)
- **besrenk** - 5th Color/Foil (Altın/Gold, Gümüş/Silver)

---

## Product Categories

### 1. Multi-Page Products (Cover + Inner Pages)
**Products:** Katalog (1), Kitap (14)

**Fields:**
- Cover: `kapak`, `kapakkagitcinsi`, `kapakkagitgramaj`, `kapak5renk`, `kapakicbaski`, `kapaklak`, `kapakselefon`
- Inner: `icsayfaadet`, `icsayfacinsi`, `icsayfagramaji`, `icsayfaselefon`, `icsayfavernik`, `besrenk`
- Binding: `katalogcilt`, `iplikdikis`, `katalogciltsaglamlik`

### 2. Insert Products (No Cover, Inner Pages + Folding)
**Products:** Insert (3)

**Fields:**
- `icsayfaadet`, `icsayfacinsi`, `icsayfagramaji`, `icsayfavernik`, `besrenk`
- `katalogcilt` (Tek Kırım/Çift Kırım)

### 3. Single Sheet Products
**Products:** Afiş (4), Broşür (5), Antetli (19), Kapı Kolu Askısı (21)

**Fields:**
- `ebat`, `adet`, `kagitcinsi`, `kagitgramaj`
- `baskitipi` (where applicable)

### 4. Notepad Products
**Products:** Bloknot (9), Kapaklı Bloknot (10), Küp Bloknot (26), Spiralli Defter (27)

**Fields:**
- Page count: `yapraksayisi`
- Cover options (for covered versions): `kapak`, `kapakkagit*`, `kapak5renk`, `kapakselefon`
- Binding: `cilttipi`, `spiralrenk`

### 5. Specialty Products
**Products:** Cepli Teklif Dosya (8), Etiket (17), Karton Çanta (20), Magnet (25), Masa Sümeni (29)

**Unique Fields:**
- **Cepli Teklif Dosya:** `telcesidi`, `cepcesidi`, `gofre`, `varakyaldiz`, `ozelkesim`
- **Etiket:** `turu`, `abaten`, `ebatboy`, `kesim`, `yarimkesim`
- **Karton Çanta:** `baskirengi`, `baskirengi2` (dual print colors)
- **Magnet:** `sivama` (coating)
- **Masa Sümeni:** `turu` (dated/blank), `kapakalt`

---

## Field Relationships & Dependencies

### Size Selection Triggers
- **All products:** Selecting `ebat` enables other fields (JavaScript: `$('.hesapinput').removeAttr('disabled')`)

### Conditional Fields
- **Cover fields** only show for products with covers (Katalog, Kitap, Kapaklı products)
- **Inner page fields** only show for multi-page products
- **Varnish** options depend on paper type compatibility
- **Binding type** options may change based on page count

### Auto-Calculated Fields
```
grafiktutari2 = grafiktutari × adet (or icsayfaadet for multi-page)
extratutari2 = base_price × (extratutari / 100)
```

---

## API Endpoints

```
Base URL: https://www.matbafix.com/hesapla/hesap.php

Calculation: /hesapla/hesap.php?hesap={id}
Order:      /hesapla/hesap.php?hesap={id}&siparis=1

Dynamic Options: /hesapla/getir.php?tur={field_type}
```

---

## Pricing Components (Common to All)

1. **Kâğıt Tutarı** - Paper Cost
2. **Baskı Tutarı** - Print Cost
3. **Kırım/Cilt Tutarı** - Binding/Folding Cost
4. **Grafik Tutarı** - Optional Graphic Design Cost
5. **Extra Tutarı** - Optional Extra Cost

### Final Pricing
```
Nakit Tutarı (Cash) = Sum of components
K.Kartı Tutarı (Credit Card) = Cash Price × 1.10
VAT (KDV) = +20% (displayed separately)
```

---

## Files Generated

1. **matbaafix_all_products.json** - Complete JSON with all fields and options
2. **matbaafix-products-analysis.json** - Same data, main reference file
3. **MATBAAFIX_ALL_PRODUCTS.md** - This documentation
