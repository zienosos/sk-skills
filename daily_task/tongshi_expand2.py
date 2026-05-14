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
        
        # Click "展开" button in header (层级 column)
        # Based on the image, it's a text link "展开" next to "层级"
        # Let's try clicking at the top of the table header area
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 280, 'y': 172, 'button': 'none'})
        await asyncio.sleep(0.2)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 280, 'y': 172, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 280, 'y': 172, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        # Check if rows expanded
        text = await page.evaluate('''() => document.body.innerText''')
        print('After click text (first 5000):')
        print(text[:5000])
        
        # Get table rows again
        tables = await page.evaluate('''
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
                            result.push({ti, ri, y: Math.round(rect.y), data: rowData.slice(0,8)});
                        }
                    });
                });
                return JSON.stringify(result);
            }
        ''')
        print('\\nTable rows after expand:')
        print(tables[:8000] if tables else 'None')

asyncio.run(main())
