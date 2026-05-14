import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Navigate to the call statistics page
        await page.goto('https://cc.vipthink.cn/#/tongji/cc?admin_group_list=8&admin_group_tongji_level=0&tongji_type=1&opt_date_type=1&start_time=2026-05-11&sort=__name&order=asc&page_count=10')
        await asyncio.sleep(4)
        
        await page.screenshot(path='daily_task/crm_call.png')
        
        text = await page.evaluate('''() => document.body.innerText''')
        print('Text length:', len(text))
        print('Text:', text[:3000])
        
        # Try to get all table data
        data = await page.evaluate('''
            () => {
                const tables = document.querySelectorAll('table');
                let result = [];
                tables.forEach((t, ti) => {
                    const rows = t.querySelectorAll('tr');
                    rows.forEach((r, ri) => {
                        const cells = r.querySelectorAll('td');
                        const rowData = Array.from(cells).map(c => c.innerText.trim().replace(/\\n/g, '|'));
                        if (rowData.some(t => t !== '')) result.push({ti, ri, data: rowData});
                    });
                });
                return JSON.stringify(result);
            }
        ''')
        print('Table data:', data[:5000] if data else 'None')

asyncio.run(main())
