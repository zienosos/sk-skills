import win32com.client
import os
import time
import sys

# Find Excel file
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx')]
full_path = os.path.join(excel_path, files[0])

print(f"Opening: {files[0]}")

# Start Excel
excel = win32com.client.Dispatch("Excel.Application")
excel.Visible = True
excel.DisplayAlerts = False

# Open workbook
wb = excel.Workbooks.Open(os.path.abspath(full_path))

# Screenshot each sheet
output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"

for i, sheet_name in enumerate(wb.Sheets):
    print(f"Processing sheet: {sheet_name.Name}")
    ws = wb.Sheets(sheet_name.Name)
    ws.Activate()
    
    # Copy visible cells as picture
    ws.Cells.CopyPicture(Appearance=1, Format=2)  # 1=xlScreen, 2=xlBitmap
    
    # Paste
    ws.Paste()
    
    # Save selection as image
    output_path = os.path.join(output_dir, f"{sheet_name.Name}_table.png")
    
    # Use Excel's Export method
    selection = ws.Shapes(ws.Shapes.Count)
    if selection:
        selection.Copy()  # Copy to clipboard
        
    time.sleep(1)

# Save first sheet as PNG using clipboard
ws1 = wb.Sheets(1)
ws1.Activate()
ws1.Cells.CopyPicture(Appearance=1, Format=2)

# Create chart object from clipboard
import win32clipboard
win32clipboard.OpenClipboard()
if win32clipboard.IsClipboardFormatAvailable(win32clipboard.CF_DIB):
    print("Clipboard has image")
win32clipboard.CloseClipboard()

wb.Close(SaveChanges=False)
excel.Quit()

print("Done!")
