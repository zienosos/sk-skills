import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Expand both groups fully - click 02组 first
        cdp = await page.context.new_cdp_session(page)
        
        # Click on 02组 in sidebar to expand
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 241, 'y': 280, 'button': 'none'})
        await asyncio.sleep(0.2)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 241, 'y': 280, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 241, 'y': 280, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(1.5)
        
        # Get all table data
        table_data = await page.evaluate('''
            () => {
                const tables = document.querySelectorAll('table');
                let result = [];
                tables.forEach((table, ti) => {
                    if (ti === 1) {
                        const rows = table.querySelectorAll('tr');
                        rows.forEach((row, ri) => {
                            const cells = row.querySelectorAll('td');
                            const rowData = Array.from(cells).map(c => c.innerText.trim().replace(/\\n/g, '|'));
                            if (rowData.some(t => t !== '')) result.push({ri, data: rowData});
                        });
                    }
                });
                return JSON.stringify(result);
            }
        ''')
        print(table_data)

asyncio.run(main())