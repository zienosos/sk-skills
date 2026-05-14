# -*- coding: utf-8 -*-
import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"
df = pd.read_excel(file_path, sheet_name='2026年5月', engine='openpyxl', header=None)

# Print column indices for row 2 (team data)
print("=== Row 2 (03组) ===")
for i, val in enumerate(df.iloc[2]):
    if pd.notna(val) and val != '':
        print(f"Col {i}: {val}")

print("\n=== Row 3 (02组) ===")
for i, val in enumerate(df.iloc[3]):
    if pd.notna(val) and val != '':
        print(f"Col {i}: {val}")

print("\n=== Row 4 (整体) ===")
for i, val in enumerate(df.iloc[4]):
    if pd.notna(val) and val != '':
        print(f"Col {i}: {val}")
