import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
import json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Try with different group IDs
        for gid in [6, 7, 9, 10]:
            url = f'https://cc.vipthink.cn/#/tongji/cc_call_phone?admin_group_list={gid}'
            await page.goto(url)
            await asyncio.sleep(3)
            
            text = await page.evaluate('''() => document.body.innerText''')
            has_cc_names = any(name in text for name in ['赵广柱', '嘉辉', '忠熹', '小羊', '敏玲', '子龙', '吉柚', '振成'])
            has_call = '拨打总数' in text
            print(f'admin_group_list={gid}: has_cc_names={has_cc_names}, has_call={has_call}')
            if has_cc_names:
                print('  FOUND CC NAMES!')
                # Extract names
                lines = text.split('\n')
                for i, l in enumerate(lines):
                    if any(n in l for n in ['赵', '嘉', '忠', '小羊', '敏', '子', '吉', '振', '迪', '景', '浩', '海', '丽', '欣', '定']):
                        print(f'  {i}: {l[:60]}')
                break

asyncio.run(main())
