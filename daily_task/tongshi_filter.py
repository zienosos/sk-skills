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
        
        # Find the 层级 dropdown - it's the first column filter
        # Look for el-select or dropdown in the table header
        result = await page.evaluate('''
            () => {
                // Find el-select elements
                const selects = document.querySelectorAll('.el-select');
                let result = [];
                selects.forEach(s => {
                    const rect = s.getBoundingClientRect();
                    const input = s.querySelector('.el-input__inner, .el-select__input');
                    result.push({
                        class: s.className,
                        text: s.innerText?.substring(0, 100),
                        x: Math.round(rect.x),
                        y: Math.round(rect.y),
                        w: Math.round(rect.width),
                        h: Math.round(rect.height),
                        placeholder: input?.placeholder || input?.value || ''
                    });
                });
                return JSON.stringify(result);
            }
        ''')
        print('Select dropdowns:')
        print(result[:3000])
        
        # Also find the [全部] dropdown in the table
        # Based on earlier data, [全部] is at y=172 in table[3]
        cdp = await page.context.new_cdp_session(page)
        
        # Click on [全部] dropdown
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 250, 'y': 172, 'button': 'none'})
        await asyncio.sleep(0.2)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 250, 'y': 172, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 250, 'y': 172, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(1.5)
        
        text = await page.evaluate('''() => document.body.innerText''')
        print('After clicking [全部]:')
        print(text[:3000])
        
        await page.screenshot(path='daily_task/crm_dropdown.png')

asyncio.run(main())
