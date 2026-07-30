# Matbaafix Pricing Calculation Steps - Kapaklı Bloknot (Hesap ID: 10)

## Product Overview

**Product Name:** Kapaklı Bloknot (Covered Notepad)
**Hesap ID:** 10
**URL:** kapakli-bloknot-baski-fiyatlari
**Category:** Notepad Products (with Cover)
**Endpoint:** /hesapla/hesap.php?hesap=10

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | A5 | 14.8 x 21 cm | 0.7 |
| 2 | A4 | 21 x 29.7 cm | 1.0 (baseline) |

### Quantity Options (Adet)
Range: 250 - 50,000 units

### Leaf Count (Yaprak Sayısı)
Range: 25 - 200 leaves

---

## Cover Options (Kapak)

### Cover Type (Kapak)
| Value | Label | Unit Price (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (No Cover) | 0.00 |
| 1 | Standart Kapak | 2.50 |
| 2 | Premium Kapak | 4.00 |

### Cover Paper (Kapak Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Amerikan Bristol | 1.0 |
| 2 | Parlak Kuşe | 1.2 |
| 3 | Mat Kuşe | 1.15 |

### Cover Grammage (Kapak Gramaj)
| Value | Label | Unit Price (TL/sheet) |
|-------|-------|----------------------|
| 250 | 250 gr. | 1.28 |
| 300 | 300 gr. | 1.52 |
| 350 | 350 gr. | 1.75 |

---

## Inner Paper Options (İç Kâğıt)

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

### Input Parameters (Typical Covered Notepad Order)
```
ebat = 2 (A4: 21 x 29.7 cm)
adet = 500 (quantity)
yapraksayisi = 100 (100 leaves)
kapak = 1 (Standart Kapak)
kapakkagitcinsi = 1 (Amerikan Bristol)
kapakgramaj = 300 (300 gr.)
kagitcinsi = 1 (1.Hamur)
kagitgramaj = 70 (70 gr.)
```

### Step-by-Step Calculation

#### Step 1: Calculate Cover Paper Cost (Kapak Kâğıt Tutarı)

**Formula:** `quantity × 4 × cover_grammage_price × cover_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 500 units
- Covers per unit: 4 (front, back, inside front, inside back)
- Cover grammage price for 300gr: 1.52 TL/sheet
- Cover type multiplier for Amerikan Bristol: 1.0
- Size multiplier for A4: 1.0

```
cover_paper_cost = 500 × 4 × 1.52 × 1.0 × 1.0
cover_paper_cost = 2000 × 1.52
cover_paper_cost = 3,040 TL
```

---

#### Step 2: Calculate Cover Print Cost (Kapak Baskı Tutarı)

**Formula:** `quantity × base_cover_print_price × 4`

**Calculation:**
- Base cover print price: 0.40 TL/side

```
cover_print_cost = 500 × 0.40 × 4
cover_print_cost = 500 × 1.60
cover_print_cost = 800 TL
```

---

#### Step 3: Calculate Inner Paper Cost (İç Kâğıt Tutarı)

**Formula:** `quantity × leaf_count × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Leaf count: 100 leaves per unit
- Grammage unit price for 70gr: 0.025 TL/sheet
- Paper type multiplier for 1.Hamur: 1.0
- Size multiplier for A4: 1.0

```
inner_paper_cost = 500 × 100 × 0.025 × 1.0 × 1.0
inner_paper_cost = 50,000 × 0.025
inner_paper_cost = 1,250 TL
```

---

#### Step 4: Calculate Inner Print Cost (İç Baskı Tutarı)

**Formula:** `quantity × leaf_count × base_print_price`

**Calculation:**
- Base print price per leaf: 0.015 TL

```
inner_print_cost = 500 × 100 × 0.015
inner_print_cost = 50,000 × 0.015
inner_print_cost = 750 TL
```

---

#### Step 5: Calculate Binding Cost (Cilt Tutarı)

**Formula:** `quantity × binding_unit_price`

**Calculation:**
- Binding unit price for covered notepad: 3.50 TL/unit

```
binding_cost = 500 × 3.50
binding_cost = 1,750 TL
```

---

#### Step 6: Calculate Subtotal (Nakit Tutarı)

**Formula:** `cover_paper + cover_print + inner_paper + inner_print + binding`

```
subtotal = 3,040 + 800 + 1,250 + 750 + 1,750
subtotal = 7,590 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kapak Kâğıt Tutarı | 3,040.00 | Cover paper cost |
| Kapak Baskı Tutarı | 800.00 | Cover print cost |
| İç Kâğıt Tutarı | 1,250.00 | Inner paper cost |
| İç Baskı Tutarı | 750.00 | Inner print cost |
| Cilt Tutarı | 1,750.00 | Binding cost |
| **Subtotal (Nakit)** | **7,590.00** | Before VAT |

---

## Implementation Notes

Covered notepad pricing includes:
- Cover paper and print costs (4 sides)
- Inner paper and print costs per leaf
- Binding cost (spiral wire + assembly)

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
