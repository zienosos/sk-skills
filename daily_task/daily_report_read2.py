import openpyxl, sys
sys.stdout.reconfigure(encoding='utf-8')
f = r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx'
wb = openpyxl.load_workbook(f, data_only=True)

# Find sheets that have today's data
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    # Check first few rows for date-like values
    for i in range(1, min(5, ws.max_row+1)):
        for j in range(1, min(10, ws.max_column+1)):
            val = ws.cell(i,j).value
            if val and ('05-11' in str(val) or '2026-05-11' in str(val) or '2026/5/11' in str(val)):
                print(f'Found date in Sheet: {sheet_name}, R{i}C{j}: {val}')
