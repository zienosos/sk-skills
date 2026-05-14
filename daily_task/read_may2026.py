import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
wb = openpyxl.load_workbook(f, data_only=True)

ws = wb['2026年5月']
print(f'Sheet: 2026年5月, Rows: {ws.max_row}, Cols: {ws.max_column}')
# Print first 5 rows to understand structure
for i in range(1, 6):
    row = [ws.cell(i,j).value for j in range(1, ws.max_column+1)]
    if any(v is not None for v in row):
        print(f'R{i}: ' + ' | '.join([str(x)[:12] if x else '' for x in row[:20]]))
