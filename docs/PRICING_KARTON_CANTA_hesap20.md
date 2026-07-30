# Matbaafix Pricing Calculation Steps - Karton Çanta (Hesap ID: 20)

## Product Overview

**Product Name:** Karton Çanta (Paper Bag)
**Hesap ID:** 20
**URL:** karton-canta-baski-fiyatlari
**Category:** Specialty Products
**Endpoint:** /hesapla/hesap.php?hesap=20

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | Küçük | 18 x 22 cm | 0.7 |
| 2 | Orta | 22 x 30 cm | 1.0 (baseline) |
| 3 | Büyük | 30 x 40 cm | 1.5 |
| 4 | X-Büyük | 35 x 45 cm | 2.0 |

### Quantity Options (Adet)
Range: 250 - 50,000 units

---

## Paper Options (Kâğıt)

### Paper Grammage (Kâğıt Gramaj)
| Value | Label | Unit Price (TL/unit) |
|-------|-------|----------------------|
| 90 | 90 gr. | 0.80 |
| 120 | 120 gr. | 1.00 |
| 150 | 150 gr. | 1.25 |
| 200 | 200 gr. | 1.60 |

---

## Print Options (Baskı)

### Print Color 1 (Baskı Rengi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 0 | Baskısız (No Print) | 0.0 |
| 1 | Tek Renk (Single Color) | 1.0 |
| 4 | 4 Renk (CMYK) | 2.5 |

### Print Color 2 (Baskı Rengi 2)
| Value | Label | Multiplier |
|-------|-------|------------|
| 0 | Yok (None) | 0.0 |
| 1 | Tek Renk (Single Color) | 0.5 |
| 4 | 4 Renk (CMYK) | 1.5 |

### Handle Type (Kulp)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 1 | Ip Kulp (Rope Handle) | 0.50 |
| 2 | Düz Kulp (Flat Handle) | 0.30 |
| 3 | Kusuz (No Handle) | 0.00 |

---

## Example Calculation

### Input Parameters (Typical Paper Bag Order)
```
ebat = 2 (Orta: 22 x 30 cm)
adet = 1000 (quantity)
kagitgramaj = 120 (120 gr.)
baskirengi = 4 (4 Renk - CMYK)
baskirengi2 = 0 (Yok)
kulp = 1 (Ip Kulp)
```

### Step-by-Step Calculation

#### Step 1: Calculate Paper Bag Cost (Çanta Malzeme Tutarı)

**Formula:** `quantity × grammage_unit_price × size_multiplier`

**Calculation:**
- Quantity: 1000 units
- Grammage unit price for 120gr: 1.00 TL/unit
- Size multiplier for Orta: 1.0

```
bag_cost = 1000 × 1.00 × 1.0
bag_cost = 1,000 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × size_multiplier × color1_multiplier + color2_cost`

**Calculation:**
- Base print price: 0.60 TL/unit
- Color1 multiplier for 4 Renk: 2.5
- Color2: 0 (Yok)

```
print_cost = 1000 × 0.60 × 1.0 × 2.5
print_cost = 1000 × 1.50
print_cost = 1,500 TL
```

---

#### Step 3: Calculate Handle Cost (Kulp Tutarı)

**Formula:** `quantity × handle_unit_price`

**Calculation:**
- Handle unit price for Ip Kulp: 0.50 TL/unit

```
handle_cost = 1000 × 0.50
handle_cost = 500 TL
```

---

#### Step 4: Calculate Subtotal (Nakit Tutarı)

**Formula:** `bag_cost + print_cost + handle_cost`

```
subtotal = 1,000 + 1,500 + 500
subtotal = 3,000 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Çanta Malzeme Tutarı | 1,000.00 | Bag material cost |
| Baskı Tutarı | 1,500.00 | Print cost (4-color) |
| Kulp Tutarı | 500.00 | Handle cost |
| **Subtotal (Nakit)** | **3,000.00** | Before VAT |

---

## Implementation Notes

Paper bag pricing includes:
- Base bag cost based on grammage and size
- Print cost with dual color option (inside/outside printing)
- Handle cost (rope, flat, or no handle)

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
