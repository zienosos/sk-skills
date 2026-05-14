import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("Connecting to Edge CDP...")
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0] if context.pages else await context.new_page()
        
        print("Navigating to user query page...")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        
        # Wait longer for Vue to fully load
        print("Waiting for Vue to load...")
        await asyncio.sleep(15)
        
        print(f"URL: {page.url}")
        
        # Get CDP session
        cdp = await page.context.new_cdp_session(page)
        
        # Find 用户管理
        print("Finding 用户管理...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const all = document.querySelectorAll('*');
                let found = null;
                for (let el of all) {
                    if (el.childNodes.length === 1 && el.textContent.trim() === '用户管理') {
                        found = el;
                        break;
                    }
                }
                if (found) {
                    const rect = found.getBoundingClientRect();
                    return { x: Math.round(rect.x + rect.width/2), y: Math.round(rect.y + rect.height/2), display: window.getComputedStyle(found).display };
                }
                return null;
            }""",
            "returnByValue": True
        })
        print(f"用户管理 result: {result}")
        
        if result and result['result']['value']:
            coords = result['result']['value']
            print(f"Clicking at ({coords['x']}, {coords['y']})...")
            
            # Native CDP mouse click
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": coords['x'], "y": coords['y'], "button": "none"})
            await asyncio.sleep(0.1)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1})
            await asyncio.sleep(0.1)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1})
            
            await asyncio.sleep(3)
            
            # Find 用户查询
            print("Finding 用户查询...")
            result2 = await cdp.send("Runtime.evaluate", {
                "expression": """() => {
                    const all = document.querySelectorAll('*');
                    for (let el of all) {
                        if (el.childNodes.length === 1 && el.textContent.trim() === '用户查询') {
                            const rect = el.getBoundingClientRect();
                            return { x: Math.round(rect.x + rect.width/2), y: Math.round(rect.y + rect.height/2) };
                        }
                    }
                    return null;
                }""",
                "returnByValue": True
            })
            print(f"用户查询 result: {result2}")
            
            if result2 and result2['result']['value']:
                coords2 = result2['result']['value']
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": coords2['x'], "y": coords2['y'], "button": "none"})
                await asyncio.sleep(0.1)
                await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": coords2['x'], "y": coords2['y'], "button": "left", "clickCount": 1})
                await asyncio.sleep(0.1)
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": coords2['x'], "y": coords2['y'], "button": "left", "clickCount": 1})
                
                await asyncio.sleep(6)
                
                # Now fill phone
                print("Finding phone input...")
                phone_result = await cdp.send("Runtime.evaluate", {
                    "expression": """() => {
                        const inputs = document.querySelectorAll('input');
                        for (let inp of inputs) {
                            if (inp.offsetParent !== null && !inp.disabled && inp.type !== 'hidden' && inp.type !== 'checkbox' && inp.type !== 'radio') {
                                const rect = inp.getBoundingClientRect();
                                return { x: Math.round(rect.x + rect.width/2), y: Math.round(rect.y + rect.height/2), type: inp.type, placeholder: inp.placeholder };
                            }
                        }
                        return null;
                    }""",
                    "returnByValue": True
                })
                print(f"Phone input: {phone_result}")
                
                if phone_result and phone_result['result']['value']:
                    pcoords = phone_result['result']['value']
                    await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": pcoords['x'], "y": pcoords['y'], "button": "none"})
                    await asyncio.sleep(0.1)
                    await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": pcoords['x'], "y": pcoords['y'], "button": "left", "clickCount": 1})
                    await asyncio.sleep(0.1)
                    await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": pcoords['x'], "y": pcoords['y'], "button": "left", "clickCount": 1})
                    await asyncio.sleep(0.5)
                    await page.keyboard.type("52931866", delay=0.1)
                    await asyncio.sleep(2)
                    
                    # Click search
                    print("Finding 查询 button...")
                    query_result = await cdp.send("Runtime.evaluate", {
                        "expression": """() => {
                            const btns = document.querySelectorAll('button');
                            for (let btn of btns) {
                                if (btn.textContent.trim() === '查询') {
                                    const rect = btn.getBoundingClientRect();
                                    return { x: Math.round(rect.x + rect.width/2), y: Math.round(rect.y + rect.height/2) };
                                }
                            }
                            return null;
                        }""",
                        "returnByValue": True
                    })
                    print(f"查询 button: {query_result}")
                    
                    if query_result and query_result['result']['value']:
                        qcoords = query_result['result']['value']
                        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": qcoords['x'], "y": qcoords['y'], "button": "none"})
                        await asyncio.sleep(0.1)
                        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": qcoords['x'], "y": qcoords['y'], "button": "left", "clickCount": 1})
                        await asyncio.sleep(0.1)
                        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": qcoords['x'], "y": qcoords['y'], "button": "left", "clickCount": 1})
                        
                        await asyncio.sleep(6)
                        
                        # Get result
                        text = await page.inner_text('body')
                        if "3026799009" in text:
                            print("*** SUCCESS! Found 3026799009 ***")
                        else:
                            import re
                            m = re.search(r'平台用户id[:\s]*(\d+)', text)
                            if m:
                                print(f"*** SUCCESS! User ID: {m.group(1)} ***")
                            else:
                                await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/result.png")
                                print("Screenshot saved")
        
        print("=== COMPLETE ===")

asyncio.run(main())
