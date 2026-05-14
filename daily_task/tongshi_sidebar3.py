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
        
        # Look for all clickable elements in the sidebar area (x < 230)
        all_elements = await page.evaluate('''
            () => {
                const allEls = document.querySelectorAll('*');
                let items = [];
                allEls.forEach(el => {
                    const rect = el.getBoundingClientRect();
                    if (rect.x < 230 && rect.x > 0 && rect.height > 5 && rect.width > 20 && rect.y > 50 && rect.y < 1200) {
                        const text = el.innerText?.trim();
                        const tag = el.tagName;
                        const hasChildren = el.querySelector('*') !== null;
                        if (text && text.length > 0 && text.length < 50 && !text.includes('\\n')) {
                            items.push({
                                tag,
                                text,
                                x: Math.round(rect.x),
                                y: Math.round(rect.y),
                                w: Math.round(rect.width),
                                h: Math.round(rect.height),
                                clickable: hasChildren
                            });
                        }
                    }
                });
                return JSON.stringify(items.sort((a,b) => a.y - b.y));
            }
        ''')
        
        items = json.loads(all_elements)
        print('All sidebar elements:')
        for it in items:
            print(f"  [{it['tag']}] x={it['x']} y={it['y']} '{it['text'][:40]}' clickable={it['clickable']}")
        
        # Try clicking on CC运营统计 to expand it
        cc_yx = next(((it['x'], it['y']) for it in items if 'CC运营统计' in it['text']), None)
        if cc_yx:
            print(f'\\nClicking CC运营统计 at {cc_yx}')
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': cc_yx[0]+5, 'y': cc_yx[1]+5, 'button': 'none'})
            await asyncio.sleep(0.1)
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': cc_yx[0]+5, 'y': cc_yx[1]+5, 'button': 'left', 'clickCount': 1})
            await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': cc_yx[0]+5, 'y': cc_yx[1]+5, 'button': 'left', 'clickCount': 1})
            await asyncio.sleep(1.5)
            
            # Re-scan sidebar
            all_elements2 = await page.evaluate('''
                () => {
                    const allEls = document.querySelectorAll('*');
                    let items = [];
                    allEls.forEach(el => {
                        const rect = el.getBoundingClientRect();
                        if (rect.x < 230 && rect.x > 0 && rect.height > 5 && rect.width > 20 && rect.y > 800 && rect.y < 1200) {
                            const text = el.innerText?.trim();
                            if (text && text.length > 1 && text.length < 50 && !text.includes('\\n')) {
                                items.push({
                                    text,
                                    x: Math.round(rect.x),
                                    y: Math.round(rect.y)
                                });
                            }
                        }
                    });
                    return JSON.stringify(items.sort((a,b) => a.y - b.y));
                }
            ''')
            print('After click, items in 800-1200 range:')
            for it in json.loads(all_elements2):
                print(f"  {it['text']} at x={it['x']} y={it['y']}")
        
        await page.screenshot(path='daily_task/crm_sidebar_expand.png')

asyncio.run(main())
