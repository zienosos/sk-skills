import pandas as pd, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
df = pd.read_excel(f, sheet_name='2026年5月', header=11)
print('Columns:', list(df.columns))
print('Shape:', df.shape)
for _, r in df.iterrows():
    print(r.tolist()[:5])
    break
