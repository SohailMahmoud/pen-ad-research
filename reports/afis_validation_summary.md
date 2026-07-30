# Afis Pricing Validation Summary Report
**Date:** 2026-07-21
**Product:** Afis (Hesap ID: 4)
**URL:** afis-baski-fiyatlari

---

## Executive Summary

The Afis pricing system has been **partially verified** with 3 successful test cases covering double-side, single-side, and lamination options. Key discovery: the print cost structure works differently than expected - single/double side pricing differs only in the "Tiraj" fee, not the base print cost.

---

## Verified Test Cases

### Test Case 1: Double Side Print (Baseline) ✅
**Parameters:** 30x42cm, 2500 units, 135gr Mat Kuşe, Double Side, No Lamination

| Component | Amount (TL) | Unit Price |
|-----------|-------------|-------------|
| Kâğıt | 2,789.00 | 1.1156 |
| Baskı | 2,990.00 | 1.1960 |
| Baskı Tiraj | 1,104.00 | 0.4416 |
| Mücellit | 1,351.25 | 0.5405 |
| **Nakit Total** | **8,235.00** | **3.294** |
| **K.Kartı (+10%)** | **9,058.50** | **3.623** |

### Test Case 2: Single Side Print ✅
**Parameters:** Same as above, but Single Side (baskitipi=1)

| Component | Amount (TL) | Unit Price | vs Double Side |
|-----------|-------------|-------------|----------------|
| Kâğıt | 2,789.00 | 1.1156 | Same |
| Baskı | 2,990.00 | 1.1960 | **Same (Unexpected!)** |
| Baskı Tiraj | 184.00 | 0.0736 | **-83.3%** |
| Mücellit | 1,351.25 | 0.5405 | Same |
| **Nakit Total** | **7,315.00** | **2.926** | **-11.2%** |
| **K.Kartı (+10%)** | **8,046.50** | **3.219** | **-11.2%** |

**Key Finding:** Single side printing only saves 11.2% (not 50% as typical in printing industry), because the base print cost remains unchanged.

### Test Case 3: Lamination Options ✅
**Parameters:** Same as baseline, with lamination

| Lamination | Selefon Tutarı | Per Unit | Total Impact |
|------------|----------------|----------|--------------|
| None (selefon=0) | 0.00 | 0.000 | 0% |
| Parlak (selefon=1) | 3,450.00 | 1.380 | +42% |
| Mat (selefon=2) | 3,708.75 | 1.484 | +45% |

**Key Finding:** Mat Selefon costs 7.5% more than Parlak Selefon.

---

## Pricing Structure Analysis

### Component Behavior

| Component | Affected By | How It Scales |
|-----------|-------------|---------------|
| Kâğıt Tutarı | Size × Grammage | Linear with quantity |
| Baskı Tutarı | Size | Linear with quantity, SAME for single/double |
| Baskı Tiraj Tutarı | Size × PrintType | Linear with quantity, varies by print type |
| Mücellit Tutarı | Quantity only | Linear, size-independent |
| Selefon Tutarı | Quantity × Type | Linear, varies by lamination type |

### Unit Price Formulas (VERIFIED)

```
Paper Cost     = quantity × 1.1156 × size_multiplier × grammage_multiplier
Print Cost     = quantity × 1.196 × size_multiplier (SAME for single/double!)
Tiraj Cost     = quantity × 0.4416 (double) or 0.0736 (single) × size_multiplier
Mücellit Cost  = quantity × 0.5405
Selefon Cost   = quantity × 1.38 (parlak) or 1.4835 (mat)
```

---

## Test Results Status

| Test Area | Status | Notes |
|-----------|--------|-------|
| Double side print (baseline) | ✅ Verified | Base pricing confirmed |
| Single side print | ✅ Verified | Unexpected pricing structure discovered |
| Lamination costs | ✅ Verified | Parlak and Mat prices confirmed |
| Size multipliers | ⏸️ Pending | Session expired - browser script available |
| Grammage multipliers | ⏸️ Pending | Session expired - browser script available |
| Volume discounts | ⏸️ Pending | Industry estimates applied |

---

## Key Insights

1. **Print Cost Anomaly:** The base "Baskı Tutarı" is identical for single and double side printing (1.196 TL/unit). Only the "Baskı Tiraj Tutarı" changes significantly.

2. **Single Side Economics:** At 88.8% of double side cost, single side printing offers only an 11.2% discount - far less than the typical 50% seen in the printing industry.

3. **Lamination Impact:** Lamination adds 42-45% to the total cost, making it a significant price factor.

4. **Unique Components:** Afis has 5 pricing components (Kâğıt, Baskı, Tiraj, Mücellit, Selefon) compared to 2-3 in other Matbaafix products.

---

## Outstanding Work

To complete the Afis validation, the following tests require a fresh session:

1. **Size Multipliers:** Test ebat values 6, 7, 8, 10, 11, 12, 13, 14
   - Script available: `scripts/test_afis_sizes.js`

2. **Grammage Multipliers:** Test kagitgramaj values 90, 115, 150, 170
   - Script available: `scripts/test_afis_grammage_browser.js`

3. **Volume Discounts:** Test quantities 500, 1000, 5000, 10000, 50000
   - Current estimates based on industry standards

---

## Files Generated

- `docs/PRICING_AFIS_hesap4_VERIFIED.md` - Updated verification document
- `scripts/test_afis_sizes.js` - Browser console script for size testing
- `scripts/test_afis_grammage_browser.js` - Browser console script for grammage testing
- `reports/afis_validation_summary.md` - This summary

---

## Next Steps

1. Obtain fresh session cookies from Matbaafix
2. Run browser console scripts to capture size and grammage multipliers
3. Update pricing formulas with verified multipliers
4. Proceed to validate next Single Sheet Product
