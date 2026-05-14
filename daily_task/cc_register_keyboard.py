import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

print("=== CC深服注册 - 使用键盘导航 ===")

# Step 1: Activate Edge and navigate to the page
print("Step 1: Activating Edge...")
windows = gw.getWindowsWithTitle('Microsoft Edge')
edge_win = None
for w in windows:
    if w.width >= 1900:
        edge_win = w
        break

if edge_win:
    edge_win.activate()
    time.sleep(1)
    print(f"  Activated: {edge_win.title}")

# Step 2: Open new tab and navigate
print("Step 2: Opening new tab with URL...")
pyautogui.hotkey('ctrl', 't')
time.sleep(1)
pyautogui.typewrite('https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery', interval=0.02)
pyautogui.press('enter')
time.sleep(10)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/keyboard_s0.png')

# Step 3: Click on 用户管理 to expand
print("Step 3: Click 用户管理...")
pyautogui.click(80, 230)
time.sleep(2)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/keyboard_s1.png')

# Step 4: Click on 用户查询
print("Step 4: Click 用户查询...")
pyautogui.click(80, 260)
time.sleep(6)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/keyboard_s2.png')

# Step 5: Use Tab key to navigate to the input field
print("Step 5: Navigate with Tab to input field...")
# Press Tab multiple times to get to the input field
for i in range(8):
    pyautogui.press('tab')
    time.sleep(0.3)

time.sleep(1)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/keyboard_s3.png')

# Step 6: Type the phone number
print("Step 6: Type phone number...")
pyautogui.typewrite('52931866', interval=0.08)
time.sleep(2)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/keyboard_s4.png')

# Step 7: Press Enter to search
print("Step 7: Press Enter to search...")
pyautogui.press('enter')
time.sleep(6)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/keyboard_s5.png')

print("=== 完成 ===")
