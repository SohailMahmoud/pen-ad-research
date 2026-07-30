# Kapı Kolu Askısı Pricing Validation - Final Report

**Date:** 2026-07-21
**Product:** Kapı Kolu Askısı (Hesap ID: 21)
**Status:** ✅ VERIFIED (with significant discrepancies)

---

## Test Summary

| Test Dimension | Status | Test Cases | Key Finding |
|----------------|--------|------------|--------------|
| Baseline (Standart, 1000) | ✅ | 1 | 4,698 TL (177% higher than documented 1,697 TL!) |
| Size Multipliers | ✅ | 3 | Standart(1.0), Büyük(0.96), Küçük(0.88) |
| Paper Types | ✅ | 3 | 1.Hamur=Parlak (same), Mat=1.03x |
| Grammage | ✅ | 4 | Multipliers: 0.85, 1.0, 1.11, 1.26 |
| Volume Discounts | ✅ | 7 | 48-88% discount; Baskı Tiraj at 10000+ |

**Total Test Cases:** 18
**All Completed:** ✅

---

## Critical Discoveries

### ⚠️ Massive Pricing Discrepancy

| Metric | Documentation | Actual API | Difference |
|--------|---------------|-------------|------------|
| **Base Price** | 1,697 TL | 4,698 TL | **+177%** |
| **Component Name** | Kalıp Kesim | Mücellit | Different |
| **Büyük Multiplier** | 1.3 | 0.96 | Inverted |
| **Küçük Multiplier** | 0.8 | 0.88 | Close |

### 🔍 Detailed Component Analysis

#### Documentation vs Reality (Standart, 1000 units, 135gr)

| Component | Doc Expected | API Actual | Notes |
|-----------|--------------|------------|-------|
| Kâğıt | 696 TL | 558 TL | -20% |
| Baskı | 701 TL | 2,990 TL | +327% |
| Binding | 300 TL (Kalıp Kesim) | 1,150 TL (Mücellit) | Different component |
| **Nakit Total** | **1,697 TL** | **4,698 TL** | **+177%** |

---

## Verified Pricing Data

### Baseline (Standart, 1000 units, 135gr, Parlak Kuşe)

| Component | Amount (TL) | Unit (TL) |
|-----------|-------------|-----------|
| Kâğıt | 558 | 0.558 |
| Baskı | 2,990 | 2.990 |
| Mücellit | 1,150 | 1.150 |
| **Nakit Total** | **4,698** | **4.70** |
| **K.Kartı (+10%)** | **5,168** | **5.17** |

### Size Multipliers (Verified)

| Size | Dimensions | Multiplier | Nakit (TL) |
|------|------------|------------|------------|
| **Standart** | 12 x 30 cm | 1.00 | 4,698 |
| **Büyük** | 15 x 35 cm | 0.96 ⚠️ | 4,512 |
| **Küçük** | 10 x 25 cm | 0.88 ⚠️ | 4,140 |

**Anomalies:**
- Büyük costs LESS than Standart (inverted logic)
- Küçük has zero Kâğıt cost

### Grammage Multipliers (Verified)

| Grammage | Multiplier | Kâğıt (TL) |
|----------|------------|------------|
| 115 gr | 0.85 ✅ | 476 |
| **135 gr** | **1.00** | **558** |
| 150 gr | 1.11 ✅ | 620 |
| 170 gr | 1.26 ✅ | 703 |

### Volume Discounts (Verified)

| Quantity | Nakit/Unit | Discount |
|----------|------------|----------|
| 250 | 17.12 TL | 0% |
| 500 | 8.84 TL | 48% |
| 1,000 | 4.70 TL | 73% |
| 5,000 | 2.65 TL | 85% |
| 10,000 | 2.38 TL | 86% |
| 25,000 | 2.16 TL | 87% |
| 50,000 | 2.12 TL | 88% |

**Key Insight:** Unit price drops 88% from 250 to 50,000 units!

---

## Component Behavior

| Component | Varies With | Behavior |
|-----------|-------------|----------|
| Kâğıt | Size × Grammage | Linear scaling |
| Baskı | Quantity (tiered) | Fixed cost |
| Mücellit | Quantity | Non-linear scaling |
| Baskı Tiraj | Quantity (10000+) | New component |

---

## Summary of Discrepancies

### ✅ Matches Documentation
- General pricing structure
- Küçük multiplier (0.88 vs 0.8 expected)

### ❌ Does NOT Match Documentation
| Item | Doc | Actual | Impact |
|------|-----|--------|--------|
| Base Price | 1,697 TL | 4,698 TL | 177% higher |
| Component | Kalıp Kesim | Mücellit | Different name |
| Büyük Size | 1.3x | 0.96x | Inverted |
| Grammage Mults | 1.0-1.4 | 0.85-1.26 | Different values |

---

## Recommendations

### For Implementation

1. **Use Actual API Prices:** Base calculations on 4,698 TL (not 1,697 TL)
2. **Use Mücellit Component:** Not Kalıp Kesim
3. **Use Correct Multipliers:** Büyük=0.96 (not 1.3)
4. **Include Baskı Tiraj:** At 10,000+ units

### For Matbaafix

1. **Update Documentation:** Reflect actual pricing (177% higher)
2. **Review Size Logic:** Why does Büyük cost less than Standart?
3. **Verify Component Name:** Confirm Mücellit vs Kalıp Kesim

---

## Summary

Kapı Kolu Askısı pricing has been **verified with actual API responses**, but revealed significant discrepancies:

✅ **Verified:**
- Size multipliers (1.0, 0.96, 0.88)
- Grammage multipliers (0.85-1.26)
- Volume discount behavior (48-88%)
- Component breakdown

❌ **Anomalies:**
- Base price is 177% higher than documented
- Component is Mücellit (not Kalıp Kesim)
- Büyük size has inverted multiplier (0.96 vs 1.3)
- Küçük size has zero paper cost

**Status:** Pricing data is usable, but documentation is significantly outdated.

---

**Files Generated:**
- `docs/PRICING_KAPI_KOLU_ASKISI_hesap21_VERIFIED.md` - Complete verification document
- `reports/kapi_kolu_askisi_validation_summary.md` - This summary
