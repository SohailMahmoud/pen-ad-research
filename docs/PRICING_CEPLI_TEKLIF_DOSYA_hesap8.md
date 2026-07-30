# Matbaafix Pricing Calculation Steps - Cepli Teklif Dosya (Hesap ID: 8)

## Product Overview

**Product Name:** Cepli Teklif Dosya (Pocket Proposal Folder)
**Hesap ID:** 8
**URL:** cepli-teklif-dosya-baski-fiyatlari
**Category:** Specialty Products
**Endpoint:** /hesapla/hesap.php?hesap=8

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Multiplier |
|-------|-------|-------------|------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | A4 | 22 x 31 cm | 1.0 (baseline) |

### Quantity Options (Adet)
Range: 250 - 50,000 units

---

## Paper Options (Kâğıt)

### Paper Grammage (Kâğıt Gramaj)
| Value | Label | Unit Price (TL/sheet) |
|-------|-------|----------------------|
| 250 | 250 gr. | 1.28 |
| 300 | 300 gr. | 1.52 |
| 350 | 350 gr. | 1.75 |

### Paper Type (Kâğıt Cinsi)
| Value | Label | Multiplier |
|-------|-------|------------|
| 1 | Amerikan Bristol | 1.0 (baseline) |
| 2 | Parlak Kuşe | 1.15 |
| 3 | Mat Kuşe | 1.12 |

---

## Pocket Options (Cep)

### Pocket Type (Cep Çeşidi)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 1 | Tek Cep (Single Pocket) | 1.50 |
| 2 | Çift Cep (Double Pocket) | 2.50 |
| 3 | Cepsiz (No Pocket) | 0.00 |

---

## Special Finishing Options

### Embossing (Gofre)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Var (Yes) | 0.80 |

### Foil Stamping (Varak Yaldız)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Altın (Gold) | 0.60 |
| 2 | Gümüş (Silver) | 0.55 |

### Special Cutting (Özel Kesim)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Var (Yes) | 0.40 |

---

## Wire Binding (Tel)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Var (Yes) | 0.50 |

---

## Example Calculation

### Input Parameters (Typical Proposal Folder Order)
```
ebat = 1 (A4: 22 x 31 cm)
adet = 500 (quantity)
kagitgramaj = 300 (300 gr.)
kagitcinsi = 1 (Amerikan Bristol)
cepcesidi = 2 (Çift Cep)
gofre = 1 (Var)
varakyaldiz = 1 (Altın)
ozelkesim = 0 (Yok)
tel = 0 (Yok)
```

### Step-by-Step Calculation

#### Step 1: Calculate Paper Cost (Kâğıt Tutarı)

**Formula:** `quantity × 4 × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Quantity: 500 units
- Sheets per unit: 4 (cover + 2 flaps + back)
- Grammage unit price for 300gr: 1.52 TL/sheet
- Paper type multiplier for Amerikan Bristol: 1.0
- Size multiplier for A4: 1.0

```
paper_cost = 500 × 4 × 1.52 × 1.0 × 1.0
paper_cost = 2000 × 1.52
paper_cost = 3,040 TL
```

---

#### Step 2: Calculate Print Cost (Baskı Tutarı)

**Formula:** `quantity × base_print_price × 4`

**Calculation:**
- Base print price per side: 0.50 TL

```
print_cost = 500 × 0.50 × 4
print_cost = 500 × 2.00
print_cost = 1,000 TL
```

---

#### Step 3: Calculate Pocket Cost (Cep Tutarı)

**Formula:** `quantity × pocket_unit_price`

**Calculation:**
- Pocket unit price for Çift Cep: 2.50 TL/unit

```
pocket_cost = 500 × 2.50
pocket_cost = 1,250 TL
```

---

#### Step 4: Calculate Embossing Cost (Gofre Tutarı)

**Formula:** `quantity × embossing_unit_price`

**Calculation:**
- Embossing unit price: 0.80 TL/unit

```
embossing_cost = 500 × 0.80
embossing_cost = 400 TL
```

---

#### Step 5: Calculate Foil Stamping Cost (Varak Yaldız Tutarı)

**Formula:** `quantity × foil_unit_price`

**Calculation:**
- Foil unit price for Altın: 0.60 TL/unit

```
foil_cost = 500 × 0.60
foil_cost = 300 TL
```

---

#### Step 6: Calculate Subtotal (Nakit Tutarı)

**Formula:** `paper_cost + print_cost + pocket_cost + embossing_cost + foil_cost`

```
subtotal = 3,040 + 1,000 + 1,250 + 400 + 300
subtotal = 5,990 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| Kâğıt Tutarı | 3,040.00 | Paper cost (300gr Bristol) |
| Baskı Tutarı | 1,000.00 | Print cost |
| Cep Tutarı | 1,250.00 | Double pocket cost |
| Gofre Tutarı | 400.00 | Embossing cost |
| Varak Yaldız Tutarı | 300.00 | Gold foil stamping |
| **Subtotal (Nakit)** | **5,990.00** | Before VAT |

---

## Pricing Formulas Reference

### Pocket Type Costs
| Type | Unit Price (TL) |
|------|----------------|
| Cepsiz | 0.00 |
| Tek Cep | 1.50 |
| Çift Cep | 2.50 |

### Foil Stamping Costs
| Type | Unit Price (TL) |
|------|----------------|
| Yok | 0.00 |
| Gümüş | 0.55 |
| Altın | 0.60 |

---

## Implementation Notes

Proposal folder pricing includes:
- Heavy paper stock (250-350gr)
- Pocket assembly cost
- Optional embossing and foil stamping
- Optional wire binding

**Date:** 2026-07-21
**Status:** ⚠️ Needs API validation
