import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

print("=== CC深服注册 - 重新尝试 ===")

# Step 1: Activate Edge
windows = gw.getWindowsWithTitle('Microsoft Edge')
for w in windows:
    if w.width >= 1900:
        w.activate()
        break
time.sleep(1)

# Step 2: Make sure we're on the right page
pyautogui.hotkey('ctrl', 't')
time.sleep(1)
pyautogui.typewrite('https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery', interval=0.02)
pyautogui.press('enter')
time.sleep(10)

# Step 3: Click 用户管理
pyautogui.click(75, 200)
time.sleep(2)

# Step 4: Click 用户查询
pyautogui.click(75, 235)
time.sleep(6)

# Step 5: Click exactly on the input field
print("Clicking on input field...")
pyautogui.click(460, 190)
time.sleep(1)

# Step 6: Triple-click to select all, then type
pyautogui.hotkey('ctrl', 'a')
time.sleep(0.3)
pyautogui.typewrite('52931866', interval=0.1)
time.sleep(2)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/try2_s1.png')

# Step 7: Press Enter instead of clicking button
print("Pressing Enter to search...")
pyautogui.press('enter')
time.sleep(8)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/try2_s2.png')

print("=== Done ===")
