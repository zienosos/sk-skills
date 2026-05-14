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
        
        cdp = await page.context.new_cdp_session(page)
        
        # Unhide expand icons
        await page.evaluate('''
            () => {
                const icons = document.querySelectorAll('.el-table__expand-icon');
                icons.forEach(icon => icon.style.display = '');
            }
        ''')
        await asyncio.sleep(0.3)
        
        # First click on 港澳CC02组 in the sidebar tree
        # Based on sidebar scan, let's find elements in sidebar area
        sidebar_items = await page.evaluate('''
            () => {
                const allEls = document.querySelectorAll('*');
                let items = [];
                allEls.forEach(el => {
                    const rect = el.getBoundingClientRect();
                    if (rect.x < 230 && rect.x > 0 && rect.height > 10 && rect.width > 30 && rect.y > 150) {
                        const text = el.innerText?.trim();
                        if (text && text.length > 1 && text.length < 30) {
                            const style = window.getComputedStyle(el);
                            items.push({
                                text,
                                x: Math.round(rect.x),
                                y: Math.round(rect.y),
                                w: Math.round(rect.width),
                                h: Math.round(rect.height),
                                fontSize: style.fontSize
                            });
                        }
                    }
                });
                return JSON.stringify(items.sort((a,b) => a.y - b.y));
            }
        ''')
        
        items = json.loads(sidebar_items)
        print('Sidebar items:')
        for it in items:
            print(f"  x={it['x']} y={it['y']}: '{it['text']}'")
        
        # Find 港澳CC02组 and 港澳CC03组 items
        cc02_item = next((it for it in items if '港澳CC02组' in it['text']), None)
        cc03_item = next((it for it in items if '港澳CC03组' in it['text']), None)
        
        print(f'\n02组: {cc02_item}')
        print(f'03组: {cc03_item}')

asyncio.run(main())
