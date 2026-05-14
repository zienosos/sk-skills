import asyncio
import sys
sys.stdout.reconfigure(encoding='utf-8')
import json
import re
from datetime import datetime
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]

        await page.goto('https://cc.vipthink.cn/#/tongji/cc_call_phone')
        await asyncio.sleep(3)

        cdp = await page.context.new_cdp_session(page)

        await page.evaluate('() => { document.querySelectorAll(".el-table__expand-icon").forEach(i => i.style.display = ""); }')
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

        text = await page.evaluate('() => document.body.innerText')
        html = await page.evaluate('() => document.body.innerHTML')

        guhua_line = ''
        for line in text.split('\n'):
            if '固化' in line:
                guhua_line = line.strip()
                break

        rows_html = re.findall(r'<tr[^>]*class="el-table__row[^"]*"[^>]*>(.*?)</tr>', html, re.DOTALL)

        cc_02 = []
        cc_03 = []
        seen = set()
        current_group = None

        for row_html in rows_html:
            cells = re.findall(r'<td[^>]*>(.*?)</td>', row_html, re.DOTALL)
            clean = [re.sub(r'<[^>]+>', '', c).strip().replace('\n', '|') for c in cells]
            name = clean[0].strip() if clean else ''

            if '港澳CC03组' in name:
                current_group = '03'
                seen.clear()
            elif '港澳CC02组' in name:
                current_group = '02'
                seen.clear()
            elif '港澳CC01组' in name or '[全部]' in name:
                current_group = None
            elif current_group and name and '[全部]' not in name and name not in seen:
                seen.add(name)
                try:
                    bai = int(clean[3]) if clean[3].isdigit() else 0
                    shi = int(clean[6]) if clean[6].isdigit() else 0
                    rec = {'name': name, 'b': bai, 't': shi}
                    if current_group == '02':
                        cc_02.append(rec)
                    else:
                        cc_03.append(rec)
                except:
                    pass

        now = datetime.now()
        ts = now.strftime('%m月%d日 %H:%M')

        print('固化:', guhua_line)
        print('时间:', ts)
        print('02组:', cc_02)
        print('03组:', cc_03)

        avg_02_b = sum(c['b'] for c in cc_02) / len(cc_02)
        avg_02_t = sum(c['t'] for c in cc_02) / len(cc_02)
        avg_03_b = sum(c['b'] for c in cc_03) / len(cc_03)
        avg_03_t = sum(c['t'] for c in cc_03) / len(cc_03)

        print('02均值: bai=%.1f, shi=%.1f' % (avg_02_b, avg_02_t))
        print('03均值: bai=%.1f, shi=%.1f' % (avg_03_b, avg_03_t))

        below_02 = [c for c in cc_02 if c['b'] < avg_02_b and c['t'] < avg_02_t]
        below_03 = [c for c in cc_03 if c['b'] < avg_03_b and c['t'] < avg_03_t]

        print('02组低于均值:')
        for c in below_02:
            print('  ', c['name'], c['b'], '次/', c['t'], '分')
        print('03组低于均值:')
        for c in below_03:
            print('  ', c['name'], c['b'], '次/', c['t'], '分')

        # Build messages
        def make_msg(gname, avg_b, avg_t, below_list, ts):
            parts = []
            for c in below_list:
                parts.append(c['name'] + '(' + str(c['b']) + '次/' + str(c['t']) + '分) ⬇️')
            below_str = ' '.join(parts) if parts else '无'
            return '\ud83d\udcde 当前通时通次播报（截止' + ts + '）\n\n' + \
                   '【' + gname + '】 拨打均值：' + str(round(avg_b)) + '次 通时均值：' + str(round(avg_t)) + '分钟\n\n' + \
                   '低于均值的CC：' + below_str + '\n\n' + \
                   '大家加油打电话啦！\ud83d\udc4d越努力越幸运！\ud83d\udd25'

        msg_02 = make_msg('港澳CC02组', avg_02_b, avg_02_t, below_02, ts)
        msg_03 = make_msg('港澳CC03组', avg_03_b, avg_03_t, below_03, ts)

        print('\n--- 02组 ---')
        print(msg_02)
        print('\n--- 03组 ---')
        print(msg_03)

        # Send
        import requests
        url02 = 'https://oapi.dingtalk.com/robot/send?access_token=93b759980ae566ac2131777f6de2b50441a9ab122dfcbe3801588ab0538b8c4c'
        r02 = requests.post(url02, json={'msgtype': 'text', 'text': {'content': msg_02}})
        print('02组发送:', r02.status_code, r02.text)

asyncio.run(main())
