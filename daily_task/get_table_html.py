import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # First expand 03组 by clicking on it
        cdp = await page.context.new_cdp_session(page)
        
        # Find and click 港澳CC03组 - need to find the right coordinates
        # Let's first try clicking at the position where 03组 dropdown would be
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 241, 'y': 234, 'button': 'none', 'clickCount': 0})
        await asyncio.sleep(0.3)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 241, 'y': 234, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 241, 'y': 234, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        # Now get the table HTML
        table_html = await page.evaluate('''
            () => {
                // Find all tables
                const tables = document.querySelectorAll('table');
                let result = '';
                tables.forEach((table, ti) => {
                    result += `\\n=== TABLE ${ti} ===\\n`;
                    const rows = table.querySelectorAll('tr');
                    rows.forEach((row, ri) => {
                        const cells = row.querySelectorAll('td, th');
                        const cellTexts = Array.from(cells).map(c => c.innerText.trim().replace(/\\n/g, '|')).join(' || ');
                        if (cellTexts) result += `Row${ri}: ${cellTexts}\\n`;
                    });
                });
                return result;
            }
        ''')
        print('TABLE HTML:')
        print(table_html)
        
        await page.screenshot(path='cc_table.png', full_page=True)
        print('Screenshot saved')

asyncio.run(main())