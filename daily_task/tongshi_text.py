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
        
        await page.evaluate('''
            () => {
                const icons = document.querySelectorAll('.el-table__expand-icon');
                icons.forEach(icon => icon.style.display = '');
            }
        ''')
        await asyncio.sleep(0.3)
        
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 238, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(0.8)
        
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 285, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        # Get full text split by CC names with surrounding context
        result = await page.evaluate('''
            () => {
                const allText = document.body.innerText;
                return allText;
            }
        ''')
        
        lines = result.split('\\n')
        
        # Find all CC names and print surrounding lines
        all_names = ['杨溥','周春华','李忠熹','余景驰','陈振成','罗家欣','潘海丽','陈迪鑫','林佳海','罗智权','陈嘉辉','陈金定','詹敏玲','杨浩文','余子龙','杨礼萍','刘金雅','赵广柱']
        
        for i, line in enumerate(lines):
            stripped = line.strip()
            if stripped in all_names:
                # Print the row - get multiple cells
                row_context = lines[max(0,i-5):i+8]
                print(f'\\n=== {stripped} at line {i} ===')
                for j, ctx in enumerate(row_context):
                    if ctx.strip():
                        print(f'  {j}: |{ctx}|')
        
        # Also get timestamp/data cutoff
        for i, line in enumerate(lines):
            if '固化' in line or '2026' in line or '截止' in line:
                print(f'Time @ {i}: {line[:100]}')

asyncio.run(main())
