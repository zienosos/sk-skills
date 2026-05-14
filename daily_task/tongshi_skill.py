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
        
        # Get all visible text to understand page structure
        text = await page.evaluate('''() => document.body.innerText''')
        print('PAGE TEXT (first 3000):')
        print(text[:3000])
        print('===')
        
        # Try to find tables
        tables = await page.evaluate('''
            () => {
                const tables = document.querySelectorAll('table');
                let result = [];
                tables.forEach((table, ti) => {
                    const rows = table.querySelectorAll('tr');
                    rows.forEach((row, ri) => {
                        const cells = row.querySelectorAll('td');
                        const rowData = Array.from(cells).map(c => c.innerText.trim().replace(/\\n/g, '|'));
                        if (rowData.some(t => t !== '')) result.push({ti, ri, data: rowData});
                    });
                });
                return JSON.stringify(result);
            }
        ''')
        print('ALL TABLES:')
        print(tables[:10000] if tables else 'None')
        
        await page.screenshot(path='daily_task/crm_call_page.png')
        print('Screenshot saved')

asyncio.run(main())
