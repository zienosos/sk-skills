import subprocess
import time
import os
from PIL import ImageGrab
import win32api, win32con, win32gui

# Close all Excel/WPS first
os.system("taskkill /F /IM WPS.EXE 2>nul")
os.system("taskkill /F /IM ET.EXE 2>nul")  # WPS uses ET for spreadsheets
time.sleep(2)

# Find Excel file
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
full_path = os.path.join(excel_path, files[0])
print(f"Opening: {files[0]}")

# Open
os.startfile(full_path)
time.sleep(6)

# Find window
hwnd = win32gui.FindWindow("XLMAIN", None)
if not hwnd:
    hwnd = win32gui.FindWindow("Opusapp", None)
if not hwnd:
    hwnd = win32gui.FindWindow("快逸表格", None)  # WPS Chinese name

if hwnd:
    print(f"Found window: {hwnd}")
    win32gui.SetForegroundWindow(hwnd)
    time.sleep(1)
    
    # Switch to KOL sheet - Ctrl+PageDown
    win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
    win32api.keybd_event(win32con.VK_NEXT, 0, 0, 0)
    win32api.keybd_event(win32con.VK_NEXT, 0, win32con.KEYEVENTF_KEYUP, 0)
    win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
    time.sleep(2)
    
    # Screenshot
    screenshot = ImageGrab.grab()
    screenshot.save(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\excel_kol_clean.png")
    print("KOL screenshot saved!")
else:
    print("Window not found")

# Close
time.sleep(1)
os.system("taskkill /F /IM WPS.EXE 2>nul")
os.system("taskkill /F /IM ET.EXE 2>nul")
print("Done!")
