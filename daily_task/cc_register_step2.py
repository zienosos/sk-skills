import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

print("=== CC深服注册 - 第二步：填入飞书表格 ===")

# Step 1: Activate Edge
windows = gw.getWindowsWithTitle('Microsoft Edge')
for w in windows:
    if w.width >= 1900:
        w.activate()
        break
time.sleep(1)

# Step 2: Open the Feishu wiki table
print("Step 1: Open Feishu wiki table...")
pyautogui.hotkey('ctrl', 't')
time.sleep(1)
pyautogui.typewrite('https://my.feishu.cn/wiki/AFIfwiufJiKqijk40SsciVVhnEb', interval=0.02)
pyautogui.press('enter')
time.sleep(10)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step2_s0.png')

# Step 3: Click on cell A1 (or next empty cell) to enter the user ID
print("Step 2: Click on cell A1...")
pyautogui.click(200, 300)  # Approximate position for first cell in column A
time.sleep(2)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step2_s1.png')

# Step 4: Type the platform user ID
print("Step 3: Type platform user ID 3026799009...")
pyautogui.typewrite('3026799009', interval=0.08)
time.sleep(2)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/step2_s2.png')

print("=== 完成！请确认表格内容，然后我将点击B列链接 ===")
print("表格填好了吗？如果好了请告诉我，我继续点击注册链接。")
