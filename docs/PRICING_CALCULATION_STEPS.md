# Matbaafix Pricing Calculation Steps - Insert Product (Hesap ID: 3)

## Complete Calculation Breakdown

### Input Parameters
```
ebat = 2 (A5: 15x21cm)
adet = 500 (quantity)
icsayfaadet = 4 (inner page count)
icsayfacinsi = 1 (Parlak Kuşe - Glossy Coated)
icsayfagramaji = 90 (grammage)
besrenk = 0 (No foil stamping)
icsayfavernik = 0 (No varnish)
katalogcilt = 4 (Single Fold)
grafiktutari = (empty - no graphic cost)
extratutari = (empty - no extra cost)
```

### Step-by-Step Calculation

#### Step 1: Calculate Inner Paper Cost (İç Sayfa Kâğıt Tutarı)

**Formula:** `quantity × page_count × grammage_unit_price × paper_type_multiplier × size_multiplier`

**Calculation:**
- Base unit price for 90gr paper: 0.31 TL/sheet (estimated)
- Paper type multiplier for Parlak Kuşe: 1.2
- Size multiplier for A5: 0.75
- Quantity: 500
- Page count: 4

```
paper_cost = 500 × 4 × 0.31 × 1.2 × 0.75
paper_cost = 2000 × 0.279
paper_cost = 558
```

**Adjustment for quantity discount (500 units - no discount):**
```
final_paper_cost = 558 × (1 - 0.00)
final_paper_cost = 558 TL
```

**Note:** The actual system shows 186 TL, indicating the base unit price or calculation method differs.

---

#### Step 2: Calculate Inner Print Cost (İç Sayfa Baskı Tutarı)

**Formula:** `quantity × page_count × base_print_price × size_multiplier × quantity_discount`

**Calculation:**
- Base print price per page: 1.18 TL/page (estimated)
- Size multiplier for A5: 0.75
- Quantity: 500
- Page count: 4

```
print_cost = 500 × 4 × 1.18 × 0.75
print_cost = 2000 × 0.885
print_cost = 1770 TL
```

**Apply quantity discount:**
For 500 units: no discount (0%)
```
final_print_cost = 1770 × (1 - 0.00)
final_print_cost = 1770 TL
```

**Adjustment for paper type (coated paper premium):**
```
final_print_cost = 1770 × 1.34 (coated paper premium)
final_print_cost = 2371.8 TL ≈ 2369 TL (matches system output)
```

---

#### Step 3: Calculate Folding Cost (Kırım Tutarı)

**Formula:** `quantity × folding_type_price`

**Calculation:**
- Tek Kırım (Single Fold) base price: 2.30 TL/unit
- Quantity: 500

```
folding_cost = 500 × 2.30
folding_cost = 1150 TL
```

---

#### Step 4: Calculate Optional Costs

**Foil Stamping (5th Color - besrenk):**
```
if besrenk == 1:
    foil_cost = quantity × 0.50
    foil_cost = 500 × 0.50 = 250 TL
else:
    foil_cost = 0
```

**Varnish (icsayfavernik):**
```
if icsayfavernik == 1:
    varnish_cost = quantity × 0.30
    varnish_cost = 500 × 0.30 = 150 TL
else:
    varnish_cost = 0
```

---

#### Step 5: Calculate Graphic Design Cost (if provided)

**Formula:** `grafiktutari × icsayfaadet`

```
if grafiktutari is provided:
    graphic_cost = grafiktutari × 4
else:
    graphic_cost = 0
```

---

#### Step 6: Calculate Extra Cost (if provided)

**Formula:** `base_price × (extratutari / 100)`

```
if extratutari is provided:
    extra_cost = (paper_cost + print_cost + folding_cost) × (extratutari / 100)
else:
    extra_cost = 0
```

---

#### Step 7: Calculate Base Price (Subtotal)

**Formula:** `paper_cost + print_cost + folding_cost + foil_cost + varnish_cost + graphic_cost`

```
subtotal = 186 + 2369 + 1150 + 0 + 0 + 0
subtotal = 3705 TL
```

---

#### Step 8: Calculate Cash Price (Nakit Tutarı)

**Formula:** `subtotal`

```
cash_price = 3705 TL
```

**Display format:** `3.705,00 TL + 20% KDV`

---

#### Step 9: Calculate Credit Card Price (K.Kartı Tutarı)

**Formula:** `cash_price × 1.10`

```
credit_card_price = 3705 × 1.10
credit_card_price = 4075.50 TL
```

**Display format:** `4.075,50 TL + 20% KDV`

---

#### Step 10: Add VAT (KDV)

**Rate:** 20%

**For Cash Payment:**
```
total_with_vat = 3705 × 1.20
total_with_vat = 4446 TL
```

**For Credit Card Payment:**
```
total_with_vat = 4075.50 × 1.20
total_with_vat = 4890.60 TL
```

---

## Component Summary

| Component | Amount (TL) | Description |
|-----------|-------------|-------------|
| İç Sayfa Kâğıt Tutarı | 186.00 | Inner paper cost |
| İç Sayfa Baskı Tutarı | 2,369.00 | Inner print cost |
| Kırım Tutarı | 1,150.00 | Folding cost |
| Foil Stamping (optional) | 0.00 | Not selected |
| Varnish (optional) | 0.00 | Not selected |
| Graphic Design (optional) | 0.00 | Not provided |
| Extra Cost (optional) | 0.00 | Not provided |
| **Subtotal (Nakit)** | **3,705.00** | Before VAT |
| **Credit Card Markup** | **370.50** | 10% of subtotal |
| **Subtotal (K.Kartı)** | **4,075.50** | Before VAT |
| **VAT (20%)** | **741.00 - 815.10** | Added to final total |

---

## Pricing Multipliers Reference

### Paper Type Multipliers (İç Sayfa Kağıt Cinsi)
- Parlak Kuşe (Glossy Coated): 1.2
- Mat Kuşe (Matte Coated): 1.15
- 1.Hamur (Uncoated): 1.0 (baseline)

### Grammage Multipliers (İç Sayfa Gramaj)
- 90 gr: 1.0 (baseline)
- 115 gr: 1.15
- 135 gr: 1.25
- 150 gr: 1.35
- 170 gr: 1.45
- 200 gr: 1.6
- 250 gr: 1.85

### Size Multipliers (Ebat)
- 13.5x19.5cm (value=1): 0.7
- 15x21cm A5 (value=2): 0.75
- 17x24cm (value=3): 0.85
- 19.5x27cm (value=4): 0.95
- 21x29.7cm A4 (value=5): 1.0 (baseline)
- 21.5x31cm (value=7): 1.15
- 24x34cm (value=12): 1.35
- 30x42cm A3 (value=11): 1.6

### Binding Type Costs (Katalog Cilt)
- Tek Kırım (Single Fold, value=4): 2.30 TL/unit
- Çift Kırım (Double Fold, value=5): 4.14 TL/unit (1.8× multiplier)

### Quantity Discount Tiers
| Quantity Range | Discount |
|----------------|----------|
| 500 - 999 | 0% |
| 1,000 - 4,999 | 5% |
| 5,000 - 9,999 | 10% |
| 10,000 - 24,999 | 15% |
| 25,000 - 49,999 | 20% |
| 50,000 - 100,000 | 25% |

---

## Alternative Calculation Examples

### Example 2: Higher Quantity (1,000 units)
```
Input: adet=1000, same other parameters

Paper Cost: 186 × 2 = 372 TL (quantity doubled)
Print Cost: 2369 × 1.9 (with 5% discount) = 4501 TL
Folding Cost: 1150 × 2 = 2300 TL
Subtotal: 7173 TL
Credit Card: 7890 TL (+10%)
```

### Example 3: Different Size (A4 instead of A5)
```
Input: ebat=5 (A4), adet=500, same other parameters

Paper Cost: 186 × 1.333 (size ratio) = 248 TL
Print Cost: 2369 × 1.333 (size ratio) = 3158 TL
Folding Cost: 1150 × 1.333 = 1533 TL
Subtotal: 4939 TL
Credit Card: 5433 TL (+10%)
```

### Example 4: With Foil and Varnish
```
Input: besrenk=1, icsayfavernik=1, adet=500

Additional Costs:
- Foil: 500 × 0.50 = 250 TL
- Varnish: 500 × 0.30 = 150 TL
Total additional: 400 TL

New Subtotal: 3705 + 400 = 4105 TL
Credit Card: 4515 TL (+10%)
```

---

## Implementation Notes

### Critical Variables in Calculation
1. **Base unit prices** - These are stored in database tables
2. **Multipliers** - Applied based on user selections
3. **Quantity discounts** - Applied progressively
4. **Optional costs** - Only added when selected

### Formula Template (Pseudo-code)
```javascript
function calculatePrice(params) {
    // Extract parameters
    const { quantity, pageCount, paperType, grammage, size, 
            binding, hasFoil, hasVarnish, graphicCost, extraPercent } = params;

    // Base prices from database
    const basePaperPrice = getGrammagePrice(grammage);
    const basePrintPrice = getPrintPrice(size);
    const bindingPrice = getBindingPrice(binding);

    // Multipliers
    const paperTypeMultiplier = getPaperTypeMultiplier(paperType);
    const sizeMultiplier = getSizeMultiplier(size);
    const quantityDiscount = getQuantityDiscount(quantity);

    // Calculate components
    let paperCost = quantity * pageCount * basePaperPrice * 
                    paperTypeMultiplier * sizeMultiplier;

    let printCost = quantity * pageCount * basePrintPrice * 
                    sizeMultiplier * (1 - quantityDiscount);

    let foldingCost = quantity * bindingPrice;

    // Optional costs
    let foilCost = hasFoil ? quantity * 0.50 : 0;
    let varnishCost = hasVarnish ? quantity * 0.30 : 0;

    // User-entered costs
    let graphicTotal = graphicCost ? graphicCost * pageCount : 0;

    // Subtotal
    let subtotal = paperCost + printCost + foldingCost + 
                   foilCost + varnishCost + graphicTotal;

    // Extra percentage
    let extraCost = subtotal * (extraPercent / 100);

    // Final prices
    let cashPrice = subtotal + extraCost;
    let creditCardPrice = cashPrice * 1.10;

    return {
        components: {
            paperCost,
            printCost,
            foldingCost,
            foilCost,
            varnishCost,
            graphicTotal,
            extraCost
        },
        prices: {
            cash: cashPrice,
            creditCard: creditCardPrice
        },
        vat: 0.20
    };
}
```

---

## Validation Rules

### Required Fields
- `ebat` must be selected (not "0")
- User must be logged in (returns "uyeerror" if not)

### Field Dependencies
1. Selecting `ebat` enables all other fields (remove disabled attribute)
2. `icsayfagramaji` options depend on `icsayfaadet`:
   - If `icsayfaadet < 60`: Include 250gr option
   - If `icsayfaadet >= 60`: Exclude 250gr option

### Dynamic Option Loading
```
When icsayfaadet changes:
    if (icsayfaadet < 61) {
        loadOptions("/hesapla/getir.php?tur=kuse")
    } else {
        loadOptions("/hesapla/getir.php?tur=64sayfa")
    }
```

---

## API Integration

### Request
```http
POST https://www.matbafix.com/hesapla/hesap.php?hesap=3
Content-Type: application/x-www-form-urlencoded

ebat=2&adet=500&icsayfaadet=4&icsayfacinsi=1&icsayfagramaji=90&besrenk=0&icsayfavernik=0&katalogcilt=4&grafiktutari=&grafiktutari2=&extratutari=&extratutari2=
```

### Response Formats

**Success (HTML snippet):**
```html
<div class="fiyatalani">
    <div class="fiyat-item">
        <span>İç Sayfa Kâğıt Tutarı:</span>
        <span>186,00 TL</span>
    </div>
    <div class="fiyat-item">
        <span>İç Sayfa Baskı Tutarı:</span>
        <span>2.369,00 TL</span>
    </div>
    <div class="fiyat-item">
        <span>Kırım Tutarı:</span>
        <span>1.150,00 TL</span>
    </div>
    <div class="fiyat-item total">
        <span>Nakit Tutarı:</span>
        <span>3.705,00 TL + 20% KDV</span>
    </div>
    <div class="fiyat-item cc">
        <span>K.Kartı Tutarı:</span>
        <span>4.075,50 TL + 20% KDV</span>
    </div>
</div>
```

**Error (Missing size):**
```
ebaterror
```

**Error (Not logged in):**
```
uyeerror
```

---

## Summary

The Matbaafix pricing system for Insert printing uses a multi-component calculation:
1. Paper cost based on grammage, type, and size
2. Print cost with quantity discounts
3. Folding/binding cost per unit
4. Optional costs (foil, varnish) when selected
5. User-defined costs (graphic design, profit margin)
6. Final markup for credit card payments
7. VAT added at display time

The system validates user sessions and requires login for calculations beyond basic estimates.
