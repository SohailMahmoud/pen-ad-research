# Matbaafix Pricing Calculation Steps - Kitap (Hesap ID: 14)

## Product Overview

**Product Name:** Kitap (Book)
**Hesap ID:** 14
**URL:** kitap-baski-fiyatlari
**Category:** Multi-Page Products (Cover + Inner Pages)
**Endpoint:** /hesapla/hesap.php?hesap=14

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | 13.5 x 19.5 cm | 13.5 x 19.5 cm | 0.7 |
| 2 | 15 x 21 cm (A5) | 15 x 21 cm | 0.75 |
| 3 | 17 x 24 cm | 17 x 24 cm | 0.85 |
| 4 | 19.5 x 27 cm | 19.5 x 27 cm | 0.95 |
| 5 | 21 x 29.7 cm (A4) | 21 x 29.7 cm | 1.0 (baseline) |

### Quantity Options (Adet)
Range: 250 - 50,000 units

---

## Cover Options (Kapak)

### Cover Type (Kapak)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok | 0.00 |
| 1 | Klasik Kapak | 3.50 |
| 2 | Cilalı Kapak | 5.00 |

### Cover Paper (Kapak Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Amerikan Bristol | 1.0 (baseline) |
| 2 | Parlak Kuşe | 1.15 |
| 3 | Mat Kuşe | 1.12 |

### Cover Grammage (Kapak Gramaj)
| Value | Label | Unit Price (TL/sheet) |
|-------|-------|----------------------|
| 250 | 250 gr. | 1.28 |
| 300 | 300 gr. | 1.52 |
| 350 | 350 gr. | 1.75 |

---

## Inner Page Options (İç Sayfa)

### Page Count (İç Sayfa Adet)
Range: 32 - 400 pages (increments of 16)

### Inner Paper Type (İç Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | 1.Hamur | 1.0 (baseline) |
| 2 | 2.Hamur | 1.05 |

### Inner Grammage (İç Gramaj)
| Value | Label | Multiplier |
|-------|-------|------------|
| 70 | 70 gr. | 0.9 |
| 80 | 80 gr. | 1.0 (baseline) |

---

## Binding Options (Cilt)

### Binding Type (Cilt Tipi)
| Value | Label | Unit Price (TL/unit) |
|-------|-------|---------------------|
| 1 | Tel Dikişli | 4.00 |
| 2 | Amerikan Cilt | 8.50 |
| 3 | Hardover Ciltlı | 15.00 |

---

## Example Calculation

### Input Parameters (Typical Book Order)
```
ebat = 5 (A4: 21 x 29.7 cm)
adet = 500 (quantity)
kapak = 1 (Klasik Kapak)
kapakkagitcinsi = 1 (Amerikan Bristol)
kapakgramaj = 300 (300 gr.)
icsayfaadet = 96 (96 pages)
icsayfacinsi = 1 (1.Hamur)
icsayfagramaji = 80 (80 gr.)
cilttipi = 2 (Amerikan Cilt)
```

### Step-by-Step Calculation

#### Step 1: Calculate Cover Paper Cost (Kapak Kâğıt Tutarı)

**Formula:** `quantity × 4 × cover_grammage_price × cover_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 500 units
- Sheets per unit: 4
- Cover grammage price for 300gr: 1.52 TL/sheet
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
- Base cover print price: 0.60 TL/side

```
cover_print_cost = 500 × 0.60 × 4
cover_print_cost = 500 × 2.40
cover_print_cost = 1,200 TL
```

---

#### Step 3: Calculate Inner Paper Cost (İç Kâğıt Tutarı)

**Formula:** `quantity × page_count × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Page count: 96 pages
- Grammage unit price for 80gr: 0.045 TL/page
- Paper type multiplier: 1.0
- Size multiplier: 1.0

```
inner_paper_cost = 500 × 96 × 0.045 × 1.0 × 1.0
inner_paper_cost = 48,000 × 0.045
inner_paper_cost = 2,160 TL
```

---

#### Step 4: Calculate Inner Print Cost (İç Baskı Tutarı)

**Formula:** `quantity × page_count × base_print_price × size_multiplier`

**Calculation:**
- Base print price per page: 0.050 TL

```
inner_print_cost = 500 × 96 × 0.050 × 1.0
inner_print_cost = 48,000 × 0.050
inner_print_cost = 2,400 TL
```

---

#### Step 5: Calculate Binding Cost (Cilt Tutarı)

**Formula:** `quantity × binding_unit_price`

**Calculation:**
- Binding unit price for Amerikan Cilt: 8.50 TL/unit

```
binding_cost = 500 × 8.50
binding_cost = 4,250 TL
```

---

#### Step 6: Calculate Subtotal (Nakit Tutarı)

**Formula:** `cover_paper + cover_print + inner_paper + inner_print + binding`

```
subtotal = 3,040 + 1,200 + 2,160 + 2,400 + 4,250
subtotal = 13,050 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kapak Kâğıt Tutarı | 3,040.00 | Cover paper cost |
| Kapak Baskı Tutarı | 1,200.00 | Cover print cost |
| İç Kâğıt Tutarı | 2,160.00 | Inner paper cost |
| İç Baskı Tutarı | 2,400.00 | Inner print cost |
| Cilt Tutarı | 4,250.00 | Binding cost |
| **Subtotal (Nakit)** | **13,050.00** | Before VAT |

---

## Implementation Notes

Book pricing includes:
- Cover paper and print costs (4 sides)
- Inner paper and print costs per page
- Binding cost varies significantly by type:
  - Tel Dikişli (Saddle Stitch): 4.00 TL
  - Amerikan Cilt (Perfect Bound): 8.50 TL
  - Hardcover Ciltlı: 15.00 TL

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
