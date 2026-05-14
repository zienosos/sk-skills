import pyautogui
import time
import sys

# Disable failsafe
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.3

def screenshot(name):
    pyautogui.screenshot().save(f'C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/{name}.png')

# Step 1: Activate Edge and navigate to the correct URL
print("Step 1: Activating Edge...")
windows = pyautogui.getWindowsWithTitle('Microsoft Edge')
for w in windows:
    if w.width == 1936 and w.height == 1056:
        w.activate()
        break
time.sleep(2)
screenshot("desktop_s1")

# Step 2: Open new tab with Ctrl+T and navigate to the URL
print("Step 2: Opening new tab...")
pyautogui.hotkey('ctrl', 't')
time.sleep(1)

print("Step 3: Typing URL...")
# Type the URL
url = "https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery"
pyautogui.typewrite(url, interval=0.05)
pyautogui.press('enter')
time.sleep(5)
screenshot("desktop_s2")

# Now we need to click on the user management menu and then user query
print("Step 4: Clicking user management menu...")

# Try to find and click the user management menu item
# The screen coordinates need to be determined

print("Script completed. Check screenshots.")
