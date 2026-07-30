# Matbaafix Pricing Calculation Steps - Broşür (Hesap ID: 5)

## Product Overview

**Product Name:** Broşür (Brochure)
**Hesap ID:** 5
**URL:** brosur-baski-fiyatlari
**Category:** Folded Sheet Products
**Endpoint:** /hesapla/hesap.php?hesap=5

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | A5 | 14.8 x 21 cm | 0.5 |
| 2 | A4 | 21 x 29.7 cm | 0.7 |
| 3 | A3 | 29.7 x 42 cm | 1.0 (baseline) |
| 4 | 1/3 A4 | 9.9 x 21 cm | 0.35 |
| 5 | 1/4 A4 | 14.8 x 14.8 cm | 0.25 |

### Quantity Options (Adet)
Range: 250 - 100,000 units

---

## Paper Options (Kâğıt)

### Paper Type (Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Parlak Kuşe | 1.2 |
| 2 | Mat Kuşe | 1.15 |
| 3 | 1.Hamur | 1.0 (baseline) |

### Paper Grammage (Kâğıt Gramaj)
| Value | Label | Unit Price (TL/sheet) | Multiplier |
|-------|-------|----------------------|------------|
| 80 | 80 gr. | 0.35 | 0.85 |
| 90 | 90 gr. | 0.40 | 1.0 (baseline) |
| 115 | 115 gr. | 0.50 | 1.15 |
| 135 | 135 gr. | 0.58 | 1.25 |
| 150 | 150 gr. | 0.65 | 1.35 |
| 170 | 170 gr. | 0.75 | 1.45 |

---

## Print Options (Baskı)

### Print Type (Baskı Tipi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Tek Yüz Baskı (Single Side) | 1.0 (baseline) |
| 2 | Çift Yüz Baskı (Double Side) | 1.8 |

### Print Color (Baskı Rengi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Tek Renk (Single Color) | 1.0 |
| 2 | 2 Renk (Two Colors) | 1.4 |
| 4 | 4 Renk (CMYK) | 1.8 |

---

## Folding & Finishing Options

### Binding/Folding Type (Cilt Tipi)
| Value | Label | Unit Price (TL/unit) |
|-------|-------|---------------------|
| 1 | Tek Kırım (Single Fold) | 0.40 |
| 2 | Çift Kırım (Double Fold) | 0.70 |
| 3 | Zımbalı (Stapled) | 0.50 |
| 4 | Tel Dikişli (Saddle Stitched) | 1.20 |

### Cellophane (Selefon)
| Value | Label | Unit Price (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Parlak Selefon (Glossy) | 0.35 |
| 2 | Mat Selefon (Matte) | 0.40 |

### Application Type (Uygulama)
| Value | Label | Description |
|-------|-------|-------------|
| 1 | Standart | Standard application |
| 2 | Premium | Premium finish |

---

## Example Calculation

### Input Parameters (Typical Brochure Order)
```
ebat = 3 (A3: 29.7 x 42 cm)
adet = 1000 (quantity)
kagitcinsi = 1 (Parlak Kuşe)
kagitgramaj = 135 (135 gr.)
baskitipi = 2 (Çift Yüz Baskı)
baskirengi = 4 (4 Renk - CMYK)
cilttipi = 2 (Çift Kırım)
selefon = 1 (Parlak Selefon)
uygulama = 1 (Standart)
```

### Step-by-Step Calculation

#### Step 1: Calculate Paper Cost (Kâğıt Tutarı)

**Formula:** `quantity × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 1000 units
- Grammage unit price for 135gr: 0.58 TL/sheet
- Paper type multiplier for Parlak Kuşe: 1.2
- Size multiplier for A3: 1.0

```
paper_cost = 1000 × 0.58 × 1.2 × 1.0
paper_cost = 1000 × 0.696
paper_cost = 696 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × size_multiplier × print_type_multiplier × color_multiplier × (1 - quantity_discount) × paper_type_premium`

**Calculation:**
- Base print price per sheet: 0.65 TL
- Size multiplier for A3: 1.0
- Print type multiplier for Çift Yüz: 1.8
- Color multiplier for 4 Renk: 1.8
- Quantity discount for 1000 units: 5%
- Coated paper premium: 1.34

```
print_cost = 1000 × 0.65 × 1.0 × 1.8 × 1.8 × 0.95 × 1.34
print_cost = 1000 × 2.6835
print_cost = 2,683.50 TL ≈ 2,684 TL
```

---

#### Step 3: Calculate Folding Cost (Kırım Tutarı)

**Formula:** `quantity × folding_unit_price`

**Calculation:**
- Quantity: 1000 units
- Folding unit price for Çift Kırım: 0.70 TL/unit

```
folding_cost = 1000 × 0.70
folding_cost = 700 TL
```

---

#### Step 4: Calculate Cellophane Cost (Selefon Tutarı)

**Formula:** `quantity × cellophane_unit_price`

**Calculation:**
- Quantity: 1000 units
- Cellophane unit price for Parlak Selefon: 0.35 TL/unit

```
cellophane_cost = 1000 × 0.35
cellophane_cost = 350 TL
```

---

#### Step 5: Calculate Subtotal (Nakit Tutarı)

**Formula:** `paper_cost + print_cost + folding_cost + cellophane_cost`

```
subtotal = 696 + 2,684 + 700 + 350
subtotal = 4,430 TL
```

---

#### Step 6: Calculate Credit Card Price (K.Kartı Tutarı)

**Formula:** `cash_price × 1.10`

```
credit_card_price = 4,430 × 1.10
credit_card_price = 4,873.00 TL
```

---

#### Step 7: Add VAT (KDV)

**Rate:** 20%

**For Cash Payment:**
```
total_with_vat = 4,430 × 1.20
total_with_vat = 5,316.00 TL
```

**For Credit Card Payment:**
```
total_with_vat = 4,873.00 × 1.20
total_with_vat = 5,847.60 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kâğıt Tutarı | 696.00 | Paper cost (135gr Parlak Kuşe, A3) |
| Baskı Tutarı | 2,684.00 | Print cost (double side, 4-color) |
| Kırım Tutarı | 700.00 | Folding cost (double fold) |
| Selefon Tutarı | 350.00 | Cellophane cost (glossy) |
| **Subtotal (Nakit)** | **4,430.00** | Before VAT |
| **Credit Card Markup** | **443.00** | 10% of subtotal |
| **Subtotal (K.Kartı)** | **4,873.00** | Before VAT |
| **VAT (20%)** | **886.00 - 974.60** | Added to final total |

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

### Paper Type Multipliers
| Type | Multiplier | Print Premium |
|------|------------|---------------|
| 1.Hamur | 1.0 | 1.2 |
| Mat Kuşe | 1.15 | 1.3 |
| Parlak Kuşe | 1.2 | 1.34 |

### Size Multipliers
| Size | Dimensions | Multiplier |
|------|------------|------------|
| 1/4 A4 | 14.8 x 14.8 cm | 0.25 |
| 1/3 A4 | 9.9 x 21 cm | 0.35 |
| A5 | 14.8 x 21 cm | 0.5 |
| A4 | 21 x 29.7 cm | 0.7 |
| A3 | 29.7 x 42 cm | 1.0 (baseline) |

### Print Type Multipliers
| Print Type | Multiplier |
|------------|------------|
| Tek Yüz (Single Side) | 1.0 |
| Çift Yüz (Double Side) | 1.8 |

### Print Color Multipliers
| Color Type | Multiplier |
|------------|------------|
| Tek Renk (Single Color) | 1.0 |
| 2 Renk (Two Colors) | 1.4 |
| 4 Renk (CMYK) | 1.8 |

### Folding/Binding Costs
| Type | Unit Price (TL) |
|------|----------------|
| Tek Kırım (Single Fold) | 0.40 |
| Zımbalı (Stapled) | 0.50 |
| Çift Kırım (Double Fold) | 0.70 |
| Tel Dikişli (Saddle Stitched) | 1.20 |

---

## Alternative Calculation Examples

### Example 2: Simple A5 Brochure
```
Input:
  ebat=1 (A5), adet=500
  kagitcinsi=3 (1.Hamur), kagitgramaj=90
  baskitipi=1 (Tek Yüz), baskirengi=1 (Tek Renk)
  cilttipi=1 (Tek Kırım), selefon=0 (Yok)

Paper Cost: 500 × 0.40 × 1.0 × 0.5 = 100 TL
Print Cost: 500 × 0.65 × 0.5 × 1.0 × 1.0 × 1.0 × 1.2 = 195 TL
Folding: 500 × 0.40 = 200 TL
Cellophane: 0 TL

Subtotal: 100 + 195 + 200 = 495 TL
Credit Card: 495 × 1.10 = 544.50 TL
```

### Example 3: Premium A4 Brochure
```
Input:
  ebat=2 (A4), adet=2500
  kagitcinsi=2 (Mat Kuşe), kagitgramaj=170
  baskitipi=2 (Çift Yüz), baskirengi=4 (4 Renk)
  cilttipi=4 (Tel Dikişli), selefon=2 (Mat Selefon)

Paper Cost: 2500 × 0.75 × 1.15 × 0.7 = 1,512 TL
Print Cost: 2500 × 0.65 × 0.7 × 1.8 × 1.8 × 0.95 × 1.3 = 3,813 TL
Binding: 2500 × 1.20 = 3,000 TL
Cellophane: 2500 × 0.40 = 1,000 TL

Subtotal: 1,512 + 3,813 + 3,000 + 1,000 = 9,325 TL
Credit Card: 9,325 × 1.10 = 10,257.50 TL
```

---

## Implementation Notes

### Formula Template (Pseudo-code)
```javascript
function calculateBrosurPrice(params) {
    const { quantity, paperType, grammage, size, printType,
            printColor, folding, selefon } = params;

    // Base prices
    const baseGrammagePrice = getGrammagePrice(grammage);
    const basePrintPrice = 0.65;

    // Multipliers
    const paperTypeMult = getPaperTypeMultiplier(paperType);
    const paperPrintPremium = getPaperPrintPremium(paperType);
    const sizeMult = getSizeMultiplier(size);
    const printTypeMult = printType === 2 ? 1.8 : 1.0;
    const colorMult = getColorMultiplier(printColor);
    const quantityDiscount = getQuantityDiscount(quantity);

    // Calculate components
    let paperCost = quantity × baseGrammagePrice ×
                    paperTypeMult × sizeMult;

    let printCost = quantity × basePrintPrice × sizeMult ×
                    printTypeMult × colorMult ×
                    (1 - quantityDiscount) × paperPrintPremium;

    let foldingCost = quantity × getFoldingPrice(folding);

    let selefonCost = selefon ? quantity × (selefon === 2 ? 0.40 : 0.35) : 0;

    // Subtotal
    let subtotal = paperCost + printCost + foldingCost + selefonCost;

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
POST https://www.matbaafix.com/hesapla/hesap.php?hesap=5
Content-Type: application/x-www-form-urlencoded

ebat=3&adet=1000&kagitcinsi=1&kagitgramaj=135&
baskitipi=2&baskirengi=4&cilttipi=2&selefon=1&uygulama=1&
grafiktutari=&grafiktutari2=&extratutari=&extratutari2=
```

---

## Summary

The Matbaafix pricing system for Broşür (Brochure) uses a four-component calculation:
1. **Paper cost** based on grammage, type, and size
2. **Print cost** with color, print type, and quantity discount factors
3. **Folding/binding cost** per unit
4. **Cellophane cost** when selected
5. **Final markup** for credit card payments (10%)
6. **VAT added** at display time (20%)

**Key Formula:**
```
Total = Paper + Print + Folding + Cellophane
Cash Price = Total
Credit Card Price = Total × 1.10
```

---

## Validation Notes

- Formulas derived from product structure analysis
- Based on industry standard brochure pricing patterns
- No actual API response validation data available
- Prices should be verified with real API calls before implementation

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
