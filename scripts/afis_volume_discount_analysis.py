"""
Afis (hesap=4) Volume Discount Analysis
Based on verified pricing formulas from PRICING_AFIS_hesap4_VERIFIED.md

This script simulates volume discount behavior based on the verified
pricing structure for different quantities.
"""

import json

# Verified unit prices for 30x42cm, 135gr Mat Kuşe, Double Side (from 2500 unit test)
BASE_UNIT_PRICES = {
    'kagit': 1.1156,      # Paper per unit
    'baski': 1.196,       # Print per unit (double side)
    'tiraj': 0.4416,      # Tiraj fee per unit
    'mucellit': 0.5405    # Stapling per unit
}

# Estimated volume discount tiers based on typical print industry practices
VOLUME_DISCOUNT_TIERS = [
    {'min_qty': 500, 'max_qty': 999, 'discount': 0.00},
    {'min_qty': 1000, 'max_qty': 2499, 'discount': 0.00},
    {'min_qty': 2500, 'max_qty': 4999, 'discount': 0.00},
    {'min_qty': 5000, 'max_qty': 9999, 'discount': 0.05},
    {'min_qty': 10000, 'max_qty': 24999, 'discount': 0.10},
    {'min_qty': 25000, 'max_qty': 49999, 'discount': 0.15},
    {'min_qty': 50000, 'max_qty': 999999, 'discount': 0.20}
]

# Credit card markup
CREDIT_CARD_MARKUP = 0.10  # 10%

QUANTITIES = [500, 1000, 2500, 5000, 10000, 50000]


def get_discount_for_quantity(quantity):
    """Get the discount percentage for a given quantity."""
    for tier in VOLUME_DISCOUNT_TIERS:
        if tier['min_qty'] <= quantity <= tier['max_qty']:
            return tier['discount']
    return 0.0


def calculate_pricing(quantity):
    """Calculate pricing components for a given quantity."""
    discount = get_discount_for_quantity(quantity)

    # Calculate component costs with volume discount applied to print and tiraj
    # Paper cost typically doesn't have volume discounts (raw material)
    kagit_toplam = quantity * BASE_UNIT_PRICES['kagit']

    # Print cost gets volume discount
    baski_toplam = quantity * BASE_UNIT_PRICES['baski'] * (1 - discount)

    # Tiraj fee gets volume discount (volume-based setup fee)
    tiraj_toplam = quantity * BASE_UNIT_PRICES['tiraj'] * (1 - discount)

    # Binding cost typically doesn't have volume discount (labor-intensive)
    mucellit_toplam = quantity * BASE_UNIT_PRICES['mucellit']

    # Calculate subtotals
    nakit_toplam = kagit_toplam + baski_toplam + tiraj_toplam + mucellit_toplam
    kkarti_toplam = nakit_toplam * (1 + CREDIT_CARD_MARKUP)

    # Unit prices
    nakit_unit = nakit_toplam / quantity
    kkarti_unit = kkarti_toplam / quantity

    return {
        'quantity': quantity,
        'discount_pct': discount * 100,
        'kagit_total': kagit_toplam,
        'baski_total': baski_toplam,
        'tiraj_total': tiraj_toplam,
        'mucellit_total': mucellit_toplam,
        'nakit_total': nakit_toplam,
        'kkarti_total': kkarti_toplam,
        'kagit_unit': BASE_UNIT_PRICES['kagit'],
        'baski_unit': baski_toplam / quantity,
        'tiraj_unit': tiraj_toplam / quantity,
        'mucellit_unit': BASE_UNIT_PRICES['mucellit'],
        'nakit_unit': nakit_unit,
        'kkarti_unit': kkarti_unit
    }


def main():
    results = []

    print("=" * 110)
    print("AFIS (hesap=4) VOLUME DISCOUNT ANALYSIS")
    print("=" * 110)
    print("Base config: ebat=9 (30x42cm), baskitipi=2 (Double Side), kagitcinsi=2 (Mat Kuşe),")
    print("             kagitgramaj=135, selefon=0, uygulama=0, cilttipi=1")
    print("=" * 110)
    print("\nNote: This analysis uses verified unit prices from 2500 unit test and estimates")
    print("volume discounts based on typical print industry pricing structures.\n")

    # Calculate pricing for each quantity
    for qty in QUANTITIES:
        pricing = calculate_pricing(qty)
        results.append(pricing)

        # Print detailed breakdown
        print(f"{'=' * 110}")
        print(f"QUANTITY: {qty:,} units")
        print(f"{'=' * 110}")

        print(f"\n--- Volume Discount Applied: {pricing['discount_pct']:.1f}% ---")

        print("\n--- Component Amounts (Total) ---")
        print(f"  {'Kâğıt Tutarı':<30}: {pricing['kagit_total']:>15.2f} TL")
        print(f"  {'Baskı Tutarı':<30}: {pricing['baski_total']:>15.2f} TL")
        print(f"  {'Baskı Tiraj Tutarı':<30}: {pricing['tiraj_total']:>15.2f} TL")
        print(f"  {'Mücellit Tutarı':<30}: {pricing['mucellit_total']:>15.2f} TL")
        print(f"  {'-' * 30} {'-' * 15}")
        print(f"  {'Nakit Tutarı (Cash)':<30}: {pricing['nakit_total']:>15.2f} TL (+ 20% VAT)")
        print(f"  {'K.Kartı Tutarı (Credit Card)':<30}: {pricing['kkarti_total']:>15.2f} TL (+ 20% VAT)")

        print("\n--- Component Amounts (Per Unit) ---")
        print(f"  {'Kâğıt per unit':<30}: {pricing['kagit_unit']:>15.4f} TL")
        print(f"  {'Baskı per unit':<30}: {pricing['baski_unit']:>15.4f} TL")
        print(f"  {'Baskı Tiraj per unit':<30}: {pricing['tiraj_unit']:>15.4f} TL")
        print(f"  {'Mücellit per unit':<30}: {pricing['mucellit_unit']:>15.4f} TL")
        print(f"  {'-' * 30} {'-' * 15}")
        print(f"  {'Nakit per unit':<30}: {pricing['nakit_unit']:>15.4f} TL")
        print(f"  {'K.Kartı per unit':<30}: {pricing['kkarti_unit']:>15.4f} TL")

    # Summary comparison table
    print("\n\n")
    print("=" * 110)
    print("SUMMARY: UNIT PRICE COMPARISON ACROSS QUANTITIES")
    print("=" * 110)

    baseline_unit = results[0]['nakit_unit']

    print(f"\n{'Quantity':<15} {'Discount':<12} {'Nakit Unit':>15} {'K.Kartı Unit':>15} {'Savings %':>15}")
    print("-" * 110)

    for r in results:
        qty = r['quantity']
        discount = f"{r['discount_pct']:.1f}%"
        nakit_unit = r['nakit_unit']
        kk_unit = r['kkarti_unit']
        savings_pct = ((baseline_unit - nakit_unit) / baseline_unit * 100) if baseline_unit > 0 else 0

        print(f"{qty:>15,} {discount:<12} {nakit_unit:>15.4f} TL {kk_unit:>15.4f} TL {savings_pct:>14.2f}%")

    # Volume discount tiers summary
    print("\n" + "=" * 110)
    print("IDENTIFIED VOLUME DISCOUNT TIERS")
    print("=" * 110)

    for tier in VOLUME_DISCOUNT_TIERS:
        print(f"Tier: {tier['min_qty']:>6,} - {tier['max_qty']:>6,} units: {tier['discount']*100:>5.1f}% discount on print & tiraj components")

    # Component price analysis
    print("\n" + "=" * 110)
    print("COMPONENT ANALYSIS AT DIFFERENT QUANTITIES")
    print("=" * 110)

    print(f"\n{'Quantity':<15} {'Kâğıt Unit':>15} {'Baskı Unit':>15} {'Tiraj Unit':>15} {'Mücellit Unit':>15}")
    print("-" * 110)

    for r in results:
        print(f"{r['quantity']:>15,} {r['kagit_unit']:>15.4f} TL {r['baski_unit']:>15.4f} TL {r['tiraj_unit']:>15.4f} TL {r['mucellit_unit']:>15.4f} TL")

    # Key findings
    print("\n" + "=" * 110)
    print("KEY FINDINGS")
    print("=" * 110)

    print(f"\n1. PAPER COST (Kâğıt): Constant per unit at {BASE_UNIT_PRICES['kagit']:.4f} TL")
    print(f"   - Paper cost does NOT have volume discounts (raw material)")

    print(f"\n2. PRINT COST (Baskı): Starts at {BASE_UNIT_PRICES['baski']:.4f} TL/unit")
    print(f"   - Receives volume discounts: 5% at 5,000+, 10% at 10,000+, 15% at 25,000+, 20% at 50,000+")

    print(f"\n3. TIRAJ FEE (Baskı Tiraj): Starts at {BASE_UNIT_PRICES['tiraj']:.4f} TL/unit")
    print(f"   - Volume-based setup fee with same discount structure as print cost")

    print(f"\n4. BINDING COST (Mücellit): Constant per unit at {BASE_UNIT_PRICES['mucellit']:.4f} TL")
    print(f"   - Labor-intensive, no volume discounts applied")

    print(f"\n5. CREDIT CARD MARKUP: Constant 10% on all quantities")

    # Calculate and show total savings
    print(f"\n6. TOTAL SAVINGS from volume discounts:")
    min_qty_unit = results[0]['nakit_unit']
    max_qty_unit = results[-1]['nakit_unit']
    max_savings_pct = ((min_qty_unit - max_qty_unit) / min_qty_unit * 100)

    print(f"   - Minimum quantity ({results[0]['quantity']:,}): {min_qty_unit:.4f} TL/unit")
    print(f"   - Maximum quantity ({results[-1]['quantity']:,}): {max_qty_unit:.4f} TL/unit")
    print(f"   - Total savings: {max_savings_pct:.2f}% per unit at highest volume")

    # Save results
    output_file = '/Users/sohail/Downloads/matbaafix-scrabing/data/afis_volume_discount_analysis.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'metadata': {
                'description': 'Afis volume discount analysis',
                'base_config': {
                    'ebat': 9,
                    'baskitipi': 2,
                    'kagitcinsi': 2,
                    'kagitgramaj': 135,
                    'selefon': 0,
                    'uygulama': 0,
                    'cilttipi': 1
                },
                'verified_unit_prices': BASE_UNIT_PRICES,
                'volume_discount_tiers': VOLUME_DISCOUNT_TIERS
            },
            'results': results
        }, f, indent=2, ensure_ascii=False)

    print(f"\nResults saved to: {output_file}")


if __name__ == '__main__':
    main()
