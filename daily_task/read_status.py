import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
wb = openpyxl.load_workbook(f, data_only=True)

ws = wb['现状']
print(f'Sheet: 现状, Rows: {ws.max_row}, Cols: {ws.max_column}')
for i in range(1, min(30, ws.max_row+1)):
    row = [ws.cell(i,j).value for j in range(1, min(23, ws.max_column+1))]
    if any(v is not None for v in row):
        row_str = ' | '.join([str(x)[:15] if x else '' for x in row])
        print(f'R{i}: {row_str}')
