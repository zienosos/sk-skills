# -*- coding: utf-8 -*-
import pandas as pd

file_path = r"C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx"

# Read Sheet6 which has main data
df = pd.read_excel(file_path, sheet_name='Sheet6', engine='openpyxl', header=None)
print(f"Shape: {df.shape}")

# Print all rows with data
for i in range(len(df)):
    row = df.iloc[i].tolist()
    if any(str(c) != 'nan' and str(c) != '' for c in row):
        print(f"Row {i}: {row}")
