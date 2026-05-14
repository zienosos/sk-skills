import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
wb = openpyxl.load_workbook(f, data_only=True)

# Check Sheet1 (3) which seems to be the most recent
ws = wb['Sheet1 (3)']
print(f'Sheet1 (3): Rows={ws.max_row}, Cols={ws.max_column}')
for i in range(1, 6):
    row = [ws.cell(i,j).value for j in range(1, min(27, ws.max_column+1))]
    if any(v is not None for v in row):
        print(f'R{i}: ' + ' | '.join([str(x)[:15] if x else '' for x in row]))
