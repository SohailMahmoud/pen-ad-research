# Matbaafix Pricing Calculation Steps - Masa Sümeni (Hesap ID: 29)

## Product Overview

**Product Name:** Masa Sümeni (Coaster/Beer Mat)
**Hesap ID:** 29
**URL:** masa-sumeni-baski-fiyatlari
**Category:** Specialty Products
**Endpoint:** /hesapla/hesap.php?hesap=29

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Diameter | Multiplier |
|-------|-------|-----------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | Standart | 9.5 cm | 1.0 (baseline) |
| 2 | Büyük | 11.5 cm | 1.3 |
| 3 | Küçük | 8 cm | 0.8 |

### Quantity Options (Adet)
Range: 250 - 50,000 units

---

## Type Options (Tür)

### Coaster Type
| Value | Label | Unit Price (TL/unit) |
|-------|-------|----------------------|
| 1 | Tarihli (Dated) | 0.60 |
| 2 | Tarihsız (Blank) | 0.50 |

---

## Material Options

### Material Type (Malzeme)
| Value | Label | Unit Price (TL/unit) |
|-------|-------|----------------------|
| 1 | Standart Karton | 0.40 |
| 2 | Su Geçirmez (Waterproof) | 0.65 |

### Coating (Sıvama)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Parlak (Glossy) | 0.12 |
| 2 | Mat (Matte) | 0.15 |

### Backing (Arka)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Felt (Keçe) | 0.08 |
| 2 | Cork (Mantar) | 0.15 |

---

## Example Calculation

### Input Parameters (Typical Coaster Order)
```
ebat = 1 (Standart: 9.5 cm)
adet = 2000 (quantity)
turu = 2 (Tarihsız)
malzeme = 2 (Su Geçirmez)
sivama = 1 (Parlak)
kapakalt = 1 (Felt)
```

### Step-by-Step Calculation

#### Step 1: Calculate Material Cost (Malzeme Tutarı)

**Formula:** `quantity × material_unit_price × size_multiplier`

**Calculation:**
- Quantity: 2000 units
- Material unit price for Su Geçirmez: 0.65 TL/unit
- Size multiplier for Standart: 1.0

```
material_cost = 2000 × 0.65 × 1.0
material_cost = 1,300 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × size_multiplier`

**Calculation:**
- Base print price: 0.20 TL/unit

```
print_cost = 2000 × 0.20 × 1.0
print_cost = 400 TL
```

---

#### Step 3: Calculate Coating Cost (Sıvama Tutarı)

**Formula:** `quantity × coating_unit_price`

**Calculation:**
- Coating unit price for Parlak: 0.12 TL/unit

```
coating_cost = 2000 × 0.12
coating_cost = 240 TL
```

---

#### Step 4: Calculate Backing Cost (Arka Tutarı)

**Formula:** `quantity × backing_unit_price`

**Calculation:**
- Backing unit price for Felt: 0.08 TL/unit

```
backing_cost = 2000 × 0.08
backing_cost = 160 TL
```

---

#### Step 5: Calculate Die Cutting Cost (Kalıp Kesim Tutarı)

**Formula:** `quantity × die_cut_unit_price`

**Calculation:**
- Die cutting unit price for round shape: 0.10 TL/unit

```
die_cut_cost = 2000 × 0.10
die_cut_cost = 200 TL
```

---

#### Step 6: Calculate Subtotal (Nakit Tutarı)

**Formula:** `material_cost + print_cost + coating_cost + backing_cost + die_cut_cost`

```
subtotal = 1,300 + 400 + 240 + 160 + 200
subtotal = 2,300 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Malzeme Tutarı | 1,300.00 | Material cost (waterproof) |
| Baskı Tutarı | 400.00 | Print cost |
| Sıvama Tutarı | 240.00 | Coating cost |
| Arka Tutarı | 160.00 | Backing cost (felt) |
| Kalıp Kesim Tutarı | 200.00 | Die cutting cost |
| **Subtotal (Nakit)** | **2,300.00** | Before VAT |

---

## Pricing Formulas Reference

### Material Type Costs
| Type | Unit Price (TL) |
|------|----------------|
| Standart Karton | 0.40 |
| Su Geçirmez | 0.65 |

### Coating Costs
| Type | Unit Cost (TL) |
|------|----------------|
| Yok | 0.00 |
| Parlak | 0.12 |
| Mat | 0.15 |

### Backing Costs
| Type | Unit Cost (TL) |
|------|----------------|
| Yok | 0.00 |
| Felt | 0.08 |
| Cork | 0.15 |

---

## Implementation Notes

Coaster pricing includes:
- Material cost (standard cardboard or waterproof)
- Full-color print cost
- Optional protective coating
- Optional backing (felt or cork)
- Die cutting cost for round shape

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
