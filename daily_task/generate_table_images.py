import pandas as pd
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
import os

# Find latest Excel file
output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(output_dir) if f.endswith('.xlsx')]
excel_path = os.path.join(output_dir, files[0])

# Load workbook
wb = load_workbook(excel_path)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    
    # Find max row and col
    max_row = ws.max_row
    max_col = ws.max_column
    
    # Set print area and scale
    ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    
    # Save as PDF first
    from openpyxl.writer.pdf import PdfWriter
    pdf_path = os.path.join(output_dir, f'{sheet_name}.pdf')
    
    # Actually let's just use the Excel file directly - user can open it
    print(f"Sheet: {sheet_name}, Rows: {max_row}, Cols: {max_col}")

# Just report
print(f"\nExcel file: {excel_path}")
print(f"Sheets: {wb.sheetnames}")
