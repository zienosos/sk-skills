import pandas as pd, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'

# Sheet1 (4) all rows
print('=== Sheet1(4) all rows ===')
df4 = pd.read_excel(f, sheet_name='Sheet1 (4)', header=1, nrows=15)
print(df4[['姓名','底线基准','当月单量目标','当前单量','当月GMV目标','当月GMV','ASP','提成']].to_string())
