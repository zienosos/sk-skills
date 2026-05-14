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

# Step 2: Open new tab and go to Feishu
print("Opening Feishu wiki...")
pyautogui.hotkey('ctrl', 't')
time.sleep(1.5)
pyautogui.typewrite('https://my.feishu.cn/wiki/AFIfwiufJiKqijk40SsciVVhnEb', interval=0.03)
pyautogui.press('enter')
time.sleep(12)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/feishu_s0.png')

print("=== 请查看截图确认是否打开了飞书表格 ===")
