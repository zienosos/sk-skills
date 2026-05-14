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
        
        # Get full page structure
        html = await page.evaluate('''() => document.body.innerHTML''')
        
        # Find expand buttons/icons - look for 层级 structure
        # Try clicking on the row for 港澳CC02组 (the expand icon should be clickable)
        # Rows in table[1]: row0=header, row1=03组, row2=02组, row3=01组
        
        # Get all rows in table[1]
        rows_info = await page.evaluate('''
            () => {
                const tables = document.querySelectorAll('table');
                let result = [];
                tables.forEach((table, ti) => {
                    const rows = table.querySelectorAll('tr');
                    rows.forEach((row, ri) => {
                        const rect = row.getBoundingClientRect();
                        const cells = row.querySelectorAll('td');
                        const rowData = Array.from(cells).map(c => c.innerText.trim().replace(/\\n/g, '|'));
                        if (rowData.some(t => t !== '')) {
                            result.push({ti, ri, rect: {x: rect.x, y: rect.y, w: rect.width, h: rect.height}, data: rowData});
                        }
                    });
                });
                return JSON.stringify(result);
            }
        ''')
        print('Rows with position:')
        parsed = json.loads(rows_info)
        for r in parsed:
            print(f"  table{r['ti']} row{r['ri']}: x={r['rect']['x']:.0f},y={r['rect']['y']:.0f} data={r['data'][:6]}")
        
        await page.screenshot(path='daily_task/crm_call_page2.png')
        print('Screenshot saved')

asyncio.run(main())
