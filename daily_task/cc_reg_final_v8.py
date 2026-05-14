import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        
        USER_ID = "3026799009"
        PHONE_B = "94198222"
        
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={USER_ID}"
        
        print("Opening registration page...")
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(10)
        
        # Use context's CDP session (same context, different approach)
        # Don't create new CDP session for page2, use page2's built-in methods
        
        # Step 1: Click 0元领取 using evaluate
        print("1. Click 0元领取 button...")
        result = await page2.evaluate("""(function() {
            var ps = document.querySelectorAll('p');
            for (var i = 0; i < ps.length; i++) {
                if (ps[i].textContent.includes('0元') && ps[i].textContent.includes('领取') && ps[i].textContent.includes('思维')) {
                    var r = ps[i].getBoundingClientRect();
                    if (r.width > 100) return {x: r.x + r.width/2, y: r.y + r.height/2};
                }
            }
            return null;
        })()""")
        if result:
            print(f"   Button at ({result['x']}, {result['y']})")
            # Use page.mouse click
            await page2.mouse.click(result['x'], result['y'])
        await asyncio.sleep(4)
        
        # Step 2: Click +86 dropdown
        print("2. Click +86 dropdown...")
        await page2.mouse.click(835, 380)
        await asyncio.sleep(3)
        
        # Step 3: Click +852 option (at 1075, 336)
        print("3. Click +852...")
        await page2.mouse.click(1075, 336)
        await asyncio.sleep(2)
        
        # Step 4: Click phone input field then type
        print(f"4. Type phone {PHONE_B}...")
        # First click the phone input area
        await page2.mouse.click(976, 383)  # center of phone input area
        await asyncio.sleep(0.5)
        # Clear any existing text
        await page2.keyboard.press("Control+a")
        await page2.keyboard.press("Backspace")
        await asyncio.sleep(0.5)
        # Type the phone number
        await page2.keyboard.type(PHONE_B, delay=0.15)
        await asyncio.sleep(1)
        
        # Step 5: Click submit
        print("5. Click submit button...")
        await page2.mouse.click(955, 777)
        await asyncio.sleep(8)
        
        # Check result
        print("\n=== RESULT ===")
        try:
            text = await page2.inner_text('body', timeout=5000)
            print(f"Page text: {text[:400]}")
            
            if any(kw in text for kw in ['成功', '已领取', '恭喜', '感谢', '完成']):
                print("REGISTRATION SUCCESS!")
            elif '重复' in text or '已购买' in text or '已注册' in text:
                print("PHONE ALREADY REGISTERED")
            else:
                print("CHECK MANUALLY")
        except Exception as e:
            print(f"Error reading page: {e}")
        
        print("=== DONE ===")

asyncio.run(main())
