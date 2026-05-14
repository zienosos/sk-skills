import pandas as pd, sys, os
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'

# Check file mtime
mtime = os.path.getmtime(f)
import datetime
print(f'File mtime: {datetime.datetime.fromtimestamp(mtime)}')

# Try reading 现状 sheet
print('\n=== 现状 sheet ===')
try:
    df = pd.read_excel(f, sheet_name='现状', header=1, nrows=10)
    print(df.to_string())
except Exception as e:
    print(f'Error: {e}')

# Try Sheet1 (3) 
print('\n=== Sheet1 (3) ===')
try:
    df = pd.read_excel(f, sheet_name='Sheet1 (3)', header=1, nrows=12)
    print(df[['姓名','当月单量目标','当前单量','当月GMV目标','当月GMV']].to_string())
except Exception as e:
    print(f'Error: {e}')
