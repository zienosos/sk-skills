import openpyxl
import json

wb = openpyxl.load_workbook(r'C:\Users\wangzengzeng\.openclaw\media\outbound\8d1b869b-966b-4624-a3a2-ae945db30f93.xlsx')
print('Sheets:', wb.sheetnames)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    print(f'\n=== Sheet: {sheet_name} ===')
    print(f'Dimensions: {ws.dimensions}, Max row: {ws.max_row}, Max col: {ws.max_column}')
    for row_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
        if row_idx <= 10:
            print(f'Row {row_idx}:', list(row))
