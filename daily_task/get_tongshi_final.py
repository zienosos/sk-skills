import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Navigate to 港澳CC02组 call data page
        await page.goto('https://cc.vipthink.cn/#/tongji/cc?admin_group_list=8&admin_group_tongji_level=0&tongji_type=1&opt_date_type=1&start_time=2026-05-11&sort=__name&order=asc&page_count=50')
        await asyncio.sleep(4)
        
        cdp = await page.context.new_cdp_session(page)
        
        # Click on 港澳CC02组 in sidebar
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 241, 'y': 280, 'button': 'none'})
        await asyncio.sleep(0.2)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 241, 'y': 280, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 241, 'y': 280, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        text = await page.evaluate('''() => document.body.innerText''')
        lines = text.split('\n')
        print('=== All lines with 拨打/通话/拨通 ===')
        for i, line in enumerate(lines):
            if any(k in line for k in ['拨打', '拨通', '通话', '时长']):
                print(f'{i}: {line[:150]}')
        
        await page.screenshot(path='daily_task/crm_tongshi.png')
        print('Screenshot saved')

asyncio.run(main())
