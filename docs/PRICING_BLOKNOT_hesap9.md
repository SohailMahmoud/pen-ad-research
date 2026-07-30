# Matbaafix Pricing Calculation Steps - Bloknot (Hesap ID: 9)

## Product Overview

**Product Name:** Bloknot (Notepad)
**Hesap ID:** 9
**URL:** bloknot-baski-fiyatlari
**Category:** Notepad Products
**Endpoint:** /hesapla/hesap.php?hesap=9

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | 9 x 14 cm | 9 x 14 cm | 0.6 |
| 2 | 10 x 15 cm | 10 x 15 cm | 0.7 |
| 3 | 10 x 21 cm | 10 x 21 cm | 0.85 |
| 4 | 14.8 x 21 cm (A5) | 14.8 x 21 cm | 1.0 (baseline) |
| 5 | 21 x 29.7 cm (A4) | 21 x 29.7 cm | 1.6 |

### Quantity Options (Adet)
Range: 250 - 100,000 units

### Leaf Count (Yaprak Sayısı)
Range: 25 - 200 leaves

---

## Paper Options (Kâğıt)

### Paper Type (Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | 1.Hamur | 1.0 (baseline) |
| 2 | 2.Hamur | 1.05 |
| 3 | 3.Hamur | 1.10 |

### Paper Grammage (Kâğıt Gramaj)
| Value | Label | Unit Price (TL/sheet) |
|-------|-------|----------------------|
| 60 | 60 gr. | 0.022 |
| 70 | 70 gr. | 0.025 |
| 80 | 80 gr. | 0.028 |

---

## Example Calculation

### Input Parameters (Typical Notepad Order)
```
ebat = 4 (A5: 14.8 x 21 cm)
adet = 500 (quantity)
yapraksayisi = 50 (50 leaves)
kagitcinsi = 1 (1.Hamur)
kagitgramaj = 70 (70 gr.)
```

### Step-by-Step Calculation

#### Step 1: Calculate Paper Cost (Kâğıt Tutarı)

**Formula:** `quantity × leaf_count × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 500 units
- Leaf count: 50 leaves per unit
- Grammage unit price for 70gr: 0.025 TL/sheet
- Paper type multiplier for 1.Hamur: 1.0
- Size multiplier for A5: 1.0

```
paper_cost = 500 × 50 × 0.025 × 1.0 × 1.0
paper_cost = 25,000 × 0.025
paper_cost = 625 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × leaf_count × base_print_price × size_multiplier`

**Calculation:**
- Base print price per leaf: 0.015 TL
- Size multiplier for A5: 1.0

```
print_cost = 500 × 50 × 0.015 × 1.0
print_cost = 25,000 × 0.015
print_cost = 375 TL
```

---

#### Step 3: Calculate Binding Cost (Zımbalama Tutarı)

**Formula:** `quantity × binding_unit_price`

**Calculation:**
- Binding unit price: 1.50 TL/unit

```
binding_cost = 500 × 1.50
binding_cost = 750 TL
```

---

#### Step 4: Calculate Subtotal (Nakit Tutarı)

**Formula:** `paper_cost + print_cost + binding_cost`

```
subtotal = 625 + 375 + 750
subtotal = 1,750 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kâğıt Tutarı | 625.00 | Paper cost |
| Baskı Tutarı | 375.00 | Print cost |
| Zımbalama Tutarı | 750.00 | Binding cost |
| **Subtotal (Nakit)** | **1,750.00** | Before VAT |

---

## Implementation Notes

Notepad pricing is based on:
- Paper cost per leaf
- Print cost per leaf
- Binding cost per notepad

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
