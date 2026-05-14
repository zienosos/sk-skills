# -*- coding: utf-8 -*-
import pandas as pd
import sys
import os

# Set encoding
sys.stdout.reconfigure(encoding='utf-8')

file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"
print(f"File exists: {os.path.exists(file_path)}")
print(f"File size: {os.path.getsize(file_path)}")

# Read with openpyxl
xl = pd.ExcelFile(file_path, engine='openpyxl')
print(f"\nSheets: {xl.sheet_names}")

# Find the sheet with individual CC data
for sheet in xl.sheet_names:
    df = pd.read_excel(file_path, sheet_name=sheet, engine='openpyxl', header=None)
    # Look for sheet with 02组/03组 or GMV data
    first_col = df.iloc[:5, 0].astype(str).tolist()
    if any('02' in str(x) or '03' in str(x) for x in first_col):
        print(f"\n=== Found data sheet: {sheet} ===")
        print(df.head(30).to_string())
        break
