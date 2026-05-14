import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        
        # Use CDP to send native mouse events
        cdp = await page.context.new_cdp_session(page)
        
        try:
            # Click on the phone input area using native mouse events
            # First get the element position
            phone_input = page.locator('input[data-test="phone"]')
            
            if await phone_input.count() > 0:
                box = await phone_input.bounding_box()
                if box:
                    x = box['x'] + box['width'] / 2
                    y = box['y'] + box['height'] / 2
                    print(f'Phone input position: ({x}, {y})')
                    
                    # Click using CDP
                    await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y, 'button': 'none'})
                    await asyncio.sleep(0.1)
                    await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                    await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                    print('Clicked phone input!')
                    await asyncio.sleep(1)
                    
                    # Type the phone number
                    await page.keyboard.type('98712336')
                    print('Typed phone number!')
                    await asyncio.sleep(1)
                    
            # Find and click submit button
            submit = page.locator('text=0元立即免费领')
            if await submit.count() > 0:
                box = await submit.bounding_box()
                if box:
                    x = box['x'] + box['width'] / 2
                    y = box['y'] + box['height'] / 2
                    print(f'Submit button position: ({x}, {y})')
                    
                    await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y, 'button': 'none'})
                    await asyncio.sleep(0.1)
                    await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                    await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                    print('Clicked submit!')
                    await asyncio.sleep(5)
            
            print(f'Final URL: {page.url}')
            print('Done!')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
