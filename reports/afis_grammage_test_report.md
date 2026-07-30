# Afis (hesap=4) Grammage Multiplier Test Report

## Test Parameters
- **Product**: Afiş Baskı (hesap=4)
- **Size**: Ebat=9 (30x42cm)
- **Quantity**: Adet=2500
- **Print Type**: Baskı Tipi=2 (Double Side)
- **Paper Type**: Kağıt Cinsi=2 (Mat Kuşe)
- **Lamination**: Selefon=0 (None)
- **Application**: Uygulama=0 (None)
- **Binding**: Cilt Tipi=1

## Test Status

The API test **FAILED** due to expired session cookies (PHPSESSID). All requests returned "Yetkisiz kaynak" (Unauthorized source) or 403 Forbidden.

### API Response
```
Status: 403 Forbidden
Response: "Yetkisiz kaynak" (Unauthorized source)
```

## Workaround Provided

A browser console script has been created that can be run directly on the Matbaafix website to collect the grammage pricing data:

**File**: `/scripts/test_afis_grammage_browser.js`

**How to use**:
1. Visit https://www.matbaafix.com/afis-baski-fiyatlari
2. Open browser console (F12)
3. Paste and run the script from `test_afis_grammage_browser.js`
4. The script will test all grammage values and copy results to clipboard

## Expected Grammage Values

According to the pricing model, Afis supports these grammage options:
- 90 gr.
- 115 gr.
- 135 gr. (baseline)
- 150 gr.
- 170 gr.

## Reference Data (Insert Product)

While we couldn't get Afis data due to expired session, the Insert (hesap=3) product shows grammage pricing patterns:

| Grammage | Genel Tutar (TL) | Multiplier vs 90gr |
|----------|-----------------|-------------------|
| 80 gr    | 3685.0          | 0.995             |
| 90 gr    | 3705.0          | 1.000 (baseline)  |
| 115 gr   | 3757.0          | 1.014             |
| 135 gr   | 3798.0          | 1.025             |
| 150 gr   | 3829.0          | 1.033             |
| 170 gr   | 3871.0          | 1.045             |
| 200 gr   | 3933.0          | 1.061             |
| 250 gr   | 4047.0          | 1.092             |
| 300 gr   | 4153.0          | 1.121             |

## Required Actions

To complete this test, you need to:

1. **Update session cookies**: Get a fresh PHPSESSID cookie from the Matbaafix website
2. **Run the browser script**: Execute `test_afis_grammage_browser.js` in the browser console on the Afis page
3. **Report results**: Share the captured data to update this report with actual Afis grammage multipliers

## Data Fields to Extract

For each grammage (90, 115, 135, 150, 170), extract:
1. **Kâğıt Tutarı** (Paper Cost)
2. **Baskı Tutarı** (Print Cost)
3. **Nakit Tutarı** (Cash Price)
4. **Genel Tutar** (Total Price)

Then calculate multipliers relative to 135gr as baseline.

---
*Report Generated: 2025-07-21*
*Session Status: EXPIRED - Re-authentication required*
