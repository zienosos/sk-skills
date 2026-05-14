import pyautogui
import time

# Disable failsafe
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.3

def screenshot(name):
    pyautogui.screenshot().save(f'C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/{name}.png')

print("=== CC深服注册自动化 ===")

# Step 1: Find and activate the correct Edge window
print("Step 1: Activating Edge window...")
windows = pyautogui.getWindowsWithTitle('Microsoft Edge')
for w in windows:
    if w.width >= 1900 and w.height >= 1000:
        w.activate()
        time.sleep(1)
        print(f"  Activated: {w.left},{w.top} {w.width}x{w.height}")
        break

screenshot("reg_s1")

# Step 2: Navigate to user query page
print("Step 2: Navigating to user query page...")
pyautogui.hotkey('ctrl', 't')
time.sleep(1)
pyautogui.typewrite('https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery', interval=0.03)
pyautogui.press('enter')
time.sleep(8)
screenshot("reg_s2")

# Step 3: Click 用户管理 menu to expand
print("Step 3: Clicking 用户管理 menu...")
# Menu is typically on the left side, around x=50-100, y=200-300
pyautogui.click(x=70, y=220)
time.sleep(2)
screenshot("reg_s3")

# Step 4: Click 用户查询
print("Step 4: Clicking 用户查询...")
pyautogui.click(x=70, y=250)
time.sleep(5)
screenshot("reg_s4")

# Step 5: Find and fill the phone input
print("Step 5: Filling phone number...")
# The phone input should be somewhere in the main content area
# Try to click and type
pyautogui.click(x=300, y=200)
time.sleep(1)
pyautogui.typewrite('52931866', interval=0.1)
time.sleep(2)
screenshot("reg_s5")

# Step 6: Click search/query button
print("Step 6: Clicking search button...")
pyautogui.click(x=500, y=200)
time.sleep(3)
screenshot("reg_s6")

# Step 7: Look for user ID in the results
print("Step 7: Checking results...")
# Try clicking in the main content area to see if there's a result
pyautogui.click(x=400, y=400)
time.sleep(2)
screenshot("reg_s7")

print("=== Script completed ===")
print("Please check the screenshots and tell me the platform user ID")
