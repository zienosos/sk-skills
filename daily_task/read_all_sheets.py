import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
wb = openpyxl.load_workbook(f, data_only=True)

# Read Sheet1(3) and Sheet1(4) which seem to have individual performance
for sname in ['Sheet1 (3)', 'Sheet1 (4)']:
    if sname not in wb.sheetnames:
        continue
    ws = wb[sname]
    print(f'\n=== {sname} ===')
    for i in range(1, ws.max_row+1):
        row = [ws.cell(i,j).value for j in range(1, ws.max_column+1)]
        if any(v is not None for v in row):
            print(f'R{i}: ' + ' | '.join([str(x)[:12] if x else '' for x in row[:26]]))
