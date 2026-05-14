import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        await page.goto('https://cc.vipthink.cn/#/tongji/cc_call_phone?admin_group_list=&admin_group_tongji_level=10&date_type=start_time&device_status=-1&end_time=2026-05-11%2015%3A48%3A39&page_count=10&sort=&start_time=2026-05-11%2000%3A00%3A00')
        await asyncio.sleep(3)
        
        # Click on 02组 to expand
        cdp = await page.context.new_cdp_session(page)
        
        # Find and click 港澳CC02组
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 241, 'y': 281, 'button': 'none', 'clickCount': 0})
        await asyncio.sleep(0.5)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 241, 'y': 281, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 241, 'y': 281, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        text = await page.inner_text('body')
        print('=== PAGE TEXT ===')
        print(text[:5000])
        
        await page.screenshot(path='cc_call_02.png', full_page=True)
        print('Screenshot saved')

asyncio.run(main())