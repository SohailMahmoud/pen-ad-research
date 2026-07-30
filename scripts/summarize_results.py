import json

with open('all_products_pricing_results.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

results = data.get('results', [])

print("="*80)
print(f"{'Product':25} | {'Hesap ID':8} | {'Base Price':12} | {'Detailed Components'}")
print("="*80)

for r in results:
    if not r.get('success'):
        continue
    
    product = r['product']
    hesap_id = r['hesap_id']
    total = r['total']
    
    # Extract components keys (excluding genel_tutar, kkarti, Nakit, K.Karti, etc.)
    exclude = {'genel_tutar', 'kkarti', 'nakit_tutar', 'kkarti_tutar'}
    components = [k for k in r['components'].keys() if k not in exclude]
    components_str = ", ".join(components)
    
    print(f"{product:25} | {hesap_id:8} | {total:10.2f} TL | {components_str}")

print("\n" + "="*80)
print("QUANTITY SCALING BY PRODUCT")
print("="*80)

for r in results:
    if not r.get('success'):
        continue
    
    product = r['product']
    print(f"\n{product} (hesap={r['hesap_id']}):")
    
    qty_effects = r.get('quantity_effects', [])
    for q in qty_effects:
        qty = q['quantity']
        tot = q['total']
        print(f"  - Qty: {qty:>7} -> Total: {tot:>10.2f} TL (Per unit: {tot/qty:>7.4f} TL)")
