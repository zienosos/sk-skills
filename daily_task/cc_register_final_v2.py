import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

print("=== CC深服注册 - 第三步：完成注册 ===")

# Step 1: Activate the browser with the registration page
windows = gw.getWindowsWithTitle('Microsoft Edge')
for w in windows:
    if w.width >= 1900:
        w.activate()
        break
time.sleep(2)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_final_s0.png')

# Step 2: Wait for the registration page to load and click the registration button
print("Step 1: Looking for registration button...")
time.sleep(8)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_final_s1.png')

# Step 3: Try to find and click the "0元领取" or registration button
print("Step 2: Looking for registration form...")

# Take another screenshot after waiting
time.sleep(5)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/reg_final_s2.png')

print("=== 完成，请查看截图确认注册状态 ===")
