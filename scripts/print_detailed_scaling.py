import json
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(SCRIPT_DIR) == 'scripts':
    DATA_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..', 'data'))
    DOCS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, '..', 'docs'))
else:
    DATA_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, 'data'))
    DOCS_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, 'docs'))
    if not os.path.exists(DATA_DIR):
        DATA_DIR = SCRIPT_DIR
        DOCS_DIR = SCRIPT_DIR

in_path = os.path.join(DATA_DIR, 'all_products_pricing_results.json')
with open(in_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

results = data.get('results', [])

out_path = os.path.join(DOCS_DIR, 'MATBAAFIX_DETAILED_SCALING_TABLES.md')
with open(out_path, 'w', encoding='utf-8') as outf:
    outf.write("# Matbaafix Detailed Pricing Component Scaling Tables\n\n")
    outf.write("This document contains the breakdown of how each pricing component scales across different order quantities for all 16 analyzed products.\n\n")

    for r in results:
        if not r.get('success'):
            continue
        
        product = r['product']
        hesap_id = r['hesap_id']
        qty_effects = r.get('quantity_effects', [])
        if not qty_effects:
            continue
            
        outf.write(f"## Product: {product} (hesap={hesap_id})\n\n")
        
        # Get all unique component keys across all quantities
        exclude = {'genel_tutar', 'kkarti', 'nakit_tutar', 'kkarti_tutar'}
        component_keys = set()
        for q in qty_effects:
            component_keys.update(q['components'].keys())
        component_keys = sorted(list(component_keys - exclude))
        
        # Write table headers in Markdown
        outf.write("| Quantity | " + " | ".join(k for k in component_keys) + " | Total (Cash) |\n")
        outf.write("|---|" + "|".join("---" for k in component_keys) + "|---|\n")
        
        for q in qty_effects:
            qty = q['quantity']
            comps = q['components']
            outf.write(f"| {qty} | " + " | ".join(f"{comps.get(k, 0.0):.2f}" for k in component_keys) + f" | {q['total']:.2f} |\n")
        outf.write("\n---\n\n")

print(f"Scaling tables written to {out_path}")
