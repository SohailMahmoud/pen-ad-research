# Matbaafix Pricing Calculation Steps - Spiralli Defter (Hesap ID: 27)

## Product Overview

**Product Name:** Spiralli Defter (Spiral Notebook)
**Hesap ID:** 27
**URL:** spiralli-defter-baski-fiyatlari
**Category:** Notepad Products (with Spiral Binding)
**Endpoint:** /hesapla/hesap.php?hesap=27

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | A5 | 14.8 x 21 cm | 0.7 |
| 2 | A4 | 21 x 29.7 cm | 1.0 (baseline) |
| 3 | B5 | 17.6 x 25 cm | 0.85 |

### Quantity Options (Adet)
Range: 250 - 50,000 units

### Leaf Count (Yaprak Sayısı)
Range: 40 - 200 leaves

---

## Cover Options (Kapak)

### Cover Type (Kapak)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (No Cover) | 0.00 |
| 1 | Karton Kapak | 1.50 |
| 2 | Şeffaf Kapak | 2.00 |

### Cover Paper (Kapak Kâğıt)
| Value | Label | Unit Price (TL/sheet) |
|-------|-------|----------------------|
| 250 | 250 gr. | 1.28 |
| 300 | 300 gr. | 1.52 |

---

## Inner Paper Options (İç Kâğıt)

### Paper Type (Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | 1.Hamur | 1.0 (baseline) |
| 2 | 2.Hamur | 1.05 |

### Paper Grammage (Kâğıt Gramaj)
| Value | Label | Unit Price (TL/sheet) |
|-------|-------|----------------------|
| 60 | 60 gr. | 0.022 |
| 70 | 70 gr. | 0.025 |
| 80 | 80 gr. | 0.028 |

---

## Spiral Options

### Spiral Color (Spiral Rengi)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 1 | Siyah (Black) | 1.20 |
| 2 | Beyaz (White) | 1.30 |
| 3 | Gümüş (Silver) | 1.50 |
| 4 | Altın (Gold) | 1.80 |

---

## Example Calculation

### Input Parameters (Typical Spiral Notebook Order)
```
ebat = 2 (A4: 21 x 29.7 cm)
adet = 500 (quantity)
yapraksayisi = 80 (80 leaves)
kapak = 1 (Karton Kapak)
kapakkagit = 250 (250 gr.)
kagitcinsi = 1 (1.Hamur)
kagitgramaj = 70 (70 gr.)
spiralrenk = 1 (Siyah)
```

### Step-by-Step Calculation

#### Step 1: Calculate Cover Cost (Kapak Tutarı)

**Formula:** `quantity × (cover_type_cost + cover_paper_cost) × 2`

**Calculation:**
- Cover type cost for Karton Kapak: 1.50 TL/unit
- Cover paper cost for 250gr: 1.28 TL/sheet
- Two covers per notebook (front + back)

```
cover_cost = 500 × (1.50 + 1.28) × 2
cover_cost = 500 × 2.78 × 2
cover_cost = 500 × 5.56
cover_cost = 2,780 TL
```

---

#### Step 2: Calculate Inner Paper Cost (İç Kâğıt Tutarı)

**Formula:** `quantity × leaf_count × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Leaf count: 80 leaves
- Grammage unit price for 70gr: 0.025 TL/sheet
- Paper type multiplier for 1.Hamur: 1.0
- Size multiplier for A4: 1.0

```
inner_paper_cost = 500 × 80 × 0.025 × 1.0 × 1.0
inner_paper_cost = 40,000 × 0.025
inner_paper_cost = 1,000 TL
```

---

#### Step 3: Calculate Inner Print Cost (İç Baskı Tutarı)

**Formula:** `quantity × leaf_count × base_print_price`

**Calculation:**
- Base print price per leaf: 0.015 TL

```
inner_print_cost = 500 × 80 × 0.015
inner_print_cost = 40,000 × 0.015
inner_print_cost = 600 TL
```

---

#### Step 4: Calculate Spiral Cost (Spiral Tutarı)

**Formula:** `quantity × spiral_unit_price`

**Calculation:**
- Spiral unit price for Siyah: 1.20 TL/unit

```
spiral_cost = 500 × 1.20
spiral_cost = 600 TL
```

---

#### Step 5: Calculate Subtotal (Nakit Tutarı)

**Formula:** `cover_cost + inner_paper_cost + inner_print_cost + spiral_cost`

```
subtotal = 2,780 + 1,000 + 600 + 600
subtotal = 4,980 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kapak Tutarı | 2,780.00 | Cover cost (front + back) |
| İç Kâğıt Tutarı | 1,000.00 | Inner paper cost |
| İç Baskı Tutarı | 600.00 | Inner print cost |
| Spiral Tutarı | 600.00 | Spiral binding cost |
| **Subtotal (Nakit)** | **4,980.00** | Before VAT |

---

## Implementation Notes

Spiral notebook pricing includes:
- Cover cost (type + paper, front and back)
- Inner paper and print costs per leaf
- Spiral wire binding cost (varies by color/finish)

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
