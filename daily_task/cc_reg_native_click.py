import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[-1]
        
        await asyncio.sleep(3)
        
        # Get CDP session and click at button center
        cdp = await page.context.new_cdp_session(page)
        
        # Button center: x=787.9+335/2=955.4, y=752.5+48/2=776.5
        x, y = 955.4, 776.5
        
        print(f"Clicking at ({x}, {y})...")
        
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y, "button": "none"})
        await asyncio.sleep(0.1)
        await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1})
        await asyncio.sleep(0.1)
        await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1})
        
        print("Clicked!")
        await asyncio.sleep(5)
        
        await page.screenshot(path="C:/Users/wangzengzeng/.openclaw/workspace-vipthink/daily_task/after_click.png")
        
        # Check for form
        form = await page.evaluate("""
            () => {
                const inputs = document.querySelectorAll('input');
                return Array.from(inputs).map((inp, i) => ({
                    placeholder: inp.placeholder,
                    value: inp.value
                }));
            }
        """)
        print(f"Form inputs: {form}")
        
        print("=== DONE ===")

asyncio.run(main())
