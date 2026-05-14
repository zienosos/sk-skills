# -*- coding: utf-8 -*-
import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"
df = pd.read_excel(file_path, sheet_name='2026年5月', engine='openpyxl', header=None)

# Print rows 14 onwards (individual CC data)
print("=== 个人达成排名 (Row 14+) ===")
for i in range(14, min(50, len(df))):
    row = df.iloc[i]
    if pd.notna(row[1]) and str(row[1]) != 'nan':
        print(f"Row {i}: {row[0]}, {row[1]}, {row[2]}, 单量:{row[5]}, GMV:{row[10]}, 达成率:{row[6]}, GMV达成率:{row[11]}")
