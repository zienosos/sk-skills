import win32com.client
import win32clipboard
import os
import time
from PIL import Image
import io

def save_clipboard_image(path):
    """Get image from clipboard and save"""
    win32clipboard.OpenClipboard()
    try:
        if win32clipboard.IsClipboardFormatAvailable(win32clipboard.CF_DIB):
            data = win32clipboard.GetClipboardData(win32clipboard.CF_DIB)
            # Convert DIB to image
            import struct
            # DIB header: 40 bytes BITMAPINFOHEADER
            # Get dimensions
            header = struct.unpack('<iiiHHIIIIIii', data[:40])
            width = header[1]
            height = header[2]
            # Create PIL Image from DIB data
            img = Image.frombytes('RGB', (width, height), data[40:], 'raw', 'BGRX', 0, 1)
            img = img.transpose(Image.FLIP_TOP_BOTTOM)
            img.save(path, 'PNG')
            print(f"Saved: {path}")
            return True
        elif win32clipboard.IsClipboardFormatAvailable(win32clipboard.CF_BITMAP):
            bitmap = win32clipboard.GetClipboardData(win32clipboard.CF_BITMAP)
            # Convert to image
            # ... 
    except Exception as e:
        print(f"Clipboard error: {e}")
    finally:
        win32clipboard.CloseClipboard()
    return False

# Find Excel file
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
full_path = os.path.join(excel_path, files[0])
print(f"Opening: {files[0]}")

# Start Excel
excel = win32com.client.Dispatch("Excel.Application")
excel.Visible = True
excel.DisplayAlerts = False

# Open workbook
wb = excel.Workbooks.Open(os.path.abspath(full_path))

# Process each sheet
output_dir = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
sheet_names = ['海外投放', 'KOL']

for i, sheet_name in enumerate(sheet_names, 1):
    print(f"\nProcessing: {sheet_name}")
    ws = wb.Sheets(sheet_name)
    ws.Activate()
    
    # Select used range
    ws.UsedRange.Select()
    
    # Copy as picture (selection -> copy picture)
    ws.Select()
    ws.UsedRange.CopyPicture(Appearance=1, Format=2)  # 1=xlScreen, 2=xlBitmap
    
    time.sleep(0.5)
    
    # Paste to capture
    ws.Paste()
    
    # Save clipboard image
    output_path = os.path.join(output_dir, f"{sheet_name}_image.png")
    save_clipboard_image(output_path)
    
    time.sleep(0.5)

# Close
wb.Close(SaveChanges=False)
excel.Quit()

print("\nDone!")
