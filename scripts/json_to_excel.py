#!/usr/bin/env python3
"""Convert matbaafix JSON to Excel"""

import json
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Load the JSON
with open('matbaafix_all_products.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Create Excel file
wb = Workbook()
wb.remove(wb.active)  # Remove default sheet

# Sheet 1: Product Summary
ws1 = wb.create_sheet("Product Summary")
ws1.append(["#", "Product (TR)", "Product (EN)", "Hesap ID", "URL", "Form Fields Count", "Field Names"])
for cell in ws1[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

for product in data['products']:
    field_names = ', '.join(list(product['form_fields'].keys())[:5])
    if len(product['form_fields']) > 5:
        field_names += f"... (+{len(product['form_fields']) - 5} more)"
    ws1.append([
        product['id'],
        product['name_tr'],
        product.get('name_en', ''),
        product['hesap_param'],
        f"https://www.matbafix.com/{product['url']}",
        len(product['form_fields']),
        field_names
    ])

# Adjust column widths
ws1.column_dimensions['A'].width = 5
ws1.column_dimensions['B'].width = 20
ws1.column_dimensions['C'].width = 20
ws1.column_dimensions['E'].width = 40
ws1.column_dimensions['G'].width = 50

# Sheet 2: All Form Fields
ws2 = wb.create_sheet("All Form Fields")
ws2.append(["Product ID", "Product", "Field Name", "Field Type", "Options Count", "Options"])
for cell in ws2[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

for product in data['products']:
    for field_name, field_data in product['form_fields'].items():
        if field_data.get('type') == 'select':
            options = field_data.get('options', [])
            opt_count = len(options)
            opts_str = '; '.join([f"{o['value']}:{o['label']}" for o in options[:3]])
            if opt_count > 3:
                opts_str += f"... (+{opt_count - 3} more)"
        else:
            opts_str = field_data.get('placeholder', field_data.get('type', 'text'))
            opt_count = 1

        ws2.append([
            product['id'],
            product['name_tr'],
            field_name,
            field_data.get('type', 'text'),
            opt_count,
            opts_str
        ])

ws2.column_dimensions['A'].width = 12
ws2.column_dimensions['B'].width = 18
ws2.column_dimensions['C'].width = 20
ws2.column_dimensions['F'].width = 60

# Sheet 3: Dropdown Options (Detailed)
ws3 = wb.create_sheet("Dropdown Options")
ws3.append(["Product", "Field Name", "Value", "Label"])
for cell in ws3[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

for product in data['products']:
    for field_name, field_data in product['form_fields'].items():
        if field_data.get('type') == 'select':
            for option in field_data.get('options', []):
                ws3.append([
                    product['name_tr'],
                    field_name,
                    option.get('value', ''),
                    option.get('label', '')
                ])

ws3.column_dimensions['A'].width = 20
ws3.column_dimensions['B'].width = 25
ws3.column_dimensions['C'].width = 10
ws3.column_dimensions['D'].width = 40

# Sheet 4: Field Dependencies
# Load dependencies
try:
    with open('matbaafix_dependencies.json', 'r', encoding='utf-8') as f:
        dep_data = json.load(f)

    ws4 = wb.create_sheet("Field Dependencies")
    ws4.append(["Product", "Initially Disabled Fields", "Trigger Fields"])
    for cell in ws4[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")

    for product in dep_data['products']:
        disabled = ', '.join(product['dependencies']['initially_disabled'])
        triggers = ', '.join([t for t in product['dependencies']['trigger_fields'] if not t.startswith('.') and t not in ['input', 'select']])
        ws4.append([
            product['name_tr'],
            disabled,
            triggers
        ])

    ws4.column_dimensions['A'].width = 20
    ws4.column_dimensions['B'].width = 60
    ws4.column_dimensions['C'].width = 30
except:
    pass

# Save
filename = 'Matbaafix_Products_Analysis.xlsx'
wb.save(filename)
print(f"✓ Created {filename}")
print(f"  - Sheet 1: Product Summary ({len(data['products'])} products)")
print(f"  - Sheet 2: All Form Fields")
print(f"  - Sheet 3: Dropdown Options (detailed)")
print(f"  - Sheet 4: Field Dependencies")
