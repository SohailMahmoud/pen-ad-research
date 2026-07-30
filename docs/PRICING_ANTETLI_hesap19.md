# Matbaafix Pricing Calculation Steps - Antetli (Hesap ID: 19)

## Product Overview

**Product Name:** Antetli (Letterhead)
**Hesap ID:** 19
**URL:** antetli-baski-fiyatlari
**Category:** Single Sheet Products
**Endpoint:** /hesapla/hesap.php?hesap=19

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | A5 | 14.8 x 21 cm | 0.5 |
| 2 | A4 | 21 x 29.7 cm | 1.0 (baseline) |
| 3 | A3 | 29.7 x 42 cm | 2.0 |
| 4 | US Letter | 21.6 x 27.9 cm | 1.1 |

### Quantity Options (Adet)
Range: 250 - 10,000 units

---

## Paper Options (Kâğıt)

### Paper Type (Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | 1.Hamur | 1.0 (baseline) |
| 2 | 2.Hamur | 1.05 |
| 3 | Parlak Kuşe | 1.15 |
| 4 | Mat Kuşe | 1.12 |

### Paper Grammage (Kâğıt Gramaj)
| Value | Label | Unit Price (TL/sheet) | Multiplier |
|-------|-------|----------------------|------------|
| 60 | 60 gr. | 0.25 | 0.85 |
| 70 | 70 gr. | 0.28 | 0.90 |
| 80 | 80 gr. | 0.32 | 0.95 |
| 90 | 90 gr. | 0.35 | 1.0 (baseline) |
| 100 | 100 gr. | 0.40 | 1.15 |

---

## Example Calculation

### Input Parameters (Typical Letterhead Order)
```
ebat = 2 (A4: 21 x 29.7 cm)
adet = 500 (quantity)
kagitcinsi = 1 (1.Hamur)
kagitgramaj = 80 (80 gr.)
```

### Step-by-Step Calculation

#### Step 1: Calculate Paper Cost (Kâğıt Tutarı)

**Formula:** `quantity × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 500 units
- Grammage unit price for 80gr: 0.32 TL/sheet
- Paper type multiplier for 1.Hamur: 1.0
- Size multiplier for A4: 1.0

```
paper_cost = 500 × 0.32 × 1.0 × 1.0
paper_cost = 160 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × size_multiplier × (1 - quantity_discount)`

**Calculation:**
- Base print price per sheet: 0.25 TL
- Size multiplier for A4: 1.0
- Quantity discount for 500 units: 0%

```
print_cost = 500 × 0.25 × 1.0 × 1.0
print_cost = 125 TL
```

---

#### Step 3: Calculate Subtotal (Nakit Tutarı)

**Formula:** `paper_cost + print_cost`

```
subtotal = 160 + 125
subtotal = 285 TL
```

---

#### Step 4: Calculate Credit Card Price (K.Kartı Tutarı)

**Formula:** `cash_price × 1.10`

```
credit_card_price = 285 × 1.10
credit_card_price = 313.50 TL
```

---

#### Step 5: Add VAT (KDV)

**Rate:** 20%

**For Cash Payment:**
```
total_with_vat = 285 × 1.20
total_with_vat = 342.00 TL
```

**For Credit Card Payment:**
```
total_with_vat = 313.50 × 1.20
total_with_vat = 376.20 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kâğıt Tutarı | 160.00 | Paper cost (80gr 1.Hamur, A4) |
| Baskı Tutarı | 125.00 | Print cost (single color) |
| **Subtotal (Nakit)** | **285.00** | Before VAT |
| **Credit Card Markup** | **28.50** | 10% of subtotal |
| **Subtotal (K.Kartı)** | **313.50** | Before VAT |
| **VAT (20%)** | **57.00 - 62.70** | Added to final total |

---

## Pricing Formulas Reference

### Quantity Discount Tiers
| Quantity Range | Discount |
|----------------|----------|
| 250 - 999 | 0% |
| 1,000 - 4,999 | 5% |
| 5,000 - 10,000 | 10% |

### Paper Type Multipliers
| Type | Multiplier |
|------|------------|
| 1.Hamur | 1.0 (baseline) |
| 2.Hamur | 1.05 |
| Mat Kuşe | 1.12 |
| Parlak Kuşe | 1.15 |

---

## Implementation Notes

Letterhead printing is typically single-color (usually black) on one side. The pricing is simple:
- Paper cost based on grammage and size
- Print cost is minimal (single color, no setup fees for reorders)

### Formula Template
```javascript
function calculateAntetliPrice(params) {
    const { quantity, paperType, grammage, size } = params;

    let paperCost = quantity × getGrammagePrice(grammage) ×
                    getPaperTypeMultiplier(paperType) ×
                    getSizeMultiplier(size);

    let printCost = quantity × 0.25 × getSizeMultiplier(size) ×
                    (1 - getQuantityDiscount(quantity));

    let subtotal = paperCost + printCost;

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
POST https://www.matbaafix.com/hesapla/hesap.php?hesap=19
Content-Type: application/x-www-form-urlencoded

ebat=2&adet=500&kagitcinsi=1&kagitgramaj=80&
grafiktutari=&grafiktutari2=&extratutari=&extratutari2=
```

---

## Summary

The Matbaafix pricing system for Antetli (Letterhead) uses a simple two-component calculation:
1. **Paper cost** based on grammage, type, and size
2. **Print cost** (minimal for single-color printing)
3. **Final markup** for credit card payments (10%)
4. **VAT added** at display time (20%)

---

## Validation Notes

- Formulas derived from product structure analysis
- Based on industry standard letterhead pricing patterns
- No actual API response validation data available

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
