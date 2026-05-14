import pyautogui
import time
import asyncio
from playwright.async_api import async_playwright

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.2

def screenshot(name):
    pyautogui.screenshot().save(f'C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/{name}.png')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0]
        await page.bring_to_front()
        
        # Check current URL
        print(f"Current URL: {page.url}")
        
        # The page should already be at user query with form visible
        # Let's use keyboard to fill the form
        
        # Click on the input field first (approximately in the form area)
        print("=== Click on input field ===")
        # The input is to the right of "手机号" dropdown, approximate position
        pyautogui.click(450, 200)
        time.sleep(1)
        screenshot("search_s1")
        
        # Type the phone number
        print("=== Type phone number ===")
        pyautogui.typewrite('52931866', interval=0.1)
        time.sleep(2)
        screenshot("search_s2")
        
        # Click search button
        print("=== Click search button ===")
        pyautogui.click(620, 200)
        time.sleep(5)
        screenshot("search_s3")
        
        # Get the result
        print("=== Get result ===")
        page_text = await page.locator('body').text_content()
        print(f"Result: {page_text[:3000]}")
        
        print("=== Done ===")

asyncio.run(main())
