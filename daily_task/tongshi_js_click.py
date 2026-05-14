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
        
        # Unhide expand icons first
        await page.evaluate('''
            () => {
                const icons = document.querySelectorAll('.el-table__expand-icon');
                icons.forEach(icon => icon.style.display = '');
            }
        ''')
        await asyncio.sleep(0.5)
        
        # Find the expand icon positions
        result = await page.evaluate('''
            () => {
                const icons = document.querySelectorAll('.el-table__expand-icon');
                let positions = [];
                icons.forEach((icon, i) => {
                    const rect = icon.getBoundingClientRect();
                    positions.push({
                        index: i,
                        html: icon.outerHTML,
                        x: Math.round(rect.x),
                        y: Math.round(rect.y),
                        w: Math.round(rect.width),
                        h: Math.round(rect.height),
                        parentText: icon.closest('tr')?.innerText?.substring(0, 50)
                    });
                });
                return JSON.stringify(positions);
            }
        ''')
        print('Expand icon positions:')
        print(result[:3000])
        
        # Try clicking on the expand icon for 03组 (row 1)
        icons = json.loads(result)
        cdp = await page.context.new_cdp_session(page)
        
        for icon in icons[:6]:
            print(f"Clicking icon {icon['index']}: x={icon['x']}, y={icon['y']}, text={icon['parentText']}")
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': icon['x']+5, 'y': icon['y']+5, 'button': 'none'})
            await asyncio.sleep(0.1)
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': icon['x']+5, 'y': icon['y']+5, 'button': 'left', 'clickCount': 1})
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': icon['x']+5, 'y': icon['y']+5, 'button': 'left', 'clickCount': 1})
            await asyncio.sleep(1)
            
            # Check if new rows appeared
            text = await page.evaluate('''() => document.body.innerText''')
            if any(n in text for n in ['赵广柱', '嘉辉', '忠熹', '小羊', '敏玲', '子龙', '吉柚', '振成']):
                print('SUCCESS! Found individual CC names!')
                break
        
        await page.screenshot(path='daily_task/crm_js_click.png')

asyncio.run(main())
