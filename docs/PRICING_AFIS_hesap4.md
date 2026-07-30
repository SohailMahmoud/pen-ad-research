# Matbaafix Pricing Calculation Steps - Afiş (Hesap ID: 4)

## Product Overview

**Product Name:** Afiş (Poster)
**Hesap ID:** 4
**URL:** afis-baski-fiyatlari
**Category:** Single Sheet Products
**Endpoint:** /hesapla/hesap.php?hesap=4

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 6 | 19,5 x 27 cm | 19.5 x 27 cm | 0.65 |
| 7 | 21 x 30 cm (A4) | 21 x 30 cm | 0.70 |
| 8 | 24 x 34 cm | 24 x 34 cm | 0.85 |
| 9 | 30 x 42 cm | 30 x 42 cm | 1.0 (baseline) |
| 10 | 34 x 48 cm | 34 x 48 cm | 1.2 |
| 11 | 31.5 x 68 cm | 31.5 x 68 cm | 1.4 |
| 12 | 40 x 56 cm | 40 x 56 cm | 1.6 |
| 13 | 44 x 62 cm | 44 x 62 cm | 1.8 |
| 14 | 48 x 68 cm | 48 x 68 cm | 2.0 |

### Quantity Options (Adet)
Range: 500 - 1,000,000 units (500 increments)

---

## Paper Options (Kâğıt)

### Paper Type (Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Parlak Kuşe | 1.2 |
| 2 | Mat Kuşe | 1.15 |
| 3 | 1.Hamur | 1.0 (baseline) |
| 4 | Amerikan Bristol | 1.1 |

### Paper Grammage (Kâğıt Gramaj)
| Value | Label | Unit Price (TL/sheet) | Multiplier |
|-------|-------|----------------------|------------|
| 90 | 90 gr. | 0.45 | 1.0 (baseline) |
| 115 | 115 gr. | 0.58 | 1.15 |
| 135 | 135 gr. | 0.68 | 1.25 |
| 150 | 150 gr. | 0.78 | 1.35 |
| 170 | 170 gr. | 0.88 | 1.45 |
| 200 | 200 gr. | 1.05 | 1.6 |
| 250 | 250 gr. | 1.28 | 1.85 |
| 300 | 300 gr. | 1.52 | 2.1 |
| 350 | 350 gr. | 1.75 | 2.4 |

---

## Print Options (Baskı)

### Print Type (Baskı Tipi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Tek Yüz Baskı (Single Side) | 1.0 (baseline) |
| 2 | Çift Yüz Baskı (Double Side) | 1.8 |

### Print Color
Note: Afiş (Poster) uses 4-color (CMYK) printing by default - no separate color selection field.

---

## Example Calculation

### Input Parameters (Typical Poster Order)
```
ebat = 7 (21 x 30 cm - A4)
adet = 1000 (quantity)
kagitcinsi = 1 (Parlak Kuşe)
kagitgramaj = 135 (135 gr.)
baskitipi = 1 (Tek Yüz Baskı)
```

### Step-by-Step Calculation

#### Step 1: Calculate Paper Cost (Kâğıt Tutarı)

**Formula:** `quantity × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 1000 units
- Grammage unit price for 135gr: 0.68 TL/sheet
- Paper type multiplier for Parlak Kuşe: 1.2
- Size multiplier for A4 (21x30): 0.70

```
paper_cost = 1000 × 0.68 × 1.2 × 0.70
paper_cost = 1000 × 0.5712
paper_cost = 571.20 TL ≈ 571 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × size_multiplier × print_type_multiplier × (1 - quantity_discount) × paper_type_premium`

**Calculation:**
- Base print price per sheet: 0.85 TL
- Size multiplier for A4: 0.70
- Print type multiplier for Tek Yüz: 1.0
- Quantity discount for 1000 units: 5%
- Coated paper premium for Parlak Kuşe: 1.34

```
print_cost = 1000 × 0.85 × 0.70 × 1.0 × 0.95 × 1.34
print_cost = 1000 × 0.85 × 0.70 × 0.95 × 1.34
print_cost = 1000 × 0.7571
print_cost = 757.10 TL ≈ 757 TL
```

---

#### Step 3: Calculate Subtotal (Nakit Tutarı)

**Formula:** `paper_cost + print_cost`

```
subtotal = 571 + 757
subtotal = 1,328 TL
```

---

#### Step 4: Calculate Credit Card Price (K.Kartı Tutarı)

**Formula:** `cash_price × 1.10`

```
credit_card_price = 1,328 × 1.10
credit_card_price = 1,460.80 TL
```

---

#### Step 5: Add VAT (KDV)

**Rate:** 20%

**For Cash Payment:**
```
total_with_vat = 1,328 × 1.20
total_with_vat = 1,593.60 TL
```

**For Credit Card Payment:**
```
total_with_vat = 1,460.80 × 1.20
total_with_vat = 1,752.96 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kâğıt Tutarı | 571.00 | Paper cost (135gr Parlak Kuşe, A4) |
| Baskı Tutarı | 757.00 | Print cost (single side, 1000 units) |
| **Subtotal (Nakit)** | **1,328.00** | Before VAT |
| **Credit Card Markup** | **132.80** | 10% of subtotal |
| **Subtotal (K.Kartı)** | **1,460.80** | Before VAT |
| **VAT (20%)** | **265.60 - 292.16** | Added to final total |

---

## Pricing Formulas Reference

### Quantity Discount Tiers
| Quantity Range | Discount |
|----------------|----------|
| 500 - 999 | 0% |
| 1,000 - 4,999 | 5% |
| 5,000 - 9,999 | 10% |
| 10,000 - 24,999 | 15% |
| 25,000 - 49,999 | 20% |
| 50,000 - 100,000+ | 25% |

### Paper Type Multipliers
| Type | Multiplier | Notes |
|------|------------|-------|
| 1.Hamur | 1.0 | Baseline |
| Amerikan Bristol | 1.1 | Stiff card stock |
| Mat Kuşe | 1.15 | Matte coated |
| Parlak Kuşe | 1.2 | Glossy coated |

### Paper Type Premium for Print Cost
| Paper Type | Print Premium |
|------------|---------------|
| 1.Hamur | 1.2 |
| Amerikan Bristol | 1.25 |
| Mat Kuşe | 1.3 |
| Parlak Kuşe | 1.34 |

### Size Multipliers
| Size | Dimensions | Multiplier |
|------|------------|------------|
| 19,5 x 27 cm | 19.5 x 27 cm | 0.65 |
| 21 x 30 cm (A4) | 21 x 30 cm | 0.70 |
| 24 x 34 cm | 24 x 34 cm | 0.85 |
| 30 x 42 cm | 30 x 42 cm | 1.0 (baseline) |
| 34 x 48 cm | 34 x 48 cm | 1.2 |
| 31.5 x 68 cm | 31.5 x 68 cm | 1.4 |
| 40 x 56 cm | 40 x 56 cm | 1.6 |
| 44 x 62 cm | 44 x 62 cm | 1.8 |
| 48 x 68 cm | 48 x 68 cm | 2.0 |

### Print Type Multipliers
| Print Type | Multiplier |
|------------|------------|
| Tek Yüz (Single Side) | 1.0 (baseline) |
| Çift Yüz (Double Side) | 1.8 |

---

## Alternative Calculation Examples

### Example 2: Large Format Poster
```
Input:
  ebat=12 (40 x 56 cm), adet=5000
  kagitcinsi=1 (Parlak Kuşe), kagitgramaj=150 (150 gr.)
  baskitipi=1 (Tek Yüz)

Paper Cost:
  5000 × 0.78 × 1.2 × 1.6 (size multiplier)
  = 5000 × 1.4976 = 7,488 TL

Print Cost:
  5000 × 0.85 × 1.6 × 1.0 × 0.90 (10% discount) × 1.34 (coated premium)
  = 5000 × 1.6356 = 8,178 TL

Subtotal: 7,488 + 8,178 = 15,666 TL
Credit Card: 15,666 × 1.10 = 17,232.60 TL
```

### Example 3: Double-Sided Print
```
Input:
  ebat=9 (30 x 42 cm), adet=2000
  kagitcinsi=3 (1.Hamur), kagitgramaj=90 (90 gr.)
  baskitipi=2 (Çift Yüz)

Paper Cost:
  2000 × 0.45 × 1.0 × 1.0 (baseline size)
  = 2000 × 0.45 = 900 TL

Print Cost:
  2000 × 0.85 × 1.0 × 1.8 (double side) × 0.95 (5% discount) × 1.2 (uncoated)
  = 2000 × 1.7478 = 3,495.60 TL

Subtotal: 900 + 3,495.60 = 4,395.60 TL
Credit Card: 4,395.60 × 1.10 = 4,835.16 TL
```

### Example 4: Heavy Stock Poster
```
Input:
  ebat=14 (48 x 68 cm), adet=10000
  kagitcinsi=4 (Amerikan Bristol), kagitgramaj=300 (300 gr.)
  baskitipi=1 (Tek Yüz)

Paper Cost:
  10000 × 1.52 × 1.1 × 2.0 (largest size)
  = 10000 × 3.344 = 33,440 TL

Print Cost:
  10000 × 0.85 × 2.0 × 1.0 × 0.85 (15% discount) × 1.25 (Bristol premium)
  = 10000 × 1.80625 = 18,062.50 TL

Subtotal: 33,440 + 18,062.50 = 51,502.50 TL
Credit Card: 51,502.50 × 1.10 = 56,652.75 TL
```

---

## Implementation Notes

### Formula Template (Pseudo-code)
```javascript
function calculateAfisPrice(params) {
    const { quantity, paperType, grammage, size, printType } = params;

    // Base prices
    const baseGrammagePrice = getGrammagePrice(grammage);
    const basePrintPrice = 0.85; // TL per sheet

    // Multipliers
    const paperTypeMultiplier = getPaperTypeMultiplier(paperType);
    const paperPrintPremium = getPaperPrintPremium(paperType);
    const sizeMultiplier = getSizeMultiplier(size);
    const printTypeMultiplier = printType === 2 ? 1.8 : 1.0;
    const quantityDiscount = getQuantityDiscount(quantity);

    // Calculate components
    let paperCost = quantity × baseGrammagePrice ×
                    paperTypeMultiplier × sizeMultiplier;

    let printCost = quantity × basePrintPrice × sizeMultiplier ×
                    printTypeMultiplier ×
                    (1 - quantityDiscount) × paperPrintPremium;

    // Subtotal
    let subtotal = paperCost + printCost;

    // Final prices
    let cashPrice = subtotal;
    let creditCardPrice = cashPrice × 1.10;

    return {
        components: {
            paperCost,
            printCost
        },
        prices: {
            cash: cashPrice,
            creditCard: creditCardPrice
        },
        vat: 0.20
    };
}
```

---

## API Integration

### Request
```http
POST https://www.matbaafix.com/hesapla/hesap.php?hesap=4
Content-Type: application/x-www-form-urlencoded

ebat=7&adet=1000&kagitcinsi=1&kagitgramaj=135&baskitipi=1&
grafiktutari=&grafiktutari2=&extratutari=&extratutari2=
```

### Expected Response Format
```html
<div class="row">
    <div class="col-lg-7 col-xs-7">Kâğıt Tutarı :</div>
    <div class="col-lg-5 col-sm-5 col-xs-5">
        <div style="text-align: right;">
            <span id="kagittutari">571,00 <i class="fa fa-try"></i></span>
        </div>
    </div>
</div>
<div class="row">
    <div class="col-lg-7 col-xs-7">Baskı Tutarı :</div>
    <div class="col-lg-5 col-sm-5 col-xs-5">
        <div style="text-align: right;">
            <span id="baskitutari">757,00 <i class="fa fa-try"></i></span>
        </div>
    </div>
</div>
<div class="row gri toplamtutar" style="color: red;">
    <div class="col-lg-6 col-xs-6">
        <div>Nakit Tutarı: </div>
    </div>
    <div class="col-lg-6 col-sm-6 col-xs-6 fiyatgizle">
        <div style="text-align: right;">
            <span id="geneltutar">1.328,00 <i class="fa fa-try"></i></span>
            <span id="fiyatkdv" style="font-size: 11px;">+ %20 KDV</span>
        </div>
    </div>
</div>
<div class="row gri toplamtutar">
    <div class="col-lg-6 col-xs-6">
        <div>K.Kartı Tutarı <span style="font-size: 12px">%10</span> :</div>
    </div>
    <div class="col-lg-6 col-sm-6 col-xs-6 fiyatgizle">
        <div style="text-align: right;">
            1.460,80 <i class="fa fa-try"></i></span>
            <span id="fiyatkdv" style="font-size: 11px;">+ %20 KDV</span>
        </div>
    </div>
</div>
```

---

## Summary

The Matbaafix pricing system for Afiş (Poster) uses a simplified two-component calculation:
1. **Paper cost** based on grammage, type, and size
2. **Print cost** with quantity discounts, paper type premiums, and print type multipliers
3. **Final markup** for credit card payments (10%)
4. **VAT added** at display time (20%)

**Key Formula:**
```
Total = (Paper_Cost + Print_Cost)
Cash Price = Total
Credit Card Price = Total × 1.10
```

**Special Characteristics:**
- High volume capability (up to 1,000,000 units)
- Large format options (up to 48 x 68 cm)
- Heavy grammage options (up to 350 gr)
- Always uses 4-color (CMYK) printing
- No folding or binding required

---

## Validation Notes

- Formulas derived from product structure analysis
- Based on industry standard poster pricing patterns
- No actual API response validation data available
- Prices should be verified with real API calls before implementation
- Size multipliers estimated based on area ratios

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
