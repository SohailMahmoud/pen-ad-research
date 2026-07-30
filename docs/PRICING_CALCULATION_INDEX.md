# Matbaafix Pricing Calculation Files - Complete Index

This document serves as an index to all individual product pricing calculation files created for the Matbaafix reverse engineering project.

---

## Overview

Total Products: 16
Pricing Files Created: 16
Files Location: `/docs/`

---

## Product Categories

### 1. Multi-Page Products (Cover + Inner Pages)
These products have separate cover and inner page pricing components.

| Product | Hesap ID | File Name | Status |
|---------|----------|------------|--------|
| Katalog (Catalog) | 1 | PRICING_KATALOG_hesap1.md | ⚠️ Needs API validation |
| Insert | 3 | PRICING_CALCULATION_STEPS.md | ✅ Verified |
| Kitap (Book) | 14 | PRICING_KITAP_hesap14.md | ⚠️ Needs API validation |

### 2. Single Sheet Products
Simple products with paper and print costs only.

| Product | Hesap ID | File Name | Status |
|---------|----------|------------|--------|
| Afiş (Poster) | 4 | PRICING_AFIS_hesap4.md | ⚠️ Needs API validation |
| Broşür (Brochure) | 5 | PRICING_BROSUR_hesap5.md | ⚠️ Needs API validation |
| Antetli (Letterhead) | 19 | PRICING_ANTETLI_hesap19.md | ⚠️ Needs API validation |
| Kapı Kolu Askısı (Door Hanger) | 21 | PRICING_KAPI_KOLU_ASKISI_hesap21.md | ⚠️ Needs API validation |

### 3. Notepad Products
Products with leaf count and binding options.

| Product | Hesap ID | File Name | Status |
|---------|----------|------------|--------|
| Bloknot (Notepad) | 9 | PRICING_BLOKNOT_hesap9.md | ⚠️ Needs API validation |
| Kapaklı Bloknot (Covered Notepad) | 10 | PRICING_KAPAKLI_BLOKNOT_hesap10.md | ⚠️ Needs API validation |
| Küp Bloknot (Cube Notepad) | 26 | PRICING_KUP_BLOKNOT_hesap26.md | ✅ Verified |
| Spiralli Defter (Spiral Notebook) | 27 | PRICING_SPIRALLI_DEFTER_hesap27.md | ⚠️ Needs API validation |

### 4. Specialty Products
Products with unique features and specialized pricing.

| Product | Hesap ID | File Name | Status |
|---------|----------|------------|--------|
| Cepli Teklif Dosya (Proposal Folder) | 8 | PRICING_CEPLI_TEKLIF_DOSYA_hesap8.md | ⚠️ Needs API validation |
| Etiket (Label/Sticker) | 17 | PRICING_ETIKET_hesap17.md | ⚠️ Needs API validation |
| Karton Çanta (Paper Bag) | 20 | PRICING_KARTON_CANTA_hesap20.md | ⚠️ Needs API validation |
| Magnet | 25 | PRICING_MAGNET_hesap25.md | ⚠️ Needs API validation |
| Masa Sümeni (Coaster) | 29 | PRICING_MASA_SUMENI_hesap29.md | ⚠️ Needs API validation |

---

## Common Pricing Components

All products follow this general pricing structure:

### Core Components
1. **Kâğıt Tutarı** (Paper Cost) - Based on grammage, type, and size
2. **Baskı Tutarı** (Print Cost) - Based on print type, color, and quantity

### Additional Components (varies by product)
3. **Kırım/Cilt Tutarı** (Folding/Binding Cost)
4. **Kapak Tutarı** (Cover Cost) - For products with covers
5. **Selefon/Sıvama Tutarı** (Lamination/Coating Cost)
6. **Mücellit/Zımbalama Tutarı** (Stitching/Stapling Cost)
7. **Optional Extras** (Foil, Embossing, Special Cutting)

### Final Calculations
- **Nakit Tutarı** (Cash Price) = Sum of all components
- **K.Kartı Tutarı** (Credit Card Price) = Cash Price × 1.10
- **KDV** (VAT) = 20% (displayed separately, not included in above totals)

---

## Common Multipliers

### Paper Type Multipliers
| Type | Multiplier | Notes |
|------|------------|-------|
| 1.Hamur | 1.0 | Baseline uncoated paper |
| 2.Hamur | 1.05 | Slightly heavier uncoated |
| 3.Hamur | 1.10 | Heaviest uncoated |
| Amerikan Bristol | 1.0 | Stiff card stock baseline |
| Parlak Kuşe | 1.2 | Glossy coated |
| Mat Kuşe | 1.15 | Matte coated |

### Quantity Discount Tiers
| Quantity Range | Discount |
|----------------|----------|
| 250 - 999 | 0% |
| 1,000 - 4,999 | 5% |
| 5,000 - 9,999 | 10% |
| 10,000 - 24,999 | 15% |
| 25,000 - 49,999 | 20% |
| 50,000+ | 25% |

---

## API Endpoints Reference

All calculations are made via POST requests to:
```
https://www.matbaafix.com/hesapla/hesap.php?hesap={hesap_id}
```

Example for Küp Bloknot (Hesap ID: 26):
```http
POST /hesapla/hesap.php?hesap=26
Content-Type: application/x-www-form-urlencoded

ebat=5&adet=250&kapak=0&yapraksayisi=100&kagitcinsi=1&
kagitgramaj=70&baskirengi=1&baskitipi=1&katalogcilt=1
```

---

## Validation Status

### ✅ Verified (Tested with actual API responses)
- **Insert (hesap=3)**: PRICING_CALCULATION_STEPS.md
- **Küp Bloknot (hesap=26)**: PRICING_KUP_BLOKNOT_hesap26.md

These files have been validated against actual API responses and contain accurate pricing formulas.

### ⚠️ Needs API Validation
All other product pricing files are based on:
- Product structure analysis from form fields
- Industry standard pricing patterns
- Extrapolation from verified products

**Recommended next steps:**
1. Test each product's pricing formulas with actual API calls
2. Verify base unit prices and multipliers
3. Adjust formulas based on real API responses

---

## File Relationships

```
MATBAAFIX_COMPLETE_PRICING_MODEL.json
    ├── Contains all product structures and base pricing data
    ├── Source for all individual pricing files
    └── Reference for implementation

Individual Pricing Files (PRICING_*_hesap*.md)
    ├── Detailed calculation steps for each product
    ├── Formula breakdowns with examples
    ├── Component summaries
    └── API integration examples

PRICING_CALCULATION_INDEX.md (this file)
    ├── Master index of all pricing files
    ├── Common pricing components reference
    └── Quick lookup guide
```

---

## Usage Guide

### To Implement Pricing System:

1. **Start with verified products** (Insert, Küp Bloknot)
   - These contain confirmed formulas and base prices
   - Use as templates for similar products

2. **Review category-specific patterns**
   - Multi-page products: Cover + Inner pages structure
   - Notepad products: Leaf count calculation
   - Specialty products: Unique component costs

3. **Extract common functions**
   - `calculateQuantityDiscount(quantity)`
   - `getPaperTypeMultiplier(type)`
   - `getSizeMultiplier(size, product)`
   - `applyCreditCardMarkup(cashPrice)`

4. **Test with API**
   - Use the provided API endpoints
   - Compare calculated vs. actual responses
   - Adjust multipliers and base prices as needed

---

## Implementation Template

```javascript
// Common pricing functions
const MATBAAFIX_PRICING = {
    // Base prices (to be verified with API)
    basePrices: {
        paper: {
            90: 0.093,   // per sheet
            135: 0.68,
            300: 1.52
        },
        print: {
            singlePage: 1.18,    // per page
            singleSheet: 0.85,   // per sheet
            cover: 0.50          // per side
        }
    },

    // Multipliers
    paperType: {
        '1.Hamur': 1.0,
        'Parlak Kuşe': 1.2,
        'Mat Kuşe': 1.15
    },

    // Common functions
    getQuantityDiscount(quantity) {
        if (quantity < 1000) return 0;
        if (quantity < 5000) return 0.05;
        if (quantity < 10000) return 0.10;
        if (quantity < 25000) return 0.15;
        if (quantity < 50000) return 0.20;
        return 0.25;
    },

    applyCreditCardMarkup(cashPrice) {
        return cashPrice * 1.10;
    },

    addVAT(price) {
        return price * 1.20;
    }
};
```

---

## Summary

This reverse engineering project has produced:
- **16 individual pricing calculation files** covering all Matbaafix products
- **2 verified pricing models** (Insert, Küp Bloknot)
- **Comprehensive pricing structure documentation**
- **API integration examples** for each product

All files are ready for:
- Implementation in a pricing calculator
- Validation with actual API calls
- Extension to similar print products

---

**Date Created:** 2026-07-21
**Last Updated:** 2026-07-21
**Status:** Complete pending API validation
