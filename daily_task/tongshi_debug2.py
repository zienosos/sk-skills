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
        
        # Expand 03组
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 238, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(0.8)
        
        # Expand 02组
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 285, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        # Get the full table HTML structure
        result = await page.evaluate('''
            () => {
                // Get the table body
                const bodies = document.querySelectorAll('.el-table__body');
                let rows = [];
                bodies.forEach((body, bi) => {
                    if (bi === 0) {  // First body is the main data
                        const rs = body.querySelectorAll('tr');
                        rs.forEach((row, ri) => {
                            const cells = row.querySelectorAll('td');
                            const rowData = Array.from(cells).map(c => {
                                const span = c.querySelector('span');
                                return span ? span.innerText.trim() : c.innerText.trim();
                            });
                            if (rowData.some(t => t !== '')) {
                                rows.push({
                                    ri,
                                    level: row.className,
                                    cells: rowData.slice(0, 10)
                                });
                            }
                        });
                    }
                });
                return JSON.stringify(rows);
            }
        ''')
        
        parsed = json.loads(result)
        print(f'Found {len(parsed)} rows:')
        for r in parsed:
            if r['cells'][0]:
                print(f"  Row {r['ri']} [{r['level'][:30]}]: {r['cells']}")

asyncio.run(main())
