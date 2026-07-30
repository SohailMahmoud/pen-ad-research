# Matbaafix Pricing Calculation Steps - Kapı Kolu Askısı (Hesap ID: 21)

## Product Overview

**Product Name:** Kapı Kolu Askısı (Door Hanger)
**Hesap ID:** 21
**URL:** kapi-kolu-askisi-baski-fiyatlari
**Category:** Single Sheet Products
**Endpoint:** /hesapla/hesap.php?hesap=21

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | Standart | 12 x 30 cm | 1.0 (baseline) |
| 2 | Büyük | 15 x 35 cm | 1.3 |
| 3 | Küçük | 10 x 25 cm | 0.8 |

### Quantity Options (Adet)
Range: 250 - 50,000 units

---

## Paper Options (Kâğıt)

### Paper Type (Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | 1.Hamur | 1.0 (baseline) |
| 2 | Parlak Kuşe | 1.2 |
| 3 | Mat Kuşe | 1.15 |

### Paper Grammage (Kâğıt Gramaj)
| Value | Label | Unit Price (TL/sheet) | Multiplier |
|-------|-------|----------------------|------------|
| 115 | 115 gr. | 0.50 | 1.0 (baseline) |
| 135 | 135 gr. | 0.58 | 1.15 |
| 150 | 150 gr. | 0.65 | 1.25 |
| 170 | 170 gr. | 0.75 | 1.4 |

---

## Example Calculation

### Input Parameters (Typical Door Hanger Order)
```
ebat = 1 (Standart: 12 x 30 cm)
adet = 1000 (quantity)
kagitcinsi = 2 (Parlak Kuşe)
kagitgramaj = 135 (135 gr.)
```

### Step-by-Step Calculation

#### Step 1: Calculate Paper Cost (Kâğıt Tutarı)

**Formula:** `quantity × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 1000 units
- Grammage unit price for 135gr: 0.58 TL/sheet
- Paper type multiplier for Parlak Kuşe: 1.2
- Size multiplier for Standart: 1.0

```
paper_cost = 1000 × 0.58 × 1.2 × 1.0
paper_cost = 696 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × size_multiplier × (1 - quantity_discount) × paper_type_premium`

**Calculation:**
- Base print price per sheet: 0.55 TL
- Size multiplier for Standart: 1.0
- Quantity discount for 1000 units: 5%
- Coated paper premium: 1.34

```
print_cost = 1000 × 0.55 × 1.0 × 0.95 × 1.34
print_cost = 1000 × 0.70065
print_cost = 700.65 TL ≈ 701 TL
```

---

#### Step 3: Calculate Die Cutting Cost (Kalıp Kesim Tutarı)

**Formula:** `quantity × die_cut_unit_price`

**Calculation:**
- Quantity: 1000 units
- Die cutting unit price: 0.30 TL/unit

```
die_cut_cost = 1000 × 0.30
die_cut_cost = 300 TL
```

---

#### Step 4: Calculate Subtotal (Nakit Tutarı)

**Formula:** `paper_cost + print_cost + die_cut_cost`

```
subtotal = 696 + 701 + 300
subtotal = 1,697 TL
```

---

#### Step 5: Calculate Credit Card Price (K.Kartı Tutarı)

**Formula:** `cash_price × 1.10`

```
credit_card_price = 1,697 × 1.10
credit_card_price = 1,866.70 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kâğıt Tutarı | 696.00 | Paper cost |
| Baskı Tutarı | 701.00 | Print cost |
| Kalıp Kesim Tutarı | 300.00 | Die cutting cost |
| **Subtotal (Nakit)** | **1,697.00** | Before VAT |
| **Credit Card Markup** | **169.70** | 10% of subtotal |
| **Subtotal (K.Kartı)** | **1,866.70** | Before VAT |

---

## Implementation Notes

Door hangers require die cutting to create the door handle hole. The pricing includes:
- Paper cost based on grammage and type
- Print cost with coated paper premium
- Die cutting cost for the handle hole

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
