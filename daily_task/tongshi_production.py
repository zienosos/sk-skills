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
                document.querySelectorAll('.el-table__expand-icon').forEach(i => i.style.display = '');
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

        text = await page.evaluate('''() => document.body.innerText''')
        lines = text.split('\n')

        guhua = ''
        for line in lines:
            if '\u56fa\u5316' in line or '\u6570\u636e\u56fa\u5316' in line:
                guhua = line.strip()
                break

        html = await page.evaluate('''() => document.body.innerHTML''')
        rows_html = re.findall(r'<tr[^>]*class="el-table__row[^"]*"[^>]*>(.*?)</tr>', html, re.DOTALL)

        cc_02 = []
        cc_03 = []
        current_group = None

        for row_html in rows_html:
            cells = re.findall(r'<td[^>]*>(.*?)</td>', row_html, re.DOTALL)
            clean = [re.sub(r'<[^>]+>', '', c).strip().replace('\n', '|') for c in cells]
            name = clean[0].strip() if clean else ''

            if name == '\u6e2f\u6fb3CC03\u7ec4':
                current_group = '03'
            elif name == '\u6e2f\u6fb3CC02\u7ec4':
                current_group = '02'
            elif name == '\u6e2f\u6fb3CC01\u7ec4' or name == '[\u5168\u90e8]':
                current_group = None
            elif current_group and name and name != '[\u5168\u90e8]':
                try:
                    bai = int(clean[3]) if clean[3].isdigit() else 0
                    shi = int(clean[6]) if clean[6].isdigit() else 0
                    if current_group == '02':
                        cc_02.append({'name': name, 'b': bai, 't': shi})
                    else:
                        cc_03.append({'name': name, 'b': bai, 't': shi})
                except:
                    pass

        print('guhua:', guhua)
        print('02:', cc_02)
        print('03:', cc_03)

        avg_02_b = sum(c['b'] for c in cc_02) / len(cc_02)
        avg_02_t = sum(c['t'] for c in cc_02) / len(cc_02)
        avg_03_b = sum(c['b'] for c in cc_03) / len(cc_03)
        avg_03_t = sum(c['t'] for c in cc_03) / len(cc_03)

        print(f'avg_02: bai={avg_02_b:.1f}, shi={avg_02_t:.1f}')
        print(f'avg_03: bai={avg_03_b:.1f}, shi={avg_03_t:.1f}')

        below_02 = [c for c in cc_02 if c['b'] < avg_02_b and c['t'] < avg_02_t]
        below_03 = [c for c in cc_03 if c['b'] < avg_03_b and c['t'] < avg_03_t]

        print('below_02:', [(c['name'], f"{c['b']}b/{c['t']}t") for c in below_02])
        print('below_03:', [(c['name'], f"{c['b']}b/{c['t']}t") for c in below_03])

asyncio.run(main())
