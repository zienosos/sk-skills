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
        page = context.pages[0]
        await page.bring_to_front()
        
        print("Step 1: Ensure on user query page...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(8)
        
        print("Step 2: Click 用户管理 to expand...")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.sub-menu-name');
                for (let item of items) {
                    if (item.textContent.includes('用户管理')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(1)
        
        print("Step 3: Click 用户查询...")
        await page.evaluate("""
            () => {
                const items = document.querySelectorAll('.sub-menu-name');
                for (let item of items) {
                    if (item.textContent.includes('用户查询') && !item.textContent.includes('用户管理')) {
                        item.click();
                        return;
                    }
                }
            }
        """)
        await asyncio.sleep(5)
        
        print("Step 4: Click on 手机号 input field and type number...")
        # Use pyautogui to click and type in the correct position
        # The input field is next to the "手机号" dropdown, approximately at x=400, y=200
        pyautogui.click(420, 220)
        time.sleep(0.5)
        pyautogui.typewrite('52931866', interval=0.05)
        time.sleep(1)
        
        print("Step 5: Click 查询 button...")
        # The 查询 button is to the right of the input, approximately at x=580, y=220
        pyautogui.click(600, 220)
        time.sleep(5)
        
        print("Step 6: Get user ID from results...")
        # Look for the platform user ID in the results
        page_text = await page.locator('body').text_content()
        
        # Save screenshot
        pyautogui.screenshot().save('C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/result_final.png')
        
        print(f"Page text: {page_text}")
        print("Done!")

asyncio.run(main())
