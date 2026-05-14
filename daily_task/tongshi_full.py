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
        
        # Expand ALL groups by clicking the global "展开" in header
        # The header expand link is at 层级 column
        # Also click each group row's expand icon
        
        # First expand 03组 (icon at x=241, y=233)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 238, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(1)
        
        # Then expand 02组 (icon at x=241, y=280) 
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 285, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        # Get complete table data
        # Also check the page text for all CC names
        text = await page.evaluate('''() => document.body.innerText''')
        lines = text.split('\n')
        print('=== All CC-related lines ===')
        for i, line in enumerate(lines):
            if any(n in line for n in ['杨溥', '周春华', '李忠熹', '余景驰', '陈振成', '罗家欣', '潘海丽', '陈迪鑫', '赵广柱', '嘉辉', '忠熹', '小羊', '敏玲', '子龙', '吉柚', '浩文', '佳海', '金定', '罗特', '礼萍', '金雅']):
                context = lines[max(0,i-1):i+5]
                print(f'Line {i}: {line[:80]}')
                for j, ctx in enumerate(context):
                    print(f'  +{j}: {ctx[:80]}')
                print()
        
        # Get the actual table structure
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
                            if (rowData.some(t => t !== '')) {
                                result.push({ri, level: row.className, data: rowData.slice(0, 10)});
                            }
                        });
                    }
                });
                return JSON.stringify(result);
            }
        ''')
        
        parsed = json.loads(all_rows)
        print('\\n=== Table rows ===')
        for r in parsed:
            if r['data'][0] and r['data'][0] != '':
                print(f"Row {r['ri']} [{r['level']}]: {r['data']}")

asyncio.run(main())
