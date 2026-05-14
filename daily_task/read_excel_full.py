import openpyxl
import codecs

wb = openpyxl.load_workbook(r'C:\Users\wangzengzeng\.openclaw\media\outbound\8d1b869b-966b-4624-a3a2-ae945db30f93.xlsx')

output = []
for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    output.append(f'=== Sheet: {sheet_name} ===')
    output.append(f'Max row: {ws.max_row}, Max col: {ws.max_column}')
    
    for row_idx, row in enumerate(ws.iter_rows(values_only=True), 1):
        row_data = []
        for cell in row:
            if cell is None:
                row_data.append('')
            elif isinstance(cell, float):
                row_data.append(f'{cell:.4f}' if cell < 1 else str(cell))
            else:
                row_data.append(str(cell))
        
        if any(v for v in row_data if v.strip()):
            output.append(f'Row {row_idx}: {"|".join(row_data[:20])}')

with open(r'C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\excel_output.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(output))
print('Done')
