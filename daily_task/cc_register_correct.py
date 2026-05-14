import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

print("=== CC深服注册 - 正确流程 ===")

# Step 1: Activate Edge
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

# Step 2: Open new tab and navigate to URL
print("Step 2: Navigate to user query page...")
pyautogui.hotkey('ctrl', 't')
time.sleep(1)
pyautogui.typewrite('https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery', interval=0.02)
pyautogui.press('enter')
time.sleep(10)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/correct_s0.png')

# Step 3: Click 用户管理 to expand (position slightly lower in the menu)
print("Step 3: Click 用户管理...")
pyautogui.click(75, 200)
time.sleep(2)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/correct_s1.png')

# Step 4: Click 用户查询 (NOT 批量用户查询)
print("Step 4: Click 用户查询...")
# The 用户查询 item should be directly below 用户管理, around y=230-250
pyautogui.click(75, 235)
time.sleep(6)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/correct_s2.png')

# Step 5: Verify we're on the right page (should see 手机号 dropdown)
print("Step 5: Verify page loaded...")

# Step 6: Click on the input field next to 手机号 dropdown
print("Step 6: Click on phone input field...")
# The input field is to the right of the dropdown, around x=450-500, y=180-200
pyautogui.click(470, 195)
time.sleep(1)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/correct_s3.png')

# Step 7: Type phone number
print("Step 7: Type phone number...")
pyautogui.typewrite('52931866', interval=0.08)
time.sleep(1)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/correct_s4.png')

# Step 8: Click 查询 button
print("Step 8: Click 查询 button...")
# The button is to the right of input, blue colored
pyautogui.click(640, 195)
time.sleep(6)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/correct_s5.png')

print("=== 完成！查看correct_s5.png的结果 ===")
