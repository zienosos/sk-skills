import pyautogui
import time
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

print("=== CC深服注册 - 第一步查询平台用户ID ===")

# Step 1: Activate Edge window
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
else:
    print("  Edge window not found, opening new...")
    pyautogui.hotkey('win', 'r')
    time.sleep(0.5)
    pyautogui.typewrite('msedge https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery', interval=0.02)
    pyautogui.press('enter')
    time.sleep(8)

pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/pya_final_s0.png')

# Step 2: Click 用户管理 to expand menu
print("Step 2: Click 用户管理...")
pyautogui.click(70, 220)
time.sleep(2)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/pya_final_s1.png')

# Step 3: Click 用户查询
print("Step 3: Click 用户查询...")
pyautogui.click(70, 255)
time.sleep(5)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/pya_final_s2.png')

# Step 4: Click on the phone input field (next to 手机号 dropdown)
print("Step 4: Click phone input and type number...")
pyautogui.click(430, 220)
time.sleep(0.5)
pyautogui.typewrite('52931866', interval=0.05)
time.sleep(1)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/pya_final_s3.png')

# Step 5: Click 查询 button
print("Step 5: Click 查询...")
pyautogui.click(620, 220)
time.sleep(5)
pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/pya_final_s4.png')

print("=== 完成！请查看截图中的搜索结果 ===")
