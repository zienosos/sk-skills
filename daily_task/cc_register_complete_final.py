import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.3

print("=== CC深服注册 - 点击领取按钮 ===")

# Activate browser
windows = gw.getWindowsWithTitle('Microsoft Edge')
for w in windows:
    if w.width >= 1900:
        w.activate()
        break
time.sleep(2)

# Click the "0元领取思维美术大礼包" button
# The button appears to be in the center-bottom of the promotion page
print("Clicking 0元领取 button...")
pyautogui.click(960, 650)  # Approximate position of the button
time.sleep(3)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s1.png')

# Wait for form to appear
print("Waiting for form to appear...")
time.sleep(5)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s2.png')

# Now fill in the form - need to change region code and enter phone
print("Filling in phone number...")

# Click on the region code selector (dropdown showing +86 usually)
pyautogui.click(800, 400)  # Approximate position of region selector
time.sleep(1)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s3.png')

# Select +852
print("Selecting +852...")
pyautogui.press('8')
pyautogui.press('5')
pyautogui.press('2')
time.sleep(1)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s4.png')

# Enter phone number
print("Entering phone number 94198222...")
pyautogui.typewrite('94198222', interval=0.1)
time.sleep(1)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s5.png')

# Click submit button
print("Clicking submit button...")
pyautogui.click(960, 500)  # Approximate submit button position
time.sleep(5)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/complete_s6.png')

print("=== 注册完成！请查看最终结果 ===")
