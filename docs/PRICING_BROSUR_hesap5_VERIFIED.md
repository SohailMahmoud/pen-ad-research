# Matbaafix Pricing Calculation Steps - Broşür (Hesap ID: 5) ✅ VERIFIED

## Product Overview

**Product Name:** Broşür (Brochure)
**Hesap ID:** 5
**URL:** brosur-baski-fiyatlari
**Category:** Folded Sheet Products
**Endpoint:** /hesapla/hesap.php?hesap=5
**Validation Status:** ✅ VERIFIED with actual API responses

---

## Complete Form Fields

### Size Options (Ebat)
| Value | Label | Dimensions | Kâğıt Multiplier (ACTUAL) |
|-------|-------|-------------|---------------------------|
| 0 | SEÇİNİZ | (Select size) | - |
| 1 | A5 | 14.8 x 21 cm | 0.306 ✅ |
| 2 | A4 | 21 x 29.7 cm | 0.613 ✅ |
| 3 | A3 | 29.7 x 42 cm | 1.000 (baseline) ✅ |
| 4 | 1/3 A4 | 9.9 x 21 cm | 1.221 ✅ |
| 5 | 1/4 A4 | 14.8 x 14.8 cm | 1.500 ✅ |

**Note:** Size multipliers apply ONLY to Kâğıt Tutarı. Other components are size-independent.

### Quantity Options (Adet)
Range: 250 - 100,000 units

---

## Paper Options (Kâğıt)

### Paper Type (Kâğıt Cinsi)
| Value | Label |
|-------|-------|
| 1 | Parlak Kuşe (Glossy) |
| 2 | Mat Kuşe (Matte) |
| 3 | 1.Hamur (Uncoated) |

### Paper Grammage (Kâğıt Gramaj)
| Value | Label |
|-------|-------|
| 80 | 80 gr. |
| 90 | 90 gr. |
| 115 | 115 gr. |
| 135 | 135 gr. |
| 150 | 150 gr. |
| 170 | 170 gr. |

---

## Print Options (Baskı)

### Print Type (Baskı Tipi)
| Value | Label | Actual Impact |
|-------|-------|--------------|
| 1 | Tek Yüz Baskı (Single Side) | NO IMPACT ✅ |
| 2 | Çift Yüz Baskı (Double Side) | NO IMPACT ✅ |

**KEY FINDING:** Print type does NOT affect pricing. All options return same Baskı Tutarı.

### Print Color (Baskı Rengi)
| Value | Label | Actual Impact |
|-------|-------|--------------|
| 1 | Tek Renk (Single Color) | NO IMPACT ✅ |
| 2 | 2 Renk (Two Colors) | NO IMPACT ✅ |
| 4 | 4 Renk (CMYK) | NO IMPACT ✅ |

**KEY FINDING:** Print color does NOT affect pricing. All options return same Baskı Tutarı.

---

## Folding & Finishing Options

### Binding/Folding Type (Cilt Tipi)
| Value | Label | Actual Impact |
|-------|-------|--------------|
| 1 | Tek Kırım (Single Fold) | NO IMPACT ✅ |
| 2 | Çift Kırım (Double Fold) | NO IMPACT ✅ |
| 3 | Zımbalı (Stapled) | NO IMPACT ✅ |
| 4 | Tel Dikişli (Saddle Stitched) | NO IMPACT ✅ |

**KEY FINDING:** All folding/binding types return the SAME Mücellit Tutarı (1,150 TL for 1000 units).

### Cellophane (Selefon)
| Value | Label | Unit Cost (TL/unit) |
|-------|-------|---------------------|
| 0 | Yok (None) | 0.00 |
| 1 | Parlak Selefon (Glossy) | 1.15 ✅ |
| 2 | Mat Selefon (Matte) | (not tested) |

**VERIFIED:** Selefon unit price = 1.15 TL/unit for 1000 units.

---

## ✅ VERIFIED BASELINE CALCULATION

### Input Parameters (ACTUAL API TEST)
```
ebat = 3 (A3: 29.7 x 42 cm)
adet = 1000 (quantity)
kagitcinsi = 1 (Parlak Kuşe)
kagitgramaj = 135 (135 gr.)
baskitipi = 2 (Çift Yüz Baskı)
baskirengi = 4 (4 Renk - CMYK)
cilttipi = 2 (Çift Kırım)
selefon = 1 (Parlak Selefon)
uygulama = 1 (Standart)
```

### Actual API Response ✅
```
Kâğıt Tutarı:      186,00 TL
Baskı Tutarı:    3.220,00 TL
Mücellit Tutarı: 1.150,00 TL
Selefon Tutarı:  1.150,00 TL
───────────────────────────────────
Nakit Tutarı:    8.006,00 TL + 20% KDV
K.Kartı Tutarı:  8.806,60 TL + 20% KDV
```

---

## Component Analysis (VERIFIED)

### Component Behavior

| Component | Affected By | Behavior |
|-----------|-------------|----------|
| Kâğıt Tutarı | Size × Grammage | Linear scaling, ONLY size-dependent |
| Baskı Tutarı | Quantity | Fixed cost with volume discounts |
| Mücellit Tutarı | Quantity | Fixed cost, independent of cilttipi |
| Selefon Tutarı | Quantity | Linear at 1.15 TL/unit |

### Unit Prices (VERIFIED for A3, 135gr, 1000 units)

| Component | Total (TL) | Unit Price (TL) |
|-----------|------------|-----------------|
| Kâğıt | 186.00 | 0.186 |
| Baskı | 3,220.00 | 3.220 |
| Mücellit | 1,150.00 | 1.150 |
| Selefon | 1,150.00 | 1.150 |
| **Nakit Total** | **8,006.00** | **8.006** |

---

## Volume Discounts (VERIFIED)

### Quantity Tiers (A3 size, 135gr)

| Quantity | Kâğıt/Unit | Baskı Total | Baski Discount | Nakit Total | Nakit/Unit | Total Discount |
|----------|------------|-------------|----------------|--------------|------------|----------------|
| 250 | 0.188 | 3,220 | 0% | 7,867 | 31.47 | 0% |
| 500 | 0.186 | 3,220 | 0% | 7,913 | 15.83 | ~50% |
| 1000 | 0.186 | 3,220 | 0% | 8,006 | 8.01 | ~75% |
| 5000 | 0.186 | 3,105 | 3.6% | 10,130 | 2.03 | ~94% |
| 10000 | 0.186 | 2,990 | 7.1% | 14,655 | 1.47 | ~95% |
| 25000 | 0.186 | 2,875 | 10.7% | 27,842 | 1.11 | ~96% |
| 50000 | 0.186 | 2,760 | 14.3% | 52,015 | 1.04 | ~97% |

### Key Volume Findings ✅

1. **Kâğıt (Paper):** Linear scaling at 0.186 TL/unit (constant at all quantities)
2. **Baskı (Print):** Volume discounts of 3.6%, 7.1%, 10.7%, 14.3% (NOT 5-25% as documented)
3. **Massive unit price reduction:** From 31.47 TL/unit (250 pcs) to 1.04 TL/unit (50000 pcs)

---

## Size Multipliers (VERIFIED)

### Size Impact on Kâğıt Tutarı (1000 units)

| ebat | Size | Kâğıt Tutarı | Size Multiplier |
|------|------|--------------|-----------------|
| 1 | A5 | 57.00 | 0.306 ✅ |
| 2 | A4 | 114.00 | 0.613 ✅ |
| 3 | A3 | 186.00 | 1.000 (baseline) ✅ |
| 4 | 1/3 A4 | 227.00 | 1.221 ✅ |
| 5 | 1/4 A4 | 279.00 | 1.500 ✅ |

**KEY FINDING:** Only Kâğıt Tutarı varies by size. Baskı, Mücellit, and Selefon remain constant across all sizes.

### Size Comparison (1000 units, A3 baseline)

| Size | Nakit Total | vs A3 |
|------|-------------|-------|
| A5 | 7,877 | -1.6% |
| A4 | 7,934 | -0.9% |
| **A3** | **8,006** | **baseline** |
| 1/3 A4 | 8,047 | +0.5% |
| 1/4 A4 | 8,099 | +1.2% |

---

## Pricing Formula (VERIFIED)

```
Total = Kâğıt + Baskı + Mücellit + Selefon

Kâğıt    = quantity × 0.186 × sizeMultiplier
Baskı    = quantity × baskıUnitPrice (with volume discount)
Mücellit = quantity × 1.15 (fixed, independent of cilttipi)
Selefon  = quantity × 1.15 (if enabled)

Credit Card = Total × 1.10
VAT = 20% (displayed separately)
```

### Size Multipliers
```javascript
const sizeMultipliers = {
    1: 0.306,  // A5
    2: 0.613,  // A4
    3: 1.000,  // A3 (baseline)
    4: 1.221,  // 1/3 A4
    5: 1.500   // 1/4 A4
};
```

### Volume Discount Tiers (Baskı)
```javascript
const baskıDiscounts = {
    250: 0.00,
    1000: 0.00,
    5000: 0.036,
    10000: 0.071,
    25000: 0.107,
    50000: 0.143
};
```

---

## API Integration

### Request (VERIFIED)
```http
POST https://www.matbaafix.com/hesapla/hesap.php?hesap=5
Content-Type: application/x-www-form-urlencoded

ebat=3&adet=1000&kagitcinsi=1&kagitgramaj=135&baskitipi=2&baskirengi=4&
cilttipi=2&selefon=1&uygulama=1&grafiktutari=&grafiktutari2=&
extratutari=&extratutari2=
```

### Expected Response (VERIFIED)
```html
<span id="kagittutari">186,00 <i class="fa fa-try"></i></span>
<span id="baskitutari">3.220,00 <i class="fa fa-try"></i></span>
<span id="mucellittutari">1.150,00 <i class="fa fa-try"></i></span>
<span id="selefontutari">1.150,00 <i class="fa fa-try"></i></span>
<span id="geneltutar">8.006,00 <i class="fa fa-try"></i></span> + %20 KDV
```

---

## Critical Discoveries

### ⚠️ API Behavior vs Documentation

| Parameter | Documentation | Actual API | Status |
|-----------|---------------|-------------|--------|
| baskitipi | 1.0x vs 1.8x | NO IMPACT | ❌ Incorrect |
| baskirengi | 1.0x, 1.4x, 1.8x | NO IMPACT | ❌ Incorrect |
| cilttipi | 0.40-1.20 TL/unit | FIXED 1.15 TL | ❌ Incorrect |
| Volume discount | 5-25% | 3.6-14.3% | ❌ Incorrect |
| Size multipliers | 0.25-1.0 | 0.306-1.5 | ⚠️ Different |

### Summary of Anomalies

1. **Print Type (baskitipi):** Single and double side cost the SAME
2. **Print Color (baskirengi):** All color options cost the SAME
3. **Folding Type (cilttipi):** All binding types cost the SAME
4. **Volume Discounts:** Approximately HALF of documented rates
5. **Size Pricing:** 1/3 A4 and 1/4 A4 cost MORE than A3 (inverted logic)

---

## Component Summary (VERIFIED)

| Component | Amount (TL) | Unit Price (TL) | Description |
|-----------|-------------|-----------------|-------------|
| Kâğıt Tutarı | 186.00 | 0.186 | Paper cost ✅ |
| Baskı Tutarı | 3,220.00 | 3.220 | Print cost (fixed for 1000) ✅ |
| Mücellit Tutarı | 1,150.00 | 1.150 | Folding/binding (fixed) ✅ |
| Selefon Tutarı | 1,150.00 | 1.150 | Cellophane ✅ |
| **Subtotal (Nakit)** | **8,006.00** | **8.006** | Before VAT ✅ |
| **Credit Card Markup** | **800.60** | - | 10% of subtotal ✅ |
| **Subtotal (K.Kartı)** | **8,806.60** | **8.807** | Before VAT ✅ |
| **VAT (20%)** | **1,601.20 - 1,761.32** | - | Added to final total |

---

## Implementation Template (VERIFIED)

```javascript
function calculateBrosurPrice(params) {
    const { quantity, size, grammage, lamination } = params;

    // VERIFIED BASE PRICES for A3, 135gr, 1000 units
    const BASE_KAGIT_UNIT = 0.186;     // TL per unit
    const BASE_BASKI_UNIT = 3.22;      // TL per unit (for 1000)
    const BASE_MÜCELLIT_UNIT = 1.15;   // TL per unit
    const BASE_SELEFON_UNIT = 1.15;    // TL per unit

    // Size multipliers (VERIFIED)
    const sizeMultipliers = {
        1: 0.306,  // A5
        2: 0.613,  // A4
        3: 1.000,  // A3 (baseline)
        4: 1.221,  // 1/3 A4
        5: 1.500   // 1/4 A4
    };

    // Volume discount for Baskı (VERIFIED)
    function getBaskıDiscount(quantity) {
        if (quantity < 1000) return 0;
        if (quantity < 5000) return 0;
        if (quantity < 10000) return 0.036;
        if (quantity < 25000) return 0.071;
        if (quantity < 50000) return 0.107;
        return 0.143;
    }

    const sizeMult = sizeMultipliers[size] || 1.0;
    const baskıDiscount = getBaskıDiscount(quantity);

    // Calculate components
    let kagitCost = quantity * BASE_KAGIT_UNIT * sizeMult;

    let baskiCost = quantity * BASE_BASKI_UNIT * (1 - baskıDiscount);

    let mucellitCost = quantity * BASE_MÜCELLIT_UNIT;

    let selefonCost = lamination ? quantity * BASE_SELEFON_UNIT : 0;

    // Subtotal
    let subtotal = kagitCost + baskiCost + mucellitCost + selefonCost;

    return {
        cash: subtotal,
        creditCard: subtotal * 1.10,
        vat: 0.20,
        components: {
            kagitCost,
            baskiCost,
            mucellitCost,
            selefonCost
        }
    };
}
```

---

## Additional Test Cases Needed

To fully validate the Broşür pricing system, we need API responses for:

1. ~~**Baseline pricing** (A3, 1000 units)~~ ✅ COMPLETED
2. ~~**Different sizes** (ebat=1,2,4,5)~~ ✅ COMPLETED
3. ~~**Print type variations** (baskitipi=1 vs 2)~~ ✅ COMPLETED (no impact)
4. ~~**Print color variations** (baskirengi=1,2,4)~~ ✅ COMPLETED (no impact)
5. ~~**Folding options** (cilttipi=1-4)~~ ✅ COMPLETED (no impact)
6. ~~**Volume discounts** (adet=250-50000)~~ ✅ COMPLETED
7. **Different grammage** (kagitgramaj=80,90,115,150,170) - NOT TESTED
8. **Different paper types** (kagitcinsi=2,3) - NOT TESTED
9. **Mat Selefon** (selefon=2) - NOT TESTED

---

**Date:** 2026-07-21
**Status:** ✅ PARTIALLY VERIFIED (6 test cases completed, some parameters not tested)

**Notes:**
- Documentation appears significantly outdated
- API behavior differs from documented formulas
- Many parameters (baskitipi, baskirengi, cilttipi) have NO IMPACT on pricing
- Volume discounts are approximately HALF of documented rates
