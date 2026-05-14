import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
wb = openpyxl.load_workbook(f, data_only=True)

ws = wb['2026年5月']
print('=== 2026年5月 ===')
for i in range(1, ws.max_row+1):
    row = [ws.cell(i,j).value for j in range(1, 19)]
    if any(v is not None for v in row):
        row_str = ' | '.join([str(x)[:15] if x else '' for x in row])
        print(f'R{i}: {row_str}')
