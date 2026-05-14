import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Find +86 dropdown position
        print("1. Finding +86 dropdown...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """
                () => {
                    const spans = document.querySelectorAll('span');
                    for (let span of spans) {
                        if (span.textContent.trim() === '+86') {
                            const rect = span.getBoundingClientRect();
                            return { x: rect.x + rect.width/2, y: rect.y + rect.height/2, text: span.textContent };
                        }
                    }
                }
            """,
            "returnByValue": True
        })
        print(f"+86 position: {result}")
        
        if result['result']['value']:
            coords = result['result']['value']
            # Click +86 to open dropdown
            print("2. Clicking +86...")
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": coords['x'], "y": coords['y'], "button": "none"})
            await asyncio.sleep(0.1)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1})
            await asyncio.sleep(0.1)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1})
            await asyncio.sleep(2)
            
            # Find +852 in the opened dropdown
            print("3. Finding +852 in dropdown...")
            result2 = await cdp.send("Runtime.evaluate", {
                "expression": """
                    () => {
                        const items = document.querySelectorAll('.el-select-dropdown__item');
                        for (let item of items) {
                            if (item.textContent.includes('852')) {
                                const rect = item.getBoundingClientRect();
                                return { x: rect.x + rect.width/2, y: rect.y + rect.height/2, text: item.textContent };
                            }
                        }
                    }
                """,
                "returnByValue": True
            })
            print(f"+852 position: {result2}")
            
            if result2['result']['value']:
                coords2 = result2['result']['value']
                # Click +852
                print("4. Clicking +852...")
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": coords2['x'], "y": coords2['y'], "button": "none"})
                await asyncio.sleep(0.1)
                await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": coords2['x'], "y": coords2['y'], "button": "left", "clickCount": 1})
                await asyncio.sleep(0.1)
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": coords2['x'], "y": coords2['y'], "button": "left", "clickCount": 1})
                await asyncio.sleep(2)
        
        # Find and fill phone input
        print("5. Finding phone input...")
        phone_result = await cdp.send("Runtime.evaluate", {
            "expression": """
                () => {
                    const inputs = document.querySelectorAll('input');
                    for (let inp of inputs) {
                        if (!inp.readOnly && !inp.disabled && inp.placeholder && inp.placeholder.includes('填写')) {
                            const rect = inp.getBoundingClientRect();
                            return { x: rect.x + rect.width/2, y: rect.y + rect.height/2 };
                        }
                    }
                }
            """,
            "returnByValue": True
        })
        print(f"Phone input: {phone_result}")
        
        if phone_result['result']['value']:
            pcoords = phone_result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": pcoords['x'], "y": pcoords['y'], "button": "none"})
            await asyncio.sleep(0.1)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": pcoords['x'], "y": pcoords['y'], "button": "left", "clickCount": 1})
            await asyncio.sleep(0.1)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": pcoords['x'], "y": pcoords['y'], "button": "left", "clickCount": 1})
            await asyncio.sleep(0.5)
            
            # Type the phone number
            print("6. Typing phone 94198222...")
            await page.keyboard.type("94198222", delay=0.1)
            await asyncio.sleep(1)
        
        # Find and click submit button
        print("7. Finding submit button...")
        btn_result = await cdp.send("Runtime.evaluate", {
            "expression": """
                () => {
                    const btns = document.querySelectorAll('button');
                    for (let btn of btns) {
                        if (btn.textContent.includes('0元') && btn.textContent.includes('免费')) {
                            const rect = btn.getBoundingClientRect();
                            return { x: rect.x + rect.width/2, y: rect.y + rect.height/2 };
                        }
                    }
                }
            """,
            "returnByValue": True
        })
        print(f"Submit button: {btn_result}")
        
        if btn_result['result']['value']:
            bcoords = btn_result['result']['value']
            print("8. Clicking submit...")
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": bcoords['x'], "y": bcoords['y'], "button": "none"})
            await asyncio.sleep(0.1)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": bcoords['x'], "y": bcoords['y'], "button": "left", "clickCount": 1})
            await asyncio.sleep(0.1)
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": bcoords['x'], "y": bcoords['y'], "button": "left", "clickCount": 1})
            await asyncio.sleep(5)
        
        # Check result
        text = await page.inner_text('body')
        print(f"Success indicators: success={'成功' in text}, received={'领取' in text}")
        
        print("=== DONE ===")

asyncio.run(main())
