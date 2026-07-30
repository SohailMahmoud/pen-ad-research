# Matbaafix Pricing Calculation Steps - Etiket (Hesap ID: 17)

## Product Overview

**Product Name:** Etiket (Label/Sticker)
**Hesap ID:** 17
**URL:** etiket-baski-fiyatlari
**Category:** Specialty Products
**Endpoint:** /hesapla/hesap.php?hesap=17

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | 5 x 5 cm | 5 x 5 cm | 0.5 |
| 2 | 10 x 5 cm | 10 x 5 cm | 1.0 (baseline) |
| 3 | 10 x 10 cm | 10 x 10 cm | 2.0 |
| 4 | 15 x 10 cm | 15 x 10 cm | 3.0 |

### Quantity Options (Adet)
Range: 250 - 100,000 units

### Label Type (Tür)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Standart Etiket | 1.0 |
| 2 | Şeffaf Etiket | 1.3 |
| 3 | Gümüş Etiket | 1.5 |
| 4 | Altın Etiket | 1.6 |

### Cutting Type (Kesim)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 1 | Tam Kesim (Full Cut) | 0.05 |
| 2 | Yarım Kesim (Kiss Cut) | 0.08 |

---

## Example Calculation

### Input Parameters (Typical Label Order)
```
ebat = 2 (10 x 5 cm)
adet = 1000 (quantity)
turu = 1 (Standart Etiket)
kesim = 1 (Tam Kesim)
```

### Step-by-Step Calculation

#### Step 1: Calculate Material Cost (Malzeme Tutarı)

**Formula:** `quantity × base_material_price × size_multiplier × type_multiplier`

**Calculation:**
- Quantity: 1000 units
- Base material price: 0.15 TL/unit
- Size multiplier: 1.0
- Type multiplier for Standart: 1.0

```
material_cost = 1000 × 0.15 × 1.0 × 1.0
material_cost = 150 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × size_multiplier`

**Calculation:**
- Base print price: 0.20 TL/unit

```
print_cost = 1000 × 0.20 × 1.0
print_cost = 200 TL
```

---

#### Step 3: Calculate Cutting Cost (Kesim Tutarı)

**Formula:** `quantity × cutting_unit_price`

**Calculation:**
- Cutting unit price for Tam Kesim: 0.05 TL/unit

```
cutting_cost = 1000 × 0.05
cutting_cost = 50 TL
```

---

#### Step 4: Calculate Subtotal (Nakit Tutarı)

**Formula:** `material_cost + print_cost + cutting_cost`

```
subtotal = 150 + 200 + 50
subtotal = 400 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Malzeme Tutarı | 150.00 | Material cost |
| Baskı Tutarı | 200.00 | Print cost |
| Kesim Tutarı | 50.00 | Cutting cost |
| **Subtotal (Nakit)** | **400.00** | Before VAT |

---

## Implementation Notes

Label pricing includes:
- Material cost based on label type
- Print cost per label
- Cutting cost (die or kiss cut)

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
