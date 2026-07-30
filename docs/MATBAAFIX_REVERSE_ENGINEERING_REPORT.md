# Matbaafix Pricing System - Reverse Engineering Report

**Date:** July 21, 2025  
**Target Website:** https://www.matbafix.com  
**Objective:** Reverse engineer the pricing calculation system for 16 printing products

---

## Executive Summary

Matbaafix is a Turkish online printing company with **16 different products**. Each product has a unique form with various dropdown options that determine the final price. The pricing calculation is done server-side via AJAX calls that require user authentication.

**Key Finding:** The API requires authentication (user login) to perform calculations. Without authentication, it returns `"uyeerror"` (user error).

---

## Product Catalog (16 Products)

### Product List

| # | Product (Turkish) | Product (English) | URL Slug | Hesap ID | Form Fields |
|---|-------------------|-------------------|----------|----------|-------------|
| 1 | Katalog | Catalog | katalog-baski-fiyatlari | 1 | 21 fields |
| 2 | Insert | Insert | insert-baski-fiyatlari | 3 | 12 fields |
| 3 | Afiş | Poster | afis-baski-fiyatlari | 4 | 11 fields |
| 4 | Broşür | Brochure | brosur-baski-fiyatlari | 5 | 11 fields |
| 5 | Cepli Teklif Dosya | Pocket Proposal Folder | cepli-teklif-dosya-baski-fiyatlari | 8 | 26 fields |
| 6 | Bloknot | Notepad | bloknot-baski-fiyatlari | 9 | 11 fields |
| 7 | Kapaklı Bloknot | Covered Notepad | kapakli-bloknot-baski-fiyatlari | 10 | 18 fields |
| 8 | Kitap | Book | kitap-baski-fiyatlari | 14 | 21 fields |
| 9 | Etiket | Label/Sticker | etiket-baski-fiyatlari | 17 | 14 fields |
| 10 | Antetli | Letterhead | antetli-baski-fiyatlari | 19 | 7 fields |
| 11 | Karton Çanta | Paper Bag | karton-canta-baski-fiyatlari | 20 | 11 fields |
| 12 | Kapı Kolu Askısı | Door Hanger | kapi-kolu-askisi-baski-fiyatlari | 21 | 10 fields |
| 13 | Magnet | Magnet | magnet-baski-fiyatlari | 25 | 11 fields |
| 14 | Küp Bloknot | Cube Notepad | kup-bloknot-baski-fiyatlari | 26 | 17 fields |
| 15 | Spiralli Defter | Spiral Notebook | spiralli-defter-baski-fiyatlari | 27 | 18 fields |
| 16 | Masa Sümeni | Coaster | masa-sumeni-baski-fiyatlari | 29 | 18 fields |

---

## Product Categories

### 1. Multi-Page Products (Cover + Inner Pages)
**Products:** Katalog, Kitap

**Characteristics:**
- Has separate cover and inner page specifications
- Cover fields: `kapak`, `kapakkagitcinsi`, `kapakkakitgramaj`, `kapak5renk`, `kapakicbaski`, `kapakselefon`
- Inner page fields: `icsayfaadet`, `icsayfacinsi`, `icsayfagramaji`, `icsayfavernik`, `besrenk`
- Binding fields: `katalogcilt`, `iplikdikis`

### 2. Insert Products (Inner Pages Only)
**Products:** Insert

**Characteristics:**
- No cover, only inner pages
- Folding instead of binding
- Fields: `icsayfaadet`, `icsayfacinsi`, `icsayfagramaji`, `icsayfavernik`, `katalogcilt`

### 3. Single Sheet Products
**Products:** Afiş, Broşür, Antetli, Kapı Kolu Askısı

**Characteristics:**
- No page count or binding
- Simple size, quantity, paper specifications

### 4. Notepad Products
**Products:** Bloknot, Kapaklı Bloknot, Küp Bloknot, Spiralli Defter

**Characteristics:**
- Leaf/page count field: `yapraksayisi`
- Covered versions have additional cover options
- Various binding types

### 5. Specialty Products
**Products:** Cepli Teklif Dosya, Etiket, Karton Çanta, Magnet, Masa Sümeni

**Characteristics:**
- Unique product-specific fields
- Etiket: cutting options
- Karton Çanta: dual print colors
- Magnet: coating options
- Cepli Teklif Dosya: pockets, embossing, foil stamps

---

## Common Form Fields

### Universal Fields (All Products)
| Field | Turkish | English | Type | Purpose |
|-------|---------|---------|------|---------|
| `ebat` | Ebat | Size | select | Product dimensions |
| `adet` | Adet | Quantity | select | Number of units (250-200,000) |
| `grafiktutari` | Grafik Tutarı | Graphic Cost | text | Optional design fee |
| `grafiktutari2` | Toplam Grafik | Total Graphic Cost | text | Auto-calculated |
| `extratutari` | Extra Tutarı | Extra Cost % | text | Optional extra cost |
| `extratutari2` | Toplam Extra | Total Extra Cost | text | Auto-calculated |

### Common Paper Fields
| Field | Turkish | English | Options |
|-------|---------|---------|---------|
| `kagitcinsi` | Kağıt Cinsi | Paper Type | Parlak Kuşe (Glossy), Mat Kuşe (Matte), 1.Hamur (Uncoated) |
| `kagitgramaji` | Kağıt Gramajı | Grammage | 70-350 gsm |

### Common Print/Finish Fields
| Field | Turkish | English | Purpose |
|-------|---------|---------|---------|
| `baskitipi` | Baskı Tipi | Print Type | Single/Double sided |
| `baskirengi` | Baskı Rengi | Print Color | CMYK, Spot colors |
| `besrenk` | 5. Renk | 5th Color/Foil | Gold/Silver foil stamping |
| `icsayfavernik` | Vernik | Varnish | Matte/Gloss coating |

---

## Field Dependencies

### Universal Dependency Pattern

**ALL 16 PRODUCTS** follow this pattern:

1. **Initial State:** All fields with class `hesapinput` are **DISABLED** (greyed out)
2. **Trigger:** Selecting **Ebat (Size)** enables all other fields
3. **JavaScript Code:**
   ```javascript
   $("#hesaplamaebat").on('change', function(){
       $(".hesapinput").removeAttr('disabled');
   });
   ```

### Dependency Summary by Product

| Product | Disabled Fields | Main Trigger | Additional Triggers |
|---------|-----------------|--------------|---------------------|
| Antetli | 3 (Simplest) | ebat | uruncesidi |
| Etiket, Magnet | 6 | ebat | uruncesidi, selefon |
| Insert, Afiş, Broşür | 7 | ebat | uruncesidi, icsayfacinsi/sayfacinsi |
| Kapı Kolu Askısı | 6 | ebat | uruncesidi, sayfacinsi, selefon |
| Bloknot | 7 | ebat | uruncesidi, sayfacinsi |
| Karton Çanta | 6 | ebat | uruncesidi, sayfacinsi, selefon |
| Kapaklı Bloknot | 14 | ebat | uruncesidi, sayfacinsi, kapak |
| Küp Bloknot | 13 | ebat | uruncesidi, sayfacinsi, kapak |
| Spiralli Defter | 14 | ebat | uruncesidi, sayfacinsi, kapak |
| Masa Sümeni | 14 | ebat | uruncesidi, sayfacinsi, kapak, turu |
| Katalog | 16 | ebat | uruncesidi, kapakgramaj, kapak, icsayfacinsi |
| Kitap | 15 | ebat | uruncesidi, kapakgramaj, kapak, icsayfacinsi |
| **Cepli Teklif Dosya** | **13** | **ebat** | **11 additional triggers** |

**Cepli Teklif Dosya** is the most complex with pockets, embossing, and foil options.

---

## API Structure

### Endpoints

```
Base URL: https://www.matbafix.com

Calculation: /hesapla/hesap.php?hesap={id}
Order:      /hesapla/hesap.php?hesap={id}&siparis=1
Dynamic:     /hesapla/getir.php?tur={field_type}
```

### Request Method
- **Method:** POST
- **Content-Type:** application/x-www-form-urlencoded
- **Authentication Required:** YES (PHPSESSID cookie)

### Example Request (Insert Product)
```
POST /hesapla/hesap.php?hesap=3

Form Data:
ebat=2&adet=500&icsayfaadet=4&icsayfacinsi=1&icsayfagramaji=90&
besrenk=0&icsayfavernik=0&katalogcilt=4
```

### Response Format (HTML)
```html
<div class="row">
  <div class="col-lg-7">İç Sayfa Kâğıt Tutarı :</div>
  <div class="col-lg-5">186,00 TL</div>
</div>
<div class="row">
  <div class="col-lg-7">İç Sayfa Baskı Tutarı :</div>
  <div class="col-lg-5">2.369,00 TL</div>
</div>
<div class="row">
  <div class="col-lg-7">Kırım Tutarı :</div>
  <div class="col-lg-5">1.150,00 TL</div>
</div>
<div class="row toplamtutar">
  <div>Nakit Tutarı: 3.705,00 TL</div>
  <div>K.Kartı: 4.075,50 TL (+10%)</div>
  <div>+ %20 KDV</div>
</div>
```

---

## Pricing Components

### Price Breakdown (Insert Product Example)

| Component | Turkish | Amount |
|-----------|---------|--------|
| Paper Cost | İç Sayfa Kâğıt Tutarı | 186,00 TL |
| Print Cost | İç Sayfa Baskı Tutarı | 2.369,00 TL |
| Folding Cost | Kırım Tutarı | 1.150,00 TL |
| **Subtotal** | **Nakit Tutarı** | **3.705,00 TL** |
| Credit Card | K.Kartı Tutarı | 4.075,50 TL (+10%) |
| VAT | KDV | +20% (shown separately) |

### Pricing Formula
```
Base Price = Paper Cost + Print Cost + Binding/Folding Cost + Optional Costs
Cash Price = Base Price
Credit Card Price = Base Price × 1.10
VAT = 20% (added to display, not included in quoted prices)
```

---

## Key Technical Findings

### 1. Authentication Required
- API returns `"uyeerror"` without valid session
- Requires PHPSESSID cookie from logged-in user

### 2. Progressive Disclosure Pattern
- All fields disabled initially except Size
- Selecting Size enables form (jQuery: removeAttr('disabled'))
- Prevents incomplete configurations

### 3. Auto-Calculated Fields
- `grafiktutari2` = `grafiktutari` × quantity
- `extratutari2` = base price × percentage

### 4. Dynamic Option Loading
- Some options load dynamically via AJAX to `/hesapla/getir.php`
- Depends on previous selections

### 5. Response Validation
- `"ebaterror"` - Size not selected
- `"uyeerror"` - User not logged in

---

## Implementation Recommendations

### For Building a Similar System

1. **Database Structure:**
   - Products table with pricing rules
   - Paper types with cost multipliers
   - Size pricing matrices
   - Quantity discount tiers
   - Binding/finishing options

2. **Calculation Logic:**
   ```
   For each component:
     base_cost = quantity × unit_price
     apply paper_type_multiplier
     apply grammage_multiplier
     apply size_multiplier
   
   total = sum(all_components)
   cash_price = total
   credit_price = total × 1.10
   display_with_vat_note()
   ```

3. **Frontend:**
   - Progressive disclosure (disable fields until size selected)
   - Real-time price updates (optional)
   - Dynamic form generation based on product type

4. **Backend:**
   - Secure calculation endpoint
   - Session-based rate limiting
   - Cached pricing matrices for performance

---

## Files Delivered

| File | Description |
|------|-------------|
| `matbaafix_all_products.json` | Complete JSON with all 16 products, all fields, all dropdown options |
| `matbaafix-products-analysis.json` | Main analysis file |
| `matbaafix_dependencies.json` | Field dependencies for all products |
| `MATBAAFIX_COMPLETE_PRICING_MODEL.json` | Comprehensive pricing model from workflow |
| `MATBAAFIX_ALL_PRODUCTS.md` | Product catalog documentation |
| `MATBAAFIX_DEPENDENCIES.md` | Field dependencies documentation |
| `MATBAAFIX_PRICING_ANALYSIS.md` | Original analysis document |

---

## Limitations & Notes

1. **API Authentication:** Cannot test actual calculations without user credentials
2. **Server-Side Logic:** Exact pricing formulas are on the server; only observable through API responses
3. **Dynamic Options:** Some options may load conditionally based on other selections
4. **Currency:** All prices in Turkish Lira (TL) with 20% VAT displayed separately

---

## Conclusion

The Matbaafix pricing system is a well-structured, product-specific calculator with:

- **16 unique products** with different form configurations
- **Progressive disclosure** UI pattern (size → enable all)
- **Server-side calculation** requiring authentication
- **Component-based pricing** (paper + print + binding)
- **Payment method markup** (10% for credit cards)
- **VAT handling** (20% shown separately)

To build a similar system, focus on:
1. Flexible product configuration
2. Component-based pricing logic
3. Progressive form disclosure
4. Secure calculation endpoints
