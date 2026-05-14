import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'

print('Loading workbook...')
wb = openpyxl.load_workbook(f, data_only=True, read_only=True)
print(f'Loaded. Sheets: {len(wb.sheetnames)}')

# Target sheets with individual daily data
for sname in wb.sheetnames:
    if '(4)' in sname or '(3)' in sname or 'Sheet1' in sname:
        ws = wb[sname]
        print(f'\n=== {sname} (rows={ws.max_row}) ===')
        count = 0
        for i, row in enumerate(ws.iter_rows(values_only=True)):
            if i > 15:
                break
            if any(v is not None for v in row):
                print(f'R{i}: ' + ' | '.join([str(x)[:10] if x else '' for x in row[:20]]))
                count += 1

wb.close()
