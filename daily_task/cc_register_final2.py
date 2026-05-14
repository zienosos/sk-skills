import pyautogui
import time
import asyncio
from playwright.async_api import async_playwright
import pygetwindow as gw

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

def screenshot(name):
    pyautogui.screenshot().save(f'C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/{name}.png')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        
        # Activate Edge window properly
        print("=== Activating Edge ===")
        windows = gw.getWindowsWithTitle('Microsoft Edge')
        for w in windows:
            if w.width >= 1900:
                w.activate()
                break
        time.sleep(2)
        
        # Take screenshot to verify
        screenshot("final2_s0")
        
        # The page should already be loaded with the search form
        # Let's use keyboard only - Tab to navigate to input, then type
        
        print("=== Navigate to input with Tab ===")
        # Press Tab multiple times to get to the input field
        await page.bring_to_front()
        await page.keyboard.press('Tab')
        time.sleep(0.3)
        await page.keyboard.press('Tab')
        time.sleep(0.3)
        await page.keyboard.press('Tab')
        time.sleep(0.3)
        
        # Now type the phone number
        print("=== Type phone number ===")
        await page.keyboard.type('52931866', delay=0.1)
        time.sleep(2)
        screenshot("final2_s1")
        
        # Press Enter to search
        print("=== Press Enter to search ===")
        await page.keyboard.press('Enter')
        time.sleep(5)
        screenshot("final2_s2")
        
        # Get page content
        page_text = await page.locator('body').text_content()
        print(f"Result: {page_text[:3000]}")
        
        print("=== Done ===")

asyncio.run(main())
