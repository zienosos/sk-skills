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
        
        # Expand 03组 (icon at x=241, y=233)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 238, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(1.5)
        
        # Get all rows data
        all_rows = await page.evaluate('''
            () => {
                const tables = document.querySelectorAll('table');
                let result = [];
                tables.forEach((table, ti) => {
                    if (ti === 1) {
                        const rows = table.querySelectorAll('tr');
                        rows.forEach((row, ri) => {
                            const cells = row.querySelectorAll('td');
                            const rowData = Array.from(cells).map(c => c.innerText.trim().replace(/\\n/g, '|'));
                            const rect = row.getBoundingClientRect();
                            if (rowData.some(t => t !== '')) {
                                result.push({ti, ri, y: Math.round(rect.y), data: rowData});
                            }
                        });
                    }
                });
                return JSON.stringify(result);
            }
        ''')
        
        parsed = json.loads(all_rows)
        print('=== ALL ROWS after expanding 03组 ===')
        for r in parsed:
            if r['data'][0] and r['data'][0] != '':
                print(f"Row {r['ri']} (y={r['y']}): {r['data'][:10]}")
        
        # Now expand 02组 (icon at x=241, y=280)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 285, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(1.5)
        
        all_rows2 = await page.evaluate('''
            () => {
                const tables = document.querySelectorAll('table');
                let result = [];
                tables.forEach((table, ti) => {
                    if (ti === 1) {
                        const rows = table.querySelectorAll('tr');
                        rows.forEach((row, ri) => {
                            const cells = row.querySelectorAll('td');
                            const rowData = Array.from(cells).map(c => c.innerText.trim().replace(/\\n/g, '|'));
                            const rect = row.getBoundingClientRect();
                            if (rowData.some(t => t !== '')) {
                                result.push({ti, ri, y: Math.round(rect.y), data: rowData});
                            }
                        });
                    }
                });
                return JSON.stringify(result);
            }
        ''')
        
        parsed2 = json.loads(all_rows2)
        print('\\n=== ALL ROWS after expanding 02组 ===')
        for r in parsed2:
            if r['data'][0] and r['data'][0] != '':
                print(f"Row {r['ri']} (y={r['y']}): {r['data'][:10]}")

asyncio.run(main())
