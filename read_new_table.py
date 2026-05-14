import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

df = pd.read_excel(r'C:\Users\wangzengzeng\.openclaw\media\outbound\d166c706-5503-4eaf-a503-f1383d3aac61.xlsx')

print('='*80)
print('列名:')
for i, col in enumerate(df.columns):
    print(f'  {i+1}. {col}')

print('\n' + '='*80)
print(f'总行数: {len(df)}')

print('\n前3行数据:')
for i, row in df.head(3).iterrows():
    print(f'\n--- Row {i+1} ---')
    for col in df.columns:
        val = row[col]
        if pd.notna(val) and str(val).strip():
            val_str = str(val)[:100]
            print(f'  {col}: {val_str}')
