import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Go to Feishu spreadsheet
        print('Opening Feishu spreadsheet...')
        await page.goto('https://my.feishu.cn/wiki/AFIfwiufJiKqijk40SsciVVhnEb')
        await asyncio.sleep(5)
        
        print(f'URL: {page.url}')
        
        # Find A2 cell and fill
        try:
            # Click on A2
            cdp = await page.context.new_cdp_session(page)
            
            # Find the cell with text "A2" or navigate to it
            a2 = page.locator('text=A2').first
            a2_box = await a2.bounding_box()
            if a2_box:
                x = a2_box['x'] + a2_box['width'] / 2
                y = a2_box['y'] + a2_box['height'] / 2
                print(f'A2 position: ({x}, {y})')
                
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y, 'button': 'none'})
                await asyncio.sleep(0.2)
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': x, 'y': y, 'button': 'left', 'clickCount': 2})
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': x, 'y': y, 'button': 'left', 'clickCount': 2})
                print('Double-clicked A2!')
                await asyncio.sleep(1)
                
                # Type the user ID
                await page.keyboard.type('3033217367')
                print('Typed user ID!')
                await asyncio.sleep(2)
            
            # Get the B2 link
            print('Getting B2 link...')
            link = page.get_by_text('market-h5.61info.cn').first
            link_box = await link.bounding_box()
            if link_box:
                # Hover to see full URL
                x = link_box['x'] + link_box['width'] / 2
                y = link_box['y'] + link_box['height'] / 2
                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y, 'button': 'none'})
                await asyncio.sleep(2)
                
                # Get URL from page content
                content = await page.content()
                import re
                urls = re.findall(r'https://market-h5\.61info\.cn[^"<\s]+', content)
                if urls:
                    print(f'Found URL: {urls[0]}')
                    full_url = urls[0]
                    
                    # Navigate to the URL
                    await page.goto(full_url)
                    print('Navigated to registration URL!')
                    await asyncio.sleep(5)
                    
                    # Continue with registration...
                    # Click 0元领取
                    btn = page.locator('text=0元领取').first
                    await btn.click()
                    print('Clicked 0元领取!')
                    await asyncio.sleep(3)
                    
                    # Click area code and select +852
                    area = page.locator('.selected-area-code')
                    if await area.count() == 0:
                        area = page.locator('text=+86').first
                    area_box = await area.bounding_box()
                    if area_box:
                        x = area_box['x'] + area_box['width'] / 2
                        y = area_box['y'] + area_box['height'] / 2
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y, 'button': 'none'})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': x, 'y': y, 'button': 'left', 'clickCount': 1})
                        print('Clicked area code!')
                        await asyncio.sleep(2)
                        
                        # Select Hong Kong
                        hk = page.locator('text=香港').first
                        if await hk.count() > 0:
                            hk_box = await hk.bounding_box()
                            if hk_box:
                                hx = hk_box['x'] + hk_box['width'] / 2
                                hy = hk_box['y'] + hk_box['height'] / 2
                                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': hx, 'y': hy, 'button': 'none'})
                                await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': hx, 'y': hy, 'button': 'left', 'clickCount': 1})
                                await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': hx, 'y': hy, 'button': 'left', 'clickCount': 1})
                                print('Selected +852!')
                                await asyncio.sleep(2)
                    
                    # Fill phone
                    phone = page.locator('input[data-test="phone"]')
                    phone_box = await phone.bounding_box()
                    if phone_box:
                        px = phone_box['x'] + phone_box['width'] / 2
                        py = phone_box['y'] + phone_box['height'] / 2
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': px, 'y': py, 'button': 'none'})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': px, 'y': py, 'button': 'left', 'clickCount': 1})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': px, 'y': py, 'button': 'left', 'clickCount': 1})
                        await page.keyboard.type('98712336')
                        print('Filled phone!')
                        await asyncio.sleep(1)
                    
                    # Submit
                    submit = page.locator('text=0元立即免费领')
                    submit_box = await submit.bounding_box()
                    if submit_box:
                        sx = submit_box['x'] + submit_box['width'] / 2
                        sy = submit_box['y'] + submit_box['height'] / 2
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': sx, 'y': sy, 'button': 'none'})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': sx, 'y': sy, 'button': 'left', 'clickCount': 1})
                        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': sx, 'y': sy, 'button': 'left', 'clickCount': 1})
                        print('Submitted!')
                        await asyncio.sleep(5)
                    
                    print(f'Final URL: {page.url}')
        
        except Exception as e:
            print(f'Error: {e}')
        
        await browser.close()

asyncio.run(main())
