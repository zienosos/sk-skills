import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        await page.goto('https://cc.vipthink.cn/#/tongji/cc_call_phone')
        await asyncio.sleep(3)
        
        # Get the HTML of the table area
        html = await page.evaluate('''
            () => {
                const tables = document.querySelectorAll('table');
                let result = [];
                tables.forEach((table, ti) => {
                    result.push({
                        tableIndex: ti,
                        html: table.outerHTML.substring(0, 2000)
                    });
                });
                return JSON.stringify(result);
            }
        ''')
        print('Table HTML:')
        print(html[:5000])
        
        # Also look at the div structure around the table
        divs = await page.evaluate('''
            () => {
                const divs = document.querySelectorAll('.el-table__row, .el-table__body');
                let result = [];
                divs.forEach((d, i) => {
                    const rect = d.getBoundingClientRect();
                    result.push({
                        tag: d.tagName,
                        class: d.className,
                        id: d.id,
                        rect: {x: Math.round(rect.x), y: Math.round(rect.y), w: Math.round(rect.width), h: Math.round(rect.height)},
                        inner: d.innerHTML.substring(0, 200)
                    });
                });
                return JSON.stringify(result.slice(0, 10));
            }
        ''')
        print('Div structure:')
        print(divs[:3000])

asyncio.run(main())
