import pandas as pd, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'

# Try different ways to read
df = pd.read_excel(f, sheet_name='2026年5月', header=11, skiprows=lambda x: x < 12)
print('skiprows result:')
print('Columns:', list(df.columns)[:10])
for _, r in df.head(3).iterrows():
    print(r.tolist()[:10])
