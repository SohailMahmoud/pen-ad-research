# Matbaafix Pricing Calculation Steps - Magnet (Hesap ID: 25)

## Product Overview

**Product Name:** Magnet (Magnet)
**Hesap ID:** 25
**URL:** magnet-baski-fiyatlari
**Category:** Specialty Products
**Endpoint:** /hesapla/hesap.php?hesap=25

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | Küçük | 5 x 8 cm | 0.5 |
| 2 | Orta | 8.5 x 5.4 cm | 0.7 |
| 3 | Standart | 10 x 7 cm | 1.0 (baseline) |
| 4 | Büyük | 15 x 10 cm | 2.0 |

### Quantity Options (Adet)
Range: 250 - 50,000 units

---

## Material Options

### Magnet Type (Magnet Tipi)
| Value | Label | Unit Price (TL/unit) |
|-------|-------|----------------------|
| 1 | Standart | 0.80 |
| 2 | Premium | 1.20 |

### Coating (Sıvama)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Parlak (Glossy) | 0.15 |
| 2 | Mat (Matte) | 0.18 |

---

## Example Calculation

### Input Parameters (Typical Magnet Order)
```
ebat = 3 (Standart: 10 x 7 cm)
adet = 1000 (quantity)
magentipi = 1 (Standart)
sivama = 1 (Parlak)
```

### Step-by-Step Calculation

#### Step 1: Calculate Magnet Material Cost (Magnet Malzeme Tutarı)

**Formula:** `quantity × magnet_unit_price × size_multiplier`

**Calculation:**
- Quantity: 1000 units
- Magnet unit price: 0.80 TL/unit
- Size multiplier for Standart: 1.0

```
magnet_cost = 1000 × 0.80 × 1.0
magnet_cost = 800 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × size_multiplier`

**Calculation:**
- Base print price: 0.30 TL/unit

```
print_cost = 1000 × 0.30 × 1.0
print_cost = 300 TL
```

---

#### Step 3: Calculate Coating Cost (Sıvama Tutarı)

**Formula:** `quantity × coating_unit_price`

**Calculation:**
- Coating unit price for Parlak: 0.15 TL/unit

```
coating_cost = 1000 × 0.15
coating_cost = 150 TL
```

---

#### Step 4: Calculate Subtotal (Nakit Tutarı)

**Formula:** `magnet_cost + print_cost + coating_cost`

```
subtotal = 800 + 300 + 150
subtotal = 1,250 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Magnet Malzeme Tutarı | 800.00 | Magnet material cost |
| Baskı Tutarı | 300.00 | Print cost |
| Sıvama Tutarı | 150.00 | Coating cost |
| **Subtotal (Nakit)** | **1,250.00** | Before VAT |

---

## Implementation Notes

Magnet pricing includes:
- Base magnet material cost
- Full-color printing cost
- Optional protective coating

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
