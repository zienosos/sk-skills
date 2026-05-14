import pandas as pd, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'

# header=12 means use row 13 (0-indexed) as header
df = pd.read_excel(f, sheet_name='2026年5月', header=12)
print('Columns:', list(df.columns)[:10])
print('Row0:', df.iloc[0].tolist()[:10])
print('Row1:', df.iloc[1].tolist()[:10])
