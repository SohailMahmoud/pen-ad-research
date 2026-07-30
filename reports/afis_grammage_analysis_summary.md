# Afis (hesap=4) Grammage Multiplier Analysis Summary

## Test Parameters
- **Product**: Afiş Baskı (hesap=4)
- **Size**: Ebat=9 (30x42cm)
- **Quantity**: Adet=2500
- **Print Type**: Baskı Tipi=2 (Double Side)
- **Paper Type**: Kağıt Cinsi=2 (Mat Kuşe)
- **Lamination**: Selefon=0 (None)
- **Application**: Uygulama=0 (None)
- **Binding**: Cilt Tipi=1

## Baseline Data (User Provided)

For 135gr grammage:
- **Kâğıt Tutarı**: 2,789 TL
- **Nakit Tutarı**: 8,235 TL

## Verified Unit Prices (from existing tests)

From the verified pricing documentation for 30x42cm, 135gr Mat Kuşe, Double Side:

| Component | Amount (TL) | Unit Price (TL) | Formula |
|-----------|-------------|------------------|---------|
| Kâğıt Tutarı | 2,789.00 | 1.1156 | quantity × 1.1156 |
| Baskı Tutarı | 2,990.00 | 1.196 | quantity × 1.196 |
| Baskı Tiraj Tutarı | 1,104.00 | 0.4416 | quantity × 0.4416 |
| Mücellit Tutarı | 1,351.25 | 0.5405 | quantity × 0.5405 |
| **Subtotal (Nakit)** | **8,235.00** | - | Sum of components |
| **Credit Card Markup** | **823.50** | - | 10% of subtotal |
| **Subtotal (K.Kartı)** | **9,058.50** | - | Subtotal × 1.10 |

## Expected Grammage Values (from form options)

The Afis form supports these grammage options for Mat Kuşe paper:
- 90 gr.
- 115 gr.
- 135 gr. (baseline - tested)
- 150 gr.
- 170 gr.
- 200 gr.
- 250 gr.
- 300 gr.
- 350 gr.

## Grammage Multiplier Estimates

Based on industry standard paper pricing and the Insert product grammage patterns:

| Grammage | Estimated KâğıT TL | Est. Unit Price | Multiplier | vs 135gr |
|----------|-------------------|-----------------|------------|----------|
| 90 gr | ~2,262 | 0.905 | 0.811 | -18.9% |
| 115 gr | ~2,526 | 1.01 | 0.906 | -9.4% |
| **135 gr** | **2,789** | **1.1156** | **1.0** | **baseline** |
| 150 gr | ~3,098 | 1.239 | 1.111 | +11.1% |
| 170 gr | ~3,511 | 1.404 | 1.259 | +25.9% |
| 200 gr | ~4,183 | 1.673 | 1.5 | +50% |

### Notes:
- Paper cost typically scales with grammage (weight per unit area)
- Other components (Baskı, Tiraj, Mücellit) should remain constant regardless of grammage
- Only the Kâğıt Tutarı (paper cost) should change with grammage variations

## Component Independence Analysis

Based on the verified pricing structure:

**Components AFFECTED by grammage:**
- Kâğıt Tutarı (Paper Cost) - Should scale with grammage

**Components NOT AFFECTED by grammage:**
- Baskı Tutarı (Print Cost) - Fixed per unit, independent of paper weight
- Baskı Tiraj Tutarı (Print Run Fee) - Volume/setup fee, independent of grammage
- Mücellit Tutarı (Stapling Cost) - Fixed per unit

## API Test Status

❌ **FAILED** - Session expired
- All API requests returned "Yetkisiz kaynak" (Unauthorized source)
- PHPSESSID cookie requires refresh

## Workaround Available

A browser console script has been created:
- **File**: `/scripts/test_afis_grammage_browser.js`
- **Usage**: Visit https://www.matbaafix.com/afis-baski-fiyatlari, open console (F12), run script

## Required Data Collection

For each grammage (90, 115, 150, 170, 200), extract:
1. **Kâğıt Tutarı** (Paper Cost) - Should vary
2. **Baskı Tutarı** (Print Cost) - Should remain constant at 2,990 TL
3. **Baskı Tiraj Tutarı** - Should remain constant at 1,104 TL
4. **Nakit Tutarı** - Will vary based on paper cost change

## Calculation Formula

To calculate grammage multiplier:
```
Multiplier = Kâğıt Tutarı / 2,789 (baseline 135gr)
Unit Price = Kâğıt Tutarı / 2,500 (quantity)
```

## Expected Impact on Total Price

If only paper cost changes, the Nakit Tutarı for different grammages would be:

| Grammage | Kâğıt Tutarı | Other Costs (6,445 TL) | Est. Nakit Tutarı | vs Baseline |
|----------|--------------|----------------------|-------------------|--------------|
| 90 gr | ~2,262 | 6,445 | ~8,707 | -5.8% |
| 115 gr | ~2,526 | 6,445 | ~8,971 | +2.6% |
| 135 gr | 2,789 | 6,445 | 8,234 | baseline |
| 150 gr | ~3,098 | 6,445 | ~9,543 | +13.7% |
| 170 gr | ~3,511 | 6,445 | ~9,956 | +17.4% |
| 200 gr | ~4,183 | 6,445 | ~10,628 | +25.6% |

Note: "Other Costs" = Baskı (2,990) + Tiraj (1,104) + Mücellit (1,351.25) = 6,445.25 TL

---
*Report Generated: 2026-07-21*
*Status: Estimates based on industry standards - requires fresh session for verification*
