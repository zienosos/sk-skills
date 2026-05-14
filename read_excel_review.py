import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_excel(r'C:\Users\wangzengzeng\.openclaw\media\outbound\2a2c1616-3ce4-4e8f-8b99-309b47c5f10c.xlsx')

print('='*80)
print('Columns:', df.columns.tolist())
print('='*80)

for i, row in df.head(10).iterrows():
    print(f"\n--- Row {i+1} ---")
    for col in df.columns:
        val = row[col]
        if pd.notna(val):
            print(f"  {col}: {val}")
