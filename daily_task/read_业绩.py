import openpyxl, sys, datetime
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
wb = openpyxl.load_workbook(f, data_only=True)

# Check 2026年5月 sheet - look for relevant data
ws = wb['2026年5月']
print('=== 2026年5月 (all rows) ===')
for i in range(1, ws.max_row+1):
    row = [ws.cell(i,j).value for j in range(1, min(19, ws.max_column+1))]
    if any(v is not None for v in row):
        print(f'Row {i}: ' + ' | '.join([str(x)[:12] if x else '' for x in row]))
