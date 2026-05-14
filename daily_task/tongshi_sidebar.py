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
        
        # Find sidebar elements - look at the tree structure
        sidebar = await page.evaluate('''
            () => {
                const allText = document.querySelectorAll('*');
                let items = [];
                allText.forEach(el => {
                    const style = window.getComputedStyle(el);
                    const rect = el.getBoundingClientRect();
                    if (rect.x < 230 && rect.x > 0 && rect.height > 15 && rect.width > 50 && rect.y > 150 && rect.y < 800) {
                        const text = el.innerText?.trim();
                        if (text && text.length > 1 && text.length < 30 && !text.includes('\\n')) {
                            items.push({
                                text,
                                x: Math.round(rect.x),
                                y: Math.round(rect.y),
                                w: Math.round(rect.width),
                                h: Math.round(rect.height)
                            });
                        }
                    }
                });
                return JSON.stringify(items.sort((a,b) => a.y - b.y));
            }
        ''')
        print('Sidebar items:')
        print(sidebar[:5000])
        
        await page.screenshot(path='daily_task/crm_sidebar.png')
        print('Screenshot saved')

asyncio.run(main())
