import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'

print('Reading Sheet1(3)...')
df = pd.read_excel(f, sheet_name='Sheet1 (3)', header=1, nrows=20)
print(df.to_string())
