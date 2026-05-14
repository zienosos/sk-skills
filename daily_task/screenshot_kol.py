import subprocess
import time
import os
from PIL import ImageGrab

# Open Excel file
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
full_path = os.path.join(excel_path, files[0])
print(f"Opening: {files[0]}")

os.startfile(full_path)
time.sleep(5)

# Use keyboard to switch to KOL sheet (Ctrl+PageDown or click)
import win32api, win32con, win32gui, win32ui

# Find Excel window
def find_excel_window():
    hwnd = win32gui.FindWindow("XLMAIN", None)
    if hwnd:
        return hwnd
    # Try alternative class name
    hwnd = win32gui.FindWindow(" Opusapp", None)
    return hwnd

hwnd = find_excel_window()
if hwnd:
    print(f"Found Excel window: {hwnd}")
    win32gui.SetForegroundWindow(hwnd)
    time.sleep(1)
    
    # Send Ctrl+PageDown to switch sheets
    win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
    win32api.keybd_event(win32con.VK_NEXT, 0, 0, 0)  # PageDown
    win32api.keybd_event(win32con.VK_NEXT, 0, win32con.KEYEVENTF_KEYUP, 0)
    win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
    time.sleep(2)
else:
    print("Excel window not found")

# Screenshot
screenshot = ImageGrab.grab()
screenshot.save(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\excel_kol_sheet.png")
print("KOL sheet screenshot saved!")

# Close Excel
os.system("taskkill /F /IM WPS.EXE 2>nul || taskkill /F /IM EXCEL.EXE 2>nul")
print("Done!")
