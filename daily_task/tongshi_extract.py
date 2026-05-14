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
        
        # Expand 03组
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 238, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 238, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(0.8)
        
        # Expand 02组
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 246, 'y': 285, 'button': 'none'})
        await asyncio.sleep(0.1)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 246, 'y': 285, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        # Get full text and extract data for each CC
        text = await page.evaluate('''() => document.body.innerText''')
        
        # Split by CC names and extract their row data
        # The data format is: Name | Status | Col3 | Col4 | Col5 | Col6 | Col7 | Col8 | Col9 | Col10
        # Based on columns: 层级|电话状态|持续时长|拨打总数|未拨通数|已拨通数|拨通总时长|拨通率|平均拨通时间
        
        # Find all CC names and extract their row data
        cc_names_03 = ['杨溥', '周春华', '李忠熹', '余景驰', '陈振成', '罗家欣', '潘海丽', '陈迪鑫']
        cc_names_02 = ['林佳海', '罗智权', '陈嘉辉', '陈金定', '詹敏玲', '杨浩文', '余子龙', '杨礼萍', '刘金雅', '赵广柱']
        
        # Extract each CC's data by finding the name and getting surrounding lines
        lines = text.split('\n')
        
        def extract_cc_data(name):
            for i, line in enumerate(lines):
                if line.strip() == name:
                    # The data should be in the next few cells
                    # Get the full row context
                    row_lines = lines[i:i+1]
                    # The cells are separated by | or multiple newlines
                    # Actually the table structure puts each cell on a new line
                    # Let's find the row structure
                    data_start = i
                    # Go back to find the start of this row
                    while data_start > 0 and lines[data_start-1].strip() == '':
                        data_start -= 1
                    # Collect all cells in this row
                    row_data = []
                    for j in range(data_start, min(data_start+12, len(lines))):
                        cell = lines[j].strip()
                        row_data.append(cell)
                    return row_data
            return None
        
        print('=== 03组 Individual Data ===')
        data_03 = []
        for name in cc_names_03:
            row = extract_cc_data(name)
            if row:
                print(f'{name}: {row}')
                data_03.append({'name': name, 'data': row})
            else:
                print(f'{name}: NOT FOUND')
        
        print('\\n=== 02组 Individual Data ===')
        data_02 = []
        for name in cc_names_02:
            row = extract_cc_data(name)
            if row:
                print(f'{name}: {row}')
                data_02.append({'name': name, 'data': row})
            else:
                print(f'{name}: NOT FOUND')
        
        # Get timestamp
        time_lines = [l for l in lines if '2026' in l or '今天' in l or '截止' in l]
        print('\\nTime lines:', time_lines[:5])

asyncio.run(main())
