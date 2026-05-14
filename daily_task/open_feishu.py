import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

print("=== 打开飞书表格 ===")

# Step 1: Activate Edge
windows = gw.getWindowsWithTitle('Microsoft Edge')
for w in windows:
    if w.width >= 1900:
        w.activate()
        break
time.sleep(1)

# Step 2: Open new tab
print("Opening new tab...")
pyautogui.hotkey('ctrl', 't')
time.sleep(1)

# Step 3: Select address bar and type URL
print("Selecting address bar...")
pyautogui.hotkey('ctrl', 'l')
time.sleep(0.5)

# Type the Feishu URL
print("Typing Feishu URL...")
pyautogui.typewrite('https://my.feishu.cn/wiki/AFIfwiufJiKqijk40SsciVVhnEb', interval=0.02)
pyautogui.press('enter')
time.sleep(12)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/feishu_v2_s0.png')

print("=== 完成 ===")
