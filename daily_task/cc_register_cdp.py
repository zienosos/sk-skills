import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Connecting to Edge CDP...")
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        print("Connected!")
        
        context = browser.contexts[0]
        page = context.pages[0] if context.pages else await context.new_page()
        
        print("Step 1: Go to bizcenter...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/", timeout=60000)
        await asyncio.sleep(6)
        
        print("Step 2: Get CDP session...")
        cdp = await page.context.new_cdp_session(page)
        
        print("Step 3: Click 用户管理...")
        # Use JS to get element and click via CDP mouse
        await cdp.execute("Runtime.evaluate", {
            "expression": """
                () => {
                    const items = document.querySelectorAll('span');
                    for (let item of items) {
                        if (item.textContent === '用户管理') {
                            item.scrollIntoView();
                            const rect = item.getBoundingClientRect();
                            return { x: rect.x + rect.width/2, y: rect.y + rect.height/2, width: rect.width, height: rect.height };
                        }
                    }
                }
            """,
            "returnByValue": True
        })
        result = await cdp.execute("Runtime.evaluate", {
            "expression": """
                () => {
                    const items = document.querySelectorAll('span');
                    for (let item of items) {
                        if (item.textContent === '用户管理') {
                            item.scrollIntoView();
                            const rect = item.getBoundingClientRect();
                            return { x: Math.round(rect.x + rect.width/2), y: Math.round(rect.y + rect.height/2) };
                        }
                    }
                }
            """,
            "returnByValue": True
        })
        coords = result['result']['value']
        print(f"用户管理 at ({coords['x']}, {coords['y']})")
        
        # CDP mouse click
        await cdp.execute("Input.dispatchMouseEvent", {
            "type": "mouseMoved", "x": coords['x'], "y": coords['y'], "button": "none", "clickCount": 0
        })
        await asyncio.sleep(0.1)
        await cdp.execute("Input.dispatchMouseEvent", {
            "type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1
        })
        await asyncio.sleep(0.1)
        await cdp.execute("Input.dispatchMouseEvent", {
            "type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1
        })
        await asyncio.sleep(2)
        
        print("Step 4: Click 用户查询...")
        result2 = await cdp.execute("Runtime.evaluate", {
            "expression": """
                () => {
                    const items = document.querySelectorAll('span');
                    for (let item of items) {
                        if (item.textContent === '用户查询') {
                            item.scrollIntoView();
                            const rect = item.getBoundingClientRect();
                            return { x: Math.round(rect.x + rect.width/2), y: Math.round(rect.y + rect.height/2) };
                        }
                    }
                }
            """,
            "returnByValue": True
        })
        coords2 = result2['result']['value']
        print(f"用户查询 at ({coords2['x']}, {coords2['y']})")
        
        await cdp.execute("Input.dispatchMouseEvent", {
            "type": "mouseMoved", "x": coords2['x'], "y": coords2['y'], "button": "none", "clickCount": 0
        })
        await asyncio.sleep(0.1)
        await cdp.execute("Input.dispatchMouseEvent", {
            "type": "mousePressed", "x": coords2['x'], "y": coords2['y'], "button": "left", "clickCount": 1
        })
        await asyncio.sleep(0.1)
        await cdp.execute("Input.dispatchMouseEvent", {
            "type": "mouseReleased", "x": coords2['x'], "y": coords2['y'], "button": "left", "clickCount": 1
        })
        await asyncio.sleep(6)
        
        print("Step 5: Fill phone number...")
        # Find the phone input - look for the specific input near 手机号 dropdown
        phone_result = await cdp.execute("Runtime.evaluate", {
            "expression": """
                () => {
                    // Look for inputs - the phone input is the one without placeholder
                    const inputs = document.querySelectorAll('input');
                    for (let inp of inputs) {
                        if (inp.offsetParent !== null && inp.type !== 'hidden') {
                            const rect = inp.getBoundingClientRect();
                            return { x: Math.round(rect.x + rect.width/2), y: Math.round(rect.y + rect.height/2), type: inp.type, placeholder: inp.placeholder };
                        }
                    }
                }
            """,
            "returnByValue": True
        })
        if phone_result['result']['value']:
            pcoords = phone_result['result']['value']
            print(f"Phone input at ({pcoords['x']}, {pcoords['y']})")
            # Click and type
            await cdp.execute("Input.dispatchMouseEvent", {
                "type": "mouseMoved", "x": pcoords['x'], "y": pcoords['y'], "button": "none", "clickCount": 0
            })
            await cdp.execute("Input.dispatchMouseEvent", {
                "type": "mousePressed", "x": pcoords['x'], "y": pcoords['y'], "button": "left", "clickCount": 1
            })
            await asyncio.sleep(0.1)
            await cdp.execute("Input.dispatchMouseEvent", {
                "type": "mouseReleased", "x": pcoords['x'], "y": pcoords['y'], "button": "left", "clickCount": 1
            })
            await asyncio.sleep(0.5)
            await page.keyboard.type("52931866", delay=0.08)
        
        await asyncio.sleep(2)
        
        print("Step 6: Click 查询...")
        query_result = await cdp.execute("Runtime.evaluate", {
            "expression": """
                () => {
                    const btns = document.querySelectorAll('button');
                    for (let btn of btns) {
                        if (btn.textContent.trim() === '查询') {
                            const rect = btn.getBoundingClientRect();
                            return { x: Math.round(rect.x + rect.width/2), y: Math.round(rect.y + rect.height/2) };
                        }
                    }
                }
            """,
            "returnByValue": True
        })
        if query_result['result']['value']:
            qcoords = query_result['result']['value']
            print(f"查询 button at ({qcoords['x']}, {qcoords['y']})")
            await cdp.execute("Input.dispatchMouseEvent", {
                "type": "mouseMoved", "x": qcoords['x'], "y": qcoords['y'], "button": "none", "clickCount": 0
            })
            await cdp.execute("Input.dispatchMouseEvent", {
                "type": "mousePressed", "x": qcoords['x'], "y": qcoords['y'], "button": "left", "clickCount": 1
            })
            await asyncio.sleep(0.1)
            await cdp.execute("Input.dispatchMouseEvent", {
                "type": "mouseReleased", "x": qcoords['x'], "y": qcoords['y'], "button": "left", "clickCount": 1
            })
        
        await asyncio.sleep(6)
        
        print("Step 7: Get user ID...")
        text = await page.inner_text('body')
        if "3026799009" in text:
            print("*** FOUND: 3026799009 ***")
        else:
            # Try to find the ID in the page
            import re
            match = re.search(r'平台用户id[:\s]*(\d{10})', text)
            if match:
                print(f"*** SUCCESS! User ID: {match.group(1)} ***")
            else:
                print("User ID not visible, taking screenshot...")
                await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/cdp_result.png")
        
        print("=== COMPLETE ===")
        await asyncio.sleep(2)

asyncio.run(main())
