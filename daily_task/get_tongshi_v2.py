import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        # Navigate to CRM call page
        await page.goto('https://crm.vipthink.cn/customer/follow')
        await asyncio.sleep(3)
        
        # Try to get the call stats table
        cdp = await page.context.new_cdp_session(page)
        
        # Click 港澳CC02组
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 241, 'y': 280, 'button': 'none'})
        await asyncio.sleep(0.2)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 241, 'y': 280, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 241, 'y': 280, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        # Get visible text
        text = await page.evaluate('''() => document.body.innerText''')
        # Find 拨打 pattern
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if '拨打' in line or '拨通' in line or '通话' in line:
                print(f'Line {i}: {line[:100]}')
        
        # Also try to find tables
        tables = await page.evaluate('''
            () => {
                const tables = document.querySelectorAll('table');
                let result = [];
                tables.forEach((t, ti) => {
                    const rows = t.querySelectorAll('tr');
                    rows.forEach((r, ri) => {
                        const cells = r.querySelectorAll('td');
                        const rowData = Array.from(cells).map(c => c.innerText.trim().replace(/\\n/g, '|')).filter(t => t);
                        if (rowData.length > 0) result.push({ti, ri, data: rowData});
                    });
                });
                return JSON.stringify(result.slice(0, 50));
            }
        ''')
        print('Tables:', tables[:3000] if tables else 'None')

asyncio.run(main())
