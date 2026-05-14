import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.3

print("=== CC深服注册 - 完成注册 ===")

# Find and activate the browser window with the registration page
windows = gw.getWindowsWithTitle('market-h5')
if not windows:
    # Try generic Edge
    for w in gw.getWindowsWithTitle('Microsoft Edge'):
        if w.width >= 1900:
            w.activate()
            break
else:
    windows[0].activate()

time.sleep(3)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step3_s0.png')

# Look for the form - click on the page to focus
print("Looking for registration form...")

# Scroll down if needed
pyautogui.scroll(-3)
time.sleep(1)

# Look for the form inputs - typically in center of page
# The registration form should have:
# 1. A dropdown/selector for region code (+852)
# 2. An input for phone number
# 3. A button "0元立即免费领"

# Click roughly in the center where the form usually appears
pyautogui.click(960, 400)  # Approximate center
time.sleep(1)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step3_s1.png')

# Try Tab to navigate to form fields
pyautogui.press('tab')
time.sleep(0.5)
pyautogui.press('tab')
time.sleep(0.5)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step3_s2.png')

print("=== 请查看step3截图确认表单状态 ===")
