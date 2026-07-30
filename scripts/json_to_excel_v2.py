#!/usr/bin/env python3
"""Convert matbaafix JSON to Excel with dropdown menus"""

import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border
from openpyxl.worksheet.datavalidation import DataValidation

# Load the JSON
with open('matbaafix_all_products.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Create Excel file
wb = Workbook()
wb.remove(wb.active)  # Remove default sheet

# Sheet 1: Product Summary
ws1 = wb.create_sheet("Product Summary")
ws1.append(["#", "Product", "Hesap ID", "URL", "Fields Count", "Field Names (Dropdown)"])
for cell in ws1[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

# Row counter for dropdown
row_num = 2

for product in data['products']:
    # Get all field names for this product
    field_names = list(product['form_fields'].keys())

    ws1.append([
        product['id'],
        product['name_tr'],
        product['hesap_param'],
        f"https://www.matbafix.com/{product['url']}",
        len(product['form_fields']),
        ""  # Empty for dropdown
    ])

    # Create dropdown for field names
    if field_names:
        dv = DataValidation(
            type="list",
            formula1=f'"{",".join(field_names)}"',
            allow_blank=True
        )
        dv.add(f"F{row_num}")

    row_num += 1

# Adjust column widths
ws1.column_dimensions['A'].width = 5
ws1.column_dimensions['B'].width = 20
ws1.column_dimensions['C'].width = 10
ws1.column_dimensions['D'].width = 35
ws1.column_dimensions['E'].width = 12
ws1.column_dimensions['F'].width = 30

# Sheet 2: All Form Fields
ws2 = wb.create_sheet("All Form Fields")
ws2.append(["Product", "Field Name", "Field Type", "Options Count", "Options"])
for cell in ws2[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

for product in data['products']:
    for field_name, field_data in product['form_fields'].items():
        if field_data.get('type') == 'select':
            options = field_data.get('options', [])
            opt_count = len(options)
            opts_str = '; '.join([f"{o['value']}:{o['label']}" for o in options[:2]])
            if opt_count > 2:
                opts_str += f"... (+{opt_count - 2} more)"
        else:
            opts_str = field_data.get('placeholder', field_data.get('type', 'text'))
            opt_count = 1

        ws2.append([
            product['name_tr'],
            field_name,
            field_data.get('type', 'text'),
            opt_count,
            opts_str
        ])

ws2.column_dimensions['A'].width = 18
ws2.column_dimensions['B'].width = 20
ws2.column_dimensions['E'].width = 50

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

ws3.column_dimensions['A'].width = 18
ws3.column_dimensions['B'].width = 20
ws3.column_dimensions['D'].width = 40

# Sheet 4: Field Dependencies
try:
    with open('matbaafix_dependencies.json', 'r', encoding='utf-8') as f:
        dep_data = json.load(f)

    ws4 = wb.create_sheet("Field Dependencies")
    ws4.append(["Product", "Disabled Fields", "Trigger Fields"])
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

    ws4.column_dimensions['A'].width = 18
    ws4.column_dimensions['B'].width = 60
    ws4.column_dimensions['C'].width = 25
except:
    pass

# Save
filename = 'Matbaafix_Products_Analysis.xlsx'
wb.save(filename)
print(f"✓ Updated {filename}")
print(f"  - Sheet 1: Product Summary with Field Dropdowns")
print(f"  - Sheet 2: All Form Fields")
print(f"  - Sheet 3: Dropdown Options (detailed)")
print(f"  - Sheet 4: Field Dependencies")
