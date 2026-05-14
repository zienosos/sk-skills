# -*- coding: utf-8 -*-
import pandas as pd
import os

file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"

# Read the main performance sheet
xl = pd.ExcelFile(file_path, engine='openpyxl')
print(f"Sheets: {xl.sheet_names}")

# Read each sheet and look for the main data
for sheet in xl.sheet_names:
    df = pd.read_excel(file_path, sheet_name=sheet, engine='openpyxl', header=None)
    print(f"\n=== {sheet} ===")
    print(f"Shape: {df.shape}")
    # Print first 20 rows
    for i in range(min(20, len(df))):
        row = df.iloc[i].tolist()
        # Only print non-empty rows
        if any(str(c) != 'nan' and str(c) != '' for c in row):
            print(f"Row {i}: {row[:14]}")
