import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        
        # Use CDP for native mouse clicks
        cdp = await page.context.new_cdp_session(page)
        
        try:
            # Find the 0元领取 button position
            btn = page.locator('text=0元领取思维美术大礼包')
            box = await btn.bounding_box()
            if box:
                x = box['x'] + box['width'] / 2
                y = box['y'] + box['height'] / 2
                print(f'Button position: ({x}, {y})')
                
                # Click using CDP
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y, 'button': 'none'})
                await asyncio.sleep(0.2)
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                print('Clicked button!')
                await asyncio.sleep(5)
                
                # Now try to fill the form
                # Find phone input
                phone_input = page.locator('input[data-test="phone"]')
                if await phone_input.count() > 0:
                    phone_box = await phone_input.bounding_box()
                    if phone_box:
                        px = phone_box['x'] + phone_box['width'] / 2
                        py = phone_box['y'] + phone_box['height'] / 2
                        print(f'Phone input position: ({px}, {py})')
                        
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': px, 'y': py, 'button': 'none'})
                        await asyncio.sleep(0.2)
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': px, 'y': py, 'button': 'left', 'clickCount': 1})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': px, 'y': py, 'button': 'left', 'clickCount': 1})
                        print('Clicked phone input!')
                        await asyncio.sleep(1)
                        
                        await page.keyboard.type('98712336')
                        print('Typed phone number!')
                        await asyncio.sleep(1)
                
                # Click submit
                submit = page.locator('text=0元立即免费领')
                if await submit.count() > 0:
                    submit_box = await submit.bounding_box()
                    if submit_box:
                        sx = submit_box['x'] + submit_box['width'] / 2
                        sy = submit_box['y'] + submit_box['height'] / 2
                        print(f'Submit position: ({sx}, {sy})')
                        
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': sx, 'y': sy, 'button': 'none'})
                        await asyncio.sleep(0.2)
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': sx, 'y': sy, 'button': 'left', 'clickCount': 1})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': sx, 'y': sy, 'button': 'left', 'clickCount': 1})
                        print('Clicked submit!')
                        await asyncio.sleep(5)
            
            print(f'Final URL: {page.url}')
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
