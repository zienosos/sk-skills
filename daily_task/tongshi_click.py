import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
import json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        await page.goto('https://cc.vipthink.cn/#/tongji/cc_call_phone')
        await asyncio.sleep(3)
        
        # Look for any element with "展开" text
        elements = await page.query_selector_all('*')
        expand_elements = []
        for el in elements:
            try:
                text = await el.inner_text()
                if '展开' in text and len(text) < 20:
                    rect = await el.bounding_box()
                    expand_elements.append({'text': text.strip(), 'x': rect['x'], 'y': rect['y'], 'w': rect['width'], 'h': rect['height']})
            except:
                pass
        
        print('Elements with 展开:')
        for e in expand_elements:
            print(f"  '{e['text']}' at x={e['x']:.0f},y={e['y']:.0f} w={e['w']:.0f},h={e['h']:.0f}")
        
        # Try to find and click the expand icon for 02组 row
        # The row for 02组 is at y=266. The expand icon should be at left of group name
        # Try x=240, y=266 (expand icon)
        cdp = await page.context.new_cdp_session(page)
        
        # Click at different positions to find the expand button
        for y_pos in [266, 272, 260]:
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 240, 'y': y_pos, 'button': 'none'})
            await asyncio.sleep(0.1)
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 240, 'y': y_pos, 'button': 'left', 'clickCount': 1})
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 240, 'y': y_pos, 'button': 'left', 'clickCount': 1})
            await asyncio.sleep(1)
            
        text = await page.evaluate('''() => document.body.innerText''')
        # Count number of rows
        lines = text.split('\n')
        has_expanded = len([l for l in lines if 'H00' in l or 'H0' in l or any(c.isdigit() for c in l[:5])])
        print(f'After clicking, lines with numbers: {has_expanded}')
        
        await page.screenshot(path='daily_task/crm_expand_test.png')
        print('Screenshot saved')

asyncio.run(main())
