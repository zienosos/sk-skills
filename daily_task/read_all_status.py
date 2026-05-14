import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
wb = openpyxl.load_workbook(f, data_only=True)

# Check 现状(2) sheet - likely a more recent snapshot
for sheet_name in ['现状(2)', '现状']:
    ws = wb[sheet_name]
    print(f'\n=== Sheet: {sheet_name} ===')
    for i in range(1, min(15, ws.max_row+1)):
        row = [ws.cell(i,j).value for j in range(1, min(23, ws.max_column+1))]
        if any(v is not None for v in row):
            print(f'R{i}: ' + ' | '.join([str(x)[:12] if x else '' for x in row]))
