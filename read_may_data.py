# -*- coding: utf-8 -*-
import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"

# Read the "2026年5月" sheet
df = pd.read_excel(file_path, sheet_name='2026年5月', engine='openpyxl', header=None)
print(f"Shape: {df.shape}")
print("\n=== First 30 rows ===")
print(df.head(30).to_string())
