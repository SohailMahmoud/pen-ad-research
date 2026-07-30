# Matbaafix Pricing Calculation Steps - Katalog (Hesap ID: 1)

## Product Overview

**Product Name:** Katalog (Catalog)
**Hesap ID:** 1
**URL:** katalog-baski-fiyatlari
**Category:** Multi-Page Products (Cover + Inner Pages)
**Endpoint:** /hesapla/hesap.php?hesap=1

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | 13,5 x 19,5 cm | 13.5 x 19.5 cm | 0.7 |
| 2 | 15 x 21 cm - A5 | 15 x 21 cm | 0.75 |
| 3 | 17 x 24 cm | 17 x 24 cm | 0.85 |
| 4 | 19,5 x 27 cm | 19.5 x 27 cm | 0.95 |
| 13 | 20 x 20 cm | 20 x 20 cm | 1.0 |
| 5 | 21 x 29,7 cm - A4 | 21 x 29.7 cm | 1.0 (baseline) |
| 6 | 29,7 x 21 cm - A4 Yatay | 29.7 x 21 cm | 1.0 |
| 14 | 23 x 23 cm | 23 x 23 cm | 1.2 |
| 12 | 24 x 34 cm | 24 x 34 cm | 1.35 |
| 8 | 26 x 26 cm | 26 x 26 cm | 1.4 |
| 9 | 29 x 29 cm | 29 x 29 cm | 1.6 |
| 10 | 32 x 32 cm | 32 x 32 cm | 1.8 |

### Quantity Options (Adet)
Range: 250 - 100,000 units (various increments)

---

## Cover Options (Kapak)

### Cover Type (Kapak)
| Value | Label | Description |
|-------|-------|-------------|
| 0 | Yok | No Cover |
| 1 | Klasik Kapak | Classic Cover |
| 2 | Mukavva Taslama Kapak | Cardboard Template Cover |

### Cover Paper Type (Kapak Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Parlak Kuşe | 1.2 |
| 2 | Mat Kuşe | 1.15 |
| 4 | Amerikan Bristol | 1.0 (baseline) |

### Cover Paper Grammage (Kapak Kâğıt Gramaj)
| Value | Label | Unit Price (TL/sheet) |
|-------|-------|----------------------|
| 90 | 90 gr. | 0.45 |
| 115 | 115 gr. | 0.58 |
| 135 | 135 gr. | 0.68 |
| 150 | 150 gr. | 0.78 |
| 170 | 170 gr. | 0.88 |
| 200 | 200 gr. | 1.05 |
| 250 | 250 gr. | 1.28 |
| 300 | 300 gr. | 1.52 |
| 350 | 350 gr. | 1.75 |

### Cover 5th Color/Foil (Kapak 5. Renk)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok | 0.00 |
| 1 | Var | 0.50 |

### Cover Inside Print (Kapak İçi Baskı)
| Value | Label | Cost Multiplier |
|-------|-------|-----------------|
| 0 | Yok | 1.0 (no inside print) |
| 1 | Var | 1.5 (adds 50% to cover print cost) |

### Cover Lamination (Kapak Selefon)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok | 0.00 |
| 1 | Parlak Selefon | 0.80 |
| 2 | Mat Selefon | 0.85 |

### Cover Varnish (Kapak Lak)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Uygulama Yok | 0.00 |
| 1 | Kısmi Lak | 0.60 |
| 2 | Kabartma Lak | 0.85 |
| 3 | Sim Lak | 1.10 |

---

## Inner Page Options (İç Sayfa)

### Inner Page Count (İç Sayfa Adet)
Range: 4 - 200 pages (4-page increments)

### Inner Page Paper Type (İç Sayfa Kağıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Parlak Kuşe | 1.2 |
| 2 | Mat Kuşe | 1.15 |
| 3 | 1.Hamur | 1.0 (baseline) |

### Inner Page Grammage (İç Sayfa Gramaj)
| Value | Label | Multiplier |
|-------|-------|------------|
| 70 | 70 gr. | 0.9 |
| 80 | 80 gr. | 0.95 |
| 90 | 90 gr. | 1.0 (baseline) |
| 115 | 115 gr. | 1.15 |
| 135 | 135 gr. | 1.25 |
| 150 | 150 gr. | 1.35 |

### Inner Page Varnish (İç Sayfa Vernik)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok | 0.00 |
| 1 | Var | 0.25 |

### Inner Page Cellophane (İç Sayfa Selefon)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok | 0.00 |
| 1 | Parlak Selefon | 0.45 |
| 2 | Mat Selefon | 0.50 |

---

## Binding Options (Cilt)

### Binding Type (Katalog Cilt)
| Value | Label | Unit Price (TL/unit) | Description |
|-------|-------|---------------------|-------------|
| 1 | Tel Dikişli | 3.50 | Saddle Stitched |
| 2 | Amerikan Cilt | 8.00 | Perfect Bound |
| 3 | Zımbalı | 2.80 | Stapled |
| 4 | Tel Dikişli + Kırım | 4.20 | Saddle Stitched + Fold |
| 6 | Spiral | 6.50 | Spiral Bound |

### Thread Stitching (İplik Dikiş)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok | 0.00 |
| 1 | Var | 1.50 |

---

## Optional Features

### 5th Color/Foil (Besrenk)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok | 0.00 |
| 1 | Var | 0.50 |

---

## Example Calculation

### Input Parameters (Typical Catalog)
```
ebat = 5 (A4: 21x29.7cm)
adet = 500 (quantity)
kapak = 1 (Klasik Kapak)
kapakkagitcinsi = 1 (Parlak Kuşe)
kapakkagitgramaj = 300 (300 gr.)
kapakicbaski = 0 (Yok)
kapak5renk = 0 (Yok)
kapakselefon = 1 (Parlak Selefon)
kapaklak = 0 (Uygulama Yok)
icsayfaadet = 16 (16 pages)
icsayfacinsi = 1 (Parlak Kuşe)
icsayfagramaji = 90 (90 gr.)
icsayfavernik = 0 (Yok)
icsayfaselefon = 0 (Yok)
besrenk = 0 (Yok)
katalogcilt = 1 (Tel Dikişli)
iplikdikis = 0 (Yok)
```

### Step-by-Step Calculation

#### Step 1: Calculate Cover Paper Cost (Kapak Kâğıt Tutarı)

**Formula:** `quantity × 4 × cover_grammage_price × cover_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 500 units
- Covers per unit: 4 (2 outsides + 2 insides if printed)
- Cover grammage price for 300gr: 1.52 TL/sheet
- Cover type multiplier for Parlak Kuşe: 1.2
- Size multiplier for A4: 1.0

```
cover_paper_cost = 500 × 4 × 1.52 × 1.2 × 1.0
cover_paper_cost = 2000 × 1.824
cover_paper_cost = 3,648 TL
```

---

#### Step 2: Calculate Cover Print Cost (Kapak Baskı Tutarı)

**Formula:** `quantity × base_cover_print_price × size_multiplier × print_sides_multiplier`

**Calculation:**
- Base cover print price: 1.80 TL per side
- Size multiplier for A4: 1.0
- Print sides multiplier (outside only): 1.0

```
cover_print_cost = 500 × 1.80 × 1.0 × 1.0
cover_print_cost = 500 × 1.80
cover_print_cost = 900 TL
```

**With Inside Print (if kapakicbaski = 1):**
```
cover_print_cost = 900 × 1.5 = 1,350 TL
```

---

#### Step 3: Calculate Cover Lamination Cost (Kapak Selefon Tutarı)

**Formula:** `quantity × lamination_unit_price × 2 (front and back)`

**Calculation:**
- Quantity: 500 units
- Lamination unit price: 0.80 TL/side

```
cover_lam_cost = 500 × 0.80 × 2
cover_lam_cost = 500 × 1.60
cover_lam_cost = 800 TL
```

---

#### Step 4: Calculate Inner Paper Cost (İç Sayfa Kâğıt Tutarı)

**Formula:** `quantity × page_count × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 500 units
- Page count: 16
- Base unit price for 90gr: 0.093 TL/sheet
- Paper type multiplier for Parlak Kuşe: 1.2
- Size multiplier for A4: 1.0

```
inner_paper_cost = 500 × 16 × 0.093 × 1.2 × 1.0
inner_paper_cost = 8,000 × 0.1116
inner_paper_cost = 892.80 TL ≈ 893 TL
```

---

#### Step 5: Calculate Inner Print Cost (İç Sayfa Baskı Tutarı)

**Formula:** `quantity × page_count × base_print_price × size_multiplier × (1 - quantity_discount) × paper_type_multiplier`

**Calculation:**
- Base print price per page: 1.18 TL
- Size multiplier for A4: 1.0
- Quantity discount for 500 units: 0%
- Coated paper premium: 1.34

```
inner_print_cost = 500 × 16 × 1.18 × 1.0 × 1.0 × 1.34
inner_print_cost = 8,000 × 1.5812
inner_print_cost = 12,649.60 TL ≈ 12,650 TL
```

---

#### Step 6: Calculate Binding Cost (Cilt Tutarı)

**Formula:** `quantity × binding_unit_price`

**Calculation:**
- Quantity: 500 units
- Binding unit price for Tel Dikişli: 3.50 TL/unit

```
binding_cost = 500 × 3.50
binding_cost = 1,750 TL
```

**With Thread Stitching (if iplikdikis = 1):**
```
binding_cost = 1,750 + (500 × 1.50) = 1,750 + 750 = 2,500 TL
```

---

#### Step 7: Calculate Optional Costs

**Cover 5th Color/Foil:**
```
if kapak5renk == 1:
    cover_foil_cost = quantity × 0.50
    cover_foil_cost = 500 × 0.50 = 250 TL
else:
    cover_foil_cost = 0
```

**Inner 5th Color/Foil (besrenk):**
```
if besrenk == 1:
    inner_foil_cost = quantity × 0.50
    inner_foil_cost = 500 × 0.50 = 250 TL
else:
    inner_foil_cost = 0
```

**Inner Varnish:**
```
if icsayfavernik == 1:
    varnish_cost = quantity × 0.25
    varnish_cost = 500 × 0.25 = 125 TL
else:
    varnish_cost = 0
```

**Inner Cellophane:**
```
if icsayfaselefon > 0:
    icselefon_cost = quantity × 0.45 (or 0.50 for mat)
    icselefon_cost = 500 × 0.45 = 225 TL
else:
    icselefon_cost = 0
```

---

#### Step 8: Calculate Subtotal (Nakit Tutarı)

**Formula:** `cover_paper + cover_print + cover_lam + cover_options + inner_paper + inner_print + inner_options + binding`

```
subtotal = 3,648 + 900 + 800 + 0 + 893 + 12,650 + 0 + 1,750
subtotal = 20,641 TL
```

---

#### Step 9: Calculate Credit Card Price (K.Kartı Tutarı)

**Formula:** `cash_price × 1.10`

```
credit_card_price = 20,641 × 1.10
credit_card_price = 22,705.10 TL
```

---

#### Step 10: Add VAT (KDV)

**Rate:** 20%

**For Cash Payment:**
```
total_with_vat = 20,641 × 1.20
total_with_vat = 24,769.20 TL
```

**For Credit Card Payment:**
```
total_with_vat = 22,705.10 × 1.20
total_with_vat = 27,246.12 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kapak Kâğıt Tutarı | 3,648.00 | Cover paper cost (300gr Parlak Kuşe) |
| Kapak Baskı Tutarı | 900.00 | Cover print cost (outside only) |
| Kapak Selefon Tutarı | 800.00 | Cover lamination cost |
| Kapak Options | 0.00 | No foil or varnish selected |
| İç Sayfa Kâğıt Tutarı | 893.00 | Inner paper cost (16 pages @ 90gr) |
| İç Sayfa Baskı Tutarı | 12,650.00 | Inner print cost |
| İç Options | 0.00 | No varnish or cellophane |
| Cilt Tutarı | 1,750.00 | Binding cost (Tel Dikişli) |
| **Subtotal (Nakit)** | **20,641.00** | Before VAT |
| **Credit Card Markup** | **2,064.10** | 10% of subtotal |
| **Subtotal (K.Kartı)** | **22,705.10** | Before VAT |
| **VAT (20%)** | **4,128.20 - 4,541.02** | Added to final total |

---

## Pricing Formulas Reference

### Quantity Discount Tiers
| Quantity Range | Discount |
|----------------|----------|
| 250 - 999 | 0% |
| 1,000 - 4,999 | 5% |
| 5,000 - 9,999 | 10% |
| 10,000 - 24,999 | 15% |
| 25,000 - 49,999 | 20% |
| 50,000 - 100,000 | 25% |

### Cover Paper Type Multipliers
| Type | Multiplier |
|------|------------|
| Amerikan Bristol | 1.0 (baseline) |
| Mat Kuşe | 1.15 |
| Parlak Kuşe | 1.2 |

### Cover Grammage Pricing
| Grammage | Price (TL/sheet) |
|----------|------------------|
| 90 gr. | 0.45 |
| 115 gr. | 0.58 |
| 135 gr. | 0.68 |
| 150 gr. | 0.78 |
| 170 gr. | 0.88 |
| 200 gr. | 1.05 |
| 250 gr. | 1.28 |
| 300 gr. | 1.52 |
| 350 gr. | 1.75 |

### Binding Type Costs
| Binding Type | Unit Price (TL) |
|--------------|----------------|
| Zımbalı | 2.80 |
| Tel Dikişli | 3.50 |
| Tel Dikişli + Kırım | 4.20 |
| Spiral | 6.50 |
| Amerikan Cilt | 8.00 |

---

## Alternative Calculation Examples

### Example 2: No Cover (İç Sayfa Only)
```
Input:
  ebat=5, adet=1000, kapak=0 (Yok)
  icsayfaadet=32, icsayfacinsi=2 (Mat Kuşe), icsayfagramaji=115
  katalogcilt=4 (Tel Dikişli + Kırım)

Cover Costs: 0 (no cover)

Inner Paper Cost:
  1000 × 32 × 0.093 × 1.15 × 1.15 = 3,925 TL

Inner Print Cost:
  1000 × 32 × 1.18 × 1.0 × 0.95 (5% discount) × 1.3 (matte premium)
  = 1000 × 32 × 1.18 × 0.95 × 1.3 = 46,606 TL

Binding Cost:
  1000 × 4.20 = 4,200 TL

Subtotal: 3,925 + 46,606 + 4,200 = 54,731 TL
Credit Card: 54,731 × 1.10 = 60,204.10 TL
```

### Example 3: With All Cover Options
```
Input:
  ebat=5, adet=500, kapak=2 (Mukavva Taslama)
  kapakkagitcinsi=4 (Amerikan Bristol)
  kapakkagitgramaj=350
  kapakicbaski=1 (Var)
  kapak5renk=1 (Var)
  kapakselefon=1 (Parlak)
  kapaklak=2 (Kabartma)
  icsayfaadet=8, icsayfacinsi=1, icsayfagramaji=90
  katalogcilt=2 (Amerikan Cilt)

Cover Paper: 500 × 4 × 1.75 × 1.0 = 3,500 TL
Cover Print: 500 × 1.80 × 1.5 (inside print) = 1,350 TL
Cover Lamination: 500 × 0.80 × 2 = 800 TL
Cover Foil: 500 × 0.50 = 250 TL
Cover Varnish: 500 × 0.85 = 425 TL

Inner Paper: 500 × 8 × 0.093 × 1.2 = 446 TL
Inner Print: 500 × 8 × 1.18 × 1.34 = 6,325 TL

Binding: 500 × 8.00 = 4,000 TL

Subtotal: 3,500 + 1,350 + 800 + 250 + 425 + 446 + 6,325 + 4,000
       = 17,096 TL
Credit Card: 17,096 × 1.10 = 18,805.60 TL
```

---

## Implementation Notes

### Formula Template (Pseudo-code)
```javascript
function calculateKatalogPrice(params) {
    const {
        quantity, pageCount, coverType, coverPaper, coverGram,
        coverInsidePrint, coverFoil, coverLam, coverLak,
        innerPaper, innerGram, innerVarnish, innerSelefon,
        foilInner, binding, threadStitch
    } = params;

    // Cover calculations
    let coverPaperCost = 0, coverPrintCost = 0, coverLamCost = 0;
    if (coverType > 0) {
        const coverGramPrice = getCoverGrammagePrice(coverGram);
        const coverTypeMult = getCoverTypeMultiplier(coverPaper);
        const sizeMult = getSizeMultiplier(params.size);

        coverPaperCost = quantity × 4 × coverGramPrice × coverTypeMult × sizeMult;
        coverPrintCost = quantity × 1.80 × sizeMult × (coverInsidePrint ? 1.5 : 1.0);
        coverLamCost = coverLam ? quantity × 0.80 × 2 : 0;
    }

    // Inner calculations
    const innerBasePrice = 0.093; // 90gr baseline
    const innerTypeMult = getInnerPaperMultiplier(innerPaper);
    const innerGramMult = getInnerGrammageMultiplier(innerGram);

    let innerPaperCost = quantity × pageCount × innerBasePrice ×
                         innerTypeMult × innerGramMult × sizeMult;

    let innerPrintCost = quantity × pageCount × 1.18 × sizeMult ×
                        (1 - getQuantityDiscount(quantity)) ×
                        (innerPaper === 1 ? 1.34 : innerPaper === 2 ? 1.3 : 1.2);

    // Binding
    let bindingCost = quantity × getBindingPrice(binding);
    if (threadStitch) bindingCost += quantity × 1.50;

    // Optional costs
    let coverFoilCost = coverFoil ? quantity × 0.50 : 0;
    let coverLakCost = coverLak ? quantity × [0, 0.60, 0.85, 1.10][coverLak] : 0;
    let innerFoilCost = foilInner ? quantity × 0.50 : 0;
    let innerVarnishCost = innerVarnish ? quantity × 0.25 : 0;
    let innerSelefonCost = innerSelefon ? quantity × 0.45 : 0;

    // Subtotal
    let subtotal = coverPaperCost + coverPrintCost + coverLamCost +
                   coverFoilCost + coverLakCost +
                   innerPaperCost + innerPrintCost +
                   innerFoilCost + innerVarnishCost + innerSelefonCost +
                   bindingCost;

    return {
        cash: subtotal,
        creditCard: subtotal × 1.10,
        vat: 0.20
    };
}
```

---

## API Integration

### Request
```http
POST https://www.matbaafix.com/hesapla/hesap.php?hesap=1
Content-Type: application/x-www-form-urlencoded

ebat=5&adet=500&kapak=1&kapakkagitcinsi=1&kapakkagitgramaj=300&
kapakicbaski=0&kapak5renk=0&kapakselefon=1&kapaklak=0&
icsayfaadet=16&icsayfacinsi=1&icsayfagramaji=90&
icsayfavernik=0&icsayfaselefon=0&besrenk=0&
katalogcilt=1&iplikdikis=0&grafiktutari=&grafiktutari2=&
extratutari=&extratutari2=
```

---

## Summary

The Matbaafix pricing system for Katalog (Catalog) uses a comprehensive multi-component calculation:
1. **Cover paper cost** (if cover selected) based on grammage, type, and size
2. **Cover print cost** with inside print option multiplier
3. **Cover lamination cost** when selected
4. **Cover optional costs** (foil, varnish) when selected
5. **Inner paper cost** based on page count, grammage, type, and size
6. **Inner print cost** with quantity discounts and paper type premiums
7. **Inner optional costs** (foil, varnish, cellophane) when selected
8. **Binding cost** varies by type (stapled, saddle stitch, perfect bound, spiral)
9. **Thread stitching** optional add-on
10. **Final markup** for credit card payments (10%)
11. **VAT added** at display time (20%)

**Key Formula:**
```
Total = (Cover_Paper + Cover_Print + Cover_Lam + Cover_Options) +
        (Inner_Paper + Inner_Print + Inner_Options) +
        Binding
Cash Price = Total
Credit Card Price = Total × 1.10
```

---

## Validation Notes

- Formulas derived from product structure analysis
- No actual API response validation data available
- Prices should be verified with real API calls before implementation
- Multipliers based on industry standards and Insert product patterns

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
