import pandas as pd
import os

file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"

try:
    xl = pd.ExcelFile(file_path, engine='openpyxl')
    print(f"Sheets: {xl.sheet_names}")
    
    # Read all sheets
    for sheet in xl.sheet_names:
        df = pd.read_excel(file_path, sheet_name=sheet, engine='openpyxl', header=None)
        print(f"\n=== {sheet} ===")
        print(f"Shape: {df.shape}")
        # Print first few rows
        for i in range(min(5, len(df))):
            row = df.iloc[i].tolist()
            print(f"Row {i}: {row[:8]}")  # First 8 columns
except Exception as e:
    print(f"Error: {e}")
