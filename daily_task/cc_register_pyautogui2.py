import pyautogui
import time
import asyncio
from playwright.async_api import async_playwright

# Disable failsafe
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.3

def screenshot(name):
    pyautogui.screenshot().save(f'C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/{name}.png')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        await page.bring_to_front()
        
        print("=== Step 1: Navigate ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(8)
        
        # Use pyautogui to click 用户管理 and 用户查询
        print("=== Step 2: Click 用户管理 ===")
        pyautogui.click(70, 220)  # Approximate position
        time.sleep(2)
        screenshot("pya_s1")
        
        print("=== Step 3: Click 用户查询 ===")
        pyautogui.click(70, 260)  # Approximate position
        time.sleep(5)
        screenshot("pya_s2")
        
        print("=== Step 4: Fill phone number ===")
        # The form should now be visible. Use pyautogui to type
        pyautogui.click(400, 200)  # Click on input field
        time.sleep(1)
        pyautogui.typewrite('52931866', interval=0.1)
        time.sleep(2)
        screenshot("pya_s3")
        
        print("=== Step 5: Click search ===")
        pyautogui.click(550, 200)  # Click search button
        time.sleep(5)
        screenshot("pya_s4")
        
        print("=== Done ===")

asyncio.run(main())
