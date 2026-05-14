import pyautogui
import time
import asyncio
from playwright.async_api import async_playwright

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.15

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
    # Now use pyautogui to interact with the already-open browser
    print("Step 1: Use pyautogui to navigate...")
    
    # First check current state
    pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/hybrid_s0.png')
    
    # The page should already be on the user query with form visible
    # Let's click on the input field at approximately x=420, y=220 (next to 手机号 dropdown)
    print("Step 2: Click on phone input field...")
    pyautogui.click(420, 220)
    time.sleep(0.5)
    
    print("Step 3: Type phone number...")
    pyautogui.typewrite('52931866', interval=0.05)
    time.sleep(1)
    
    pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/hybrid_s1.png')
    
    print("Step 4: Click 查询 button...")
    # Click the blue 查询 button at approximately x=600, y=220
    pyautogui.click(600, 220)
    time.sleep(5)
    
    pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/hybrid_s2.png')
    
    print("Step 5: Looking for user ID in the results...")
    # Try to read the screen using pyautogui screenshot
    
    print("Done! Check hybrid_s2.png for results")

asyncio.run(main())
