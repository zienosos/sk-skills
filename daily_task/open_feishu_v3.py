import pyautogui
import time
import pygetwindow as gw
import pyperclip

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

print("=== 打开飞书表格 - v3 ===")

# Step 1: Copy URL to clipboard
url = "https://my.feishu.cn/wiki/AFIfwiufJiKqijk40SsciVVhnEb"
pyperclip.copy(url)
print(f"Copied URL to clipboard: {url}")

# Step 2: Activate Edge
windows = gw.getWindowsWithTitle('Microsoft Edge')
for w in windows:
    if w.width >= 1900:
        w.activate()
        break
time.sleep(1)

# Step 3: Open new tab
print("Opening new tab...")
pyautogui.hotkey('ctrl', 't')
time.sleep(1)

# Step 4: Select address bar and paste
print("Selecting address bar and pasting...")
pyautogui.hotkey('ctrl', 'l')
time.sleep(0.5)
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.5)
pyautogui.press('enter')
time.sleep(12)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/feishu_v3_s0.png')

print("=== 完成 ===")
