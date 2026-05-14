import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        cdp = await page.context.new_cdp_session(page)
        
        try:
            # Click on the area code dropdown (+86)
            area_dropdown = page.locator('.selected-area-code')
            if await area_dropdown.count() == 0:
                # Try finding by text
                area_dropdown = page.locator('text=+86')
            
            box = await area_dropdown.first.bounding_box()
            if box:
                x = box['x'] + box['width'] / 2
                y = box['y'] + box['height'] / 2
                print(f'Area dropdown position: ({x}, {y})')
                
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y, 'button': 'none'})
                await asyncio.sleep(0.2)
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                print('Clicked area dropdown!')
                await asyncio.sleep(2)
                
                # Now look for Hong Kong (+852) option
                hk_option = page.locator('text=香港')
                if await hk_option.count() > 0:
                    hk_box = await hk_option.first.bounding_box()
                    if hk_box:
                        hx = hk_box['x'] + hk_box['width'] / 2
                        hy = hk_box['y'] + hk_box['height'] / 2
                        print(f'HK option position: ({hx}, {hy})')
                        
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': hx, 'y': hy, 'button': 'none'})
                        await asyncio.sleep(0.2)
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': hx, 'y': hy, 'button': 'left', 'clickCount': 1})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': hx, 'y': hy, 'button': 'left', 'clickCount': 1})
                        print('Selected Hong Kong!')
                        await asyncio.sleep(2)
                
                # Now submit
                submit = page.locator('text=0元立即免费领')
                if await submit.count() > 0:
                    submit_box = await submit.bounding_box()
                    if submit_box:
                        sx = submit_box['x'] + submit_box['width'] / 2
                        sy = submit_box['y'] + submit_box['height'] / 2
                        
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
