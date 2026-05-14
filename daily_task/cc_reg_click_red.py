import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        print("Finding the red button...")
        
        # Find all elements that might be the button
        result = await page.evaluate("""
            () => {
                // Find all clickable elements
                const all = document.querySelectorAll('*');
                const buttons = [];
                for (let el of all) {
                    if (el.textContent.includes('0元') && el.textContent.includes('领取')) {
                        const rect = el.getBoundingClientRect();
                        buttons.push({
                            tag: el.tagName,
                            text: el.textContent.substring(0, 50),
                            x: rect.x,
                            y: rect.y,
                            width: rect.width,
                            height: rect.height,
                            visible: rect.width > 0 && rect.height > 0
                        });
                    }
                }
                return buttons;
            }
        """)
        print(f"Found buttons: {result}")
        
        if result and len(result) > 0:
            btn = result[0]
            if btn['visible']:
                print(f"Clicking at ({btn['x'] + btn['width']/2}, {btn['y'] + btn['height']/2})...")
                
                # Get CDP session and click using native mouse event
                cdp = await page.context.new_cdp_session(page)
                x = btn['x'] + btn['width']/2
                y = btn['y'] + btn['height']/2
                
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
                await asyncio.sleep(0.1)
                await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
                await asyncio.sleep(0.1)
                await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
                
                print("Clicked!")
                await asyncio.sleep(5)
                
                # Take screenshot to see result
                await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/after_click.png")
                print("Screenshot saved")
                
                # Check for form
                form_result = await page.evaluate("""
                    () => {
                        const inputs = document.querySelectorAll('input');
                        return Array.from(inputs).map((inp, i) => ({
                            index: i,
                            placeholder: inp.placeholder,
                            value: inp.value
                        }));
                    }
                """)
                print(f"Form inputs: {form_result}")
        
        print("=== DONE ===")

asyncio.run(main())
