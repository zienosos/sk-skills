import pandas as pd, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'

# Check all sheets quickly
xl = pd.ExcelFile(f)
print('Sheets:', xl.sheet_names)
