import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
import json
import re
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        await page.goto('https://cc.vipthink.cn/#/tongji/cc_call_phone')
        await asyncio.sleep(3)
        
        cdp = await page.context.new_cdp_session(page)
        
        await page.evaluate('''
            () => {
                const icons = document.querySelectorAll('.el-table__expand-icon');
                icons.forEach(icon => icon.style.display = '');
            }
        ''')
        await asyncio.sleep(0.3)
        
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 238, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(0.8)
        
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 285, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        # Get full HTML and extract data
        html = await page.evaluate('''() => document.body.innerHTML''')
        
        # Find all table rows with their content
        rows_html = re.findall(r'<tr[^>]*class="el-table__row[^"]*"[^>]*>(.*?)</tr>', html, re.DOTALL)
        
        print(f'Found {len(rows_html)} rows')
        cc_data = []
        
        for ri, row_html in enumerate(rows_html):
            # Extract text content from each cell
            cells = re.findall(r'<td[^>]*>(.*?)</td>', row_html, re.DOTALL)
            # Clean HTML tags from cells
            clean_cells = []
            for cell in cells:
                text = re.sub(r'<[^>]+>', '', cell).strip().replace('\\n', '|')
                text = text.replace('|', ' ', regex=True) if False else text
                clean_cells.append(text)
            
            if clean_cells and any(c.strip() for c in clean_cells):
                print(f'Row {ri}: {clean_cells[:10]}')
                
                # Check if this is an individual CC row (not a group header)
                name = clean_cells[0].strip()
                if name and name not in ['[全部]', '港澳CC03组', '港澳CC02组', '港澳CC01组', '']:
                    # This looks like an individual CC
                    # Parse the data: 拨打总数, 未拨通数, 已拨通数, 拨通总时长
                    try:
                        # Find numeric values
                        nums = [int(re.sub(r'[^0-9]', '', c)) for c in clean_cells[3:8] if re.sub(r'[^0-9]', '', c)]
                        if len(nums) >= 4:
                            cc_data.append({
                                'name': name,
                                '拨打总数': int(clean_cells[3]) if clean_cells[3].isdigit() else int(nums[0]) if nums else 0,
                                '未拨通数': int(clean_cells[4]) if clean_cells[4].isdigit() else int(nums[1]) if len(nums) > 1 else 0,
                                '已拨通数': int(clean_cells[5]) if clean_cells[5].isdigit() else int(nums[2]) if len(nums) > 2 else 0,
                                '拨通总时长': int(clean_cells[6]) if clean_cells[6].isdigit() else int(nums[3]) if len(nums) > 3 else 0,
                                'raw': clean_cells[:10]
                            })
                    except Exception as e:
                        print(f'  Parse error: {e}')
        
        print('\\n=== Extracted CC Data ===')
        for cc in cc_data:
            print(f"{cc['name']}: 拨打={cc['拨打总数']}, 拨通={cc['已拨通数']}, 时长={cc['拨通总时长']}")

asyncio.run(main())
