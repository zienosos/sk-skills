import subprocess
import time
import os
from PIL import Image, ImageGrab

# Find Excel file
excel_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output"
files = [f for f in os.listdir(excel_path) if f.endswith('.xlsx') and '港澳' in f]
if not files:
    print("No Excel file found")
    exit()

full_path = os.path.join(excel_path, files[0])
print(f"Opening: {files[0]}")

# Try to open with default app
os.startfile(full_path)
time.sleep(5)

# Grab screenshot
screenshot = ImageGrab.grab()
screenshot.save(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\excel_screenshot.png")
print("Screenshot saved!")

# Close Excel - find process
import psutil
for proc in psutil.process_iter(['pid', 'name', 'windows']):
    if 'excel' in proc.info['name'].lower():
        print(f"Closing Excel (PID: {proc.info['pid']})")
        proc.kill()
        break

print("Done!")
