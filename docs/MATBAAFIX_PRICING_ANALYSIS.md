# Matbaafix Pricing System Analysis

## Overview

This document analyzes the pricing calculation system for Matbaafix.com, a Turkish printing company with 16 different products. The system uses server-side calculation via AJAX calls to `/hesapla/hesap.php?hesap=X`.

## Product List (16 Products)

| # | Product (TR) | Product (EN) | URL Slug | Hesap ID |
|---|--------------|--------------|----------|----------|
| 1 | Katalog | Catalog | katalog-baski-fiyatlari | 1 |
| 2 | Insert | Insert | insert-baski-fiyatlari | 3 |
| 3 | Afiş | Poster | afis-baski-fiyatlari | 4 |
| 4 | Broşür | Brochure | brosur-baski-fiyatlari | 5 |
| 5 | Cepli Teklif Dosya | Pocket Proposal Folder | cepli-teklif-dosya-baski-fiyatlari | 8 |
| 6 | Bloknot | Notepad | bloknot-baski-fiyatlari | 9 |
| 7 | Kapaklı Bloknot | Covered Notepad | kapakli-bloknot-baski-fiyatlari | 10 |
| 8 | Kitap | Book | kitap-baski-fiyatlari | 14 |
| 9 | Etiket | Label/Sticker | etiket-baski-fiyatlari | 17 |
| 10 | Antetli | Letterhead | antetli-baski-fiyatlari | 19 |
| 11 | Karton Çanta | Paper Bag | karton-canta-baski-fiyatlari | 20 |
| 12 | Kapı Kolu Askısı | Door Hanger | kapi-kolu-askisi-baski-fiyatlari | 21 |
| 13 | Magnet | Magnet | magnet-baski-fiyatlari | 25 |
| 14 | Küp Bloknot | Cube Notepad | kup-bloknot-baski-fiyatlari | 26 |
| 15 | Spiralli Defter | Spiral Notebook | spiralli-defter-baski-fiyatlari | 27 |
| 16 | Masa Sümeni | Coaster | masa-sumeni-baski-fiyatlari | 29 |

## Common Form Fields Across Products

### Universal Fields
- **adet** - Quantity (500-100,000 units)
- **ebat** - Size (A5, A4, A3, custom sizes)
- **extratutari** - Extra Cost (%) 
- **extratutari2** - Extra Cost (Total, auto-calculated)
- **grafiktutari** - Graphic Design Cost (per unit/page)
- **grafiktutari2** - Graphic Design Cost (Total, auto-calculated)

### Common Product-Specific Fields
- **kagitcinsi** - Paper Type (Parlak Kuşe/Glossy, Mat Kuşe/Matte, 1.Hamur/Uncoated)
- **kagitgramaj** - Paper Grammage (70-300 gsm)
- **baskitipi** - Print Type
- **baskirengi** - Print Color Options
- **cilttipi** - Binding Type

## Insert Product - Detailed Analysis (Hesap ID: 3)

### Form Fields

| Field | Type | Options |
|-------|------|---------|
| **ebat** | select | 0:Select, 1:13.5x19.5cm, 2:15x21cm(A5), 3:17x24cm, 4:19.5x27cm, 5:21x29.7cm(A4), 7:21.5x31cm, 12:24x34cm, 11:30x42cm(A3) |
| **adet** | select | 500-100,000 (increments of 500) |
| **icsayfaadet** | select | 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48 pages |
| **icsayfacinsi** | select | 1:Parlak Kuşe (Glossy), 2:Mat Kuşe (Matte), 3:1.Hamur (Uncoated) |
| **icsayfagramaji** | select | 90, 115, 135, 150, 170, 200, 250 gr |
| **besrenk** | select | 0:Yok (None), 1:Var (Gold/Silver Foil) |
| **icsayfavernik** | select | 0:Yok (None), 1:Var (Varnish) |
| **katalogcilt** | select | 4:Tek Kırım (Single Fold), 5:Çift Kırım (Double Fold) |
| **grafiktutari** | text | Graphic cost per unit/page |
| **grafiktutari2** | text | Auto-calculated total graphic cost |
| **extratutari** | text | Extra cost percentage |
| **extratutari2** | text | Auto-calculated extra cost |

### Example Calculation (Based on user's data)

**Input Parameters:**
```
ebat=2 (A5: 15x21cm)
adet=500
icsayfaadet=4 (pages)
icsayfacinsi=1 (Parlak Kuşe/Glossy)
icsayfagramaji=90 (grammage)
besrenk=0 (No foil)
icsayfavernik=0 (No varnish)
katalogcilt=4 (Single Fold)
```

**Output Prices:**
```
İç Sayfa Kâğıt Tutarı:      186,00 TL  (Paper Cost)
İç Sayfa Baskı Tutarı:    2.369,00 TL  (Print Cost)
Kırım Tutarı:             1.150,00 TL  (Folding Cost)
────────────────────────────────────────
Nakit Tutarı (Cash):      3.705,00 TL  (+ %20 KDV)
K.Kartı Tutarı (CC):      4.075,50 TL  (+ 10% fee + %20 KDV)
```

## Price Component Structure

### Common Components
1. **Paper Cost (Kâğıt Tutarı)** - Based on paper type, grammage, quantity
2. **Print Cost (Baskı Tutarı)** - Based on print type, colors, quantity
3. **Binding/Folding Cost (Kırım/Cilt Tutarı)** - Based on binding type, quantity
4. **Optional Graphic Cost** - User-entered design fees
5. **Optional Extra Cost** - User-entered extras

### Final Pricing Formula
```
Base Price = Paper Cost + Print Cost + Binding Cost + Graphic Cost + Extra Cost
Cash Price (Nakit) = Base Price
Credit Card Price (K.Kartı) = Base Price × 1.10 (10% markup)
VAT (KDV) = 20% added to all prices
```

## Product Category Grouping

### Multi-page Products (Cover + Inner Pages)
- Katalog (Catalog)
- Kitap (Book)
- Insert

These have:
- Inner page fields (icsayfaadet, icsayfacinsi, icsayfagramaji, icsayfavernik)
- Cover fields (kapak*, kapakkagit*, kapak5renk, kapakicbaski)
- Binding fields (katalogcilt, iplikdikis)

### Single Sheet Products
- Afiş (Poster)
- Broşür (Brochure)
- Antetli (Letterhead)
- Kapı Kolu Askısı (Door Hanger)

These have:
- Basic paper/size fields
- No page count or binding options

### Notepad Products
- Bloknot (Notepad)
- Kapaklı Bloknot (Covered Notepad)
- Küp Bloknot (Cube Notepad)
- Spiralli Defter (Spiral Notebook)
- Masa Sümeni (Coaster)

These have:
- Page/leaf count (yapraksayisi)
- Cover options for covered versions
- Binding options (cilttipi, spiralrenk)

### Specialty Products
- Etiket (Label) - Has cutting options (kesim, yarimkesim)
- Karton Çanta (Paper Bag) - Has dual print colors (baskirengi, baskirengi2)
- Magnet (Magnet) - Has coating option (sivama)
- Cepli Teklif Dosya (Pocket Folder) - Has pocket options (cepcesidi, gofre, varakyaldiz)

## API Endpoint

**URL:** `https://www.matbafix.com/hesapla/hesap.php?hesap={ID}`

**Method:** POST

**Authentication:** Requires user session (returns "uyeerror" if not logged in)

**Response:** HTML snippet with price breakdown components

## Field Dependencies

### Observed Relationships:
1. **Cover fields** appear only for products with covers (Katalog, Kitap, Kapaklı products)
2. **Inner page fields** appear only for multi-page products
3. **Binding type** options may change based on page count
4. **Varnish** option depends on paper type compatibility
5. **Special finishes** (foil, embossing) have specific product compatibility

### Auto-calculated Fields:
- `grafiktutari2` = `grafiktutari` × `adet` (or pages)
- `extratutari2` = Base Price × (`extratutari` / 100)

## Implementation Recommendations

To build a similar system:

1. **Database Structure:**
   - Products table with pricing rules
   - Paper types with cost multipliers
   - Grammage pricing tiers
   - Size pricing matrices
   - Binding option costs
   - Quantity discount tiers

2. **Calculation Logic:**
   ```
   For each component:
     Base Cost = Quantity × Unit Price
     Apply paper type multiplier
     Apply grammage multiplier
     Apply size multiplier
   
   Sum all components
   Add graphic/extra costs
   Apply payment method markup
   Add VAT
   ```

3. **Frontend:**
   - Dynamic form generation based on product rules
   - Real-time price updates (if no auth required)
   - Field enable/disable logic based on dependencies

4. **Backend:**
   - Secure calculation endpoint
   - Session-based request limiting
   - Cached pricing matrices for performance

## Notes

- The site requires user authentication for price calculations
- Currency exchange rates (Euro, USD to TL) are displayed but not used in calculations
- Prices exclude 20% VAT (shown separately)
- Credit card payments include 10% markup
- Minimum quantities may apply per product type
- Some fields enable others conditionally (e.g., cover options only show for covered products)
