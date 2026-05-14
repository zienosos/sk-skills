import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
import json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Try different admin_group_list values
        # 8 gave 港澳CC01组 - let's try 9 for 02组
        await page.goto('https://cc.vipthink.cn/#/tongji/cc?admin_group_list=9&tongji_type=1&opt_date_type=1&start_time=2026-05-11&sort=__name&order=asc&page_count=50')
        await asyncio.sleep(4)
        
        text = await page.evaluate('''() => document.body.innerText''')
        
        # Look for CC names and call data
        lines = text.split('\n')
        print('=== Lines with CC names or call data ===')
        for i, line in enumerate(lines):
            if any(k in line for k in ['H00', '赵', '陈', '杨', '周', '李', '罗', '潘', '嘉', '敏', '广', '柱', '振', '迪', '景', '浩', '龙', '海', '丽', '欣', '定']):
                context = lines[max(0,i-1):i+3]
                print(f'Line {i}: {line[:50]}')
                print(f'  Context: {[l[:50] for l in context]}')
        
        # Also check if there's call data columns
        if '拨打' in text:
            print('\\n=== Has 拨打 columns ===')
            for i, line in enumerate(lines):
                if '拨打' in line or '拨通' in line or '通话' in line:
                    print(f'Line {i}: {line[:100]}')
        
        await page.screenshot(path='daily_task/crm_group9.png')

asyncio.run(main())
