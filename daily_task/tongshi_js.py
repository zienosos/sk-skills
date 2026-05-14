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
        
        # Try using JavaScript to find and click the expand buttons
        # Look for elements with class or attribute related to expand
        result = await page.evaluate('''
            () => {
                // Find all clickable elements near the 层级 column
                const allElements = document.querySelectorAll('*');
                let expandCandidates = [];
                allElements.forEach(el => {
                    const style = window.getComputedStyle(el);
                    const rect = el.getBoundingClientRect();
                    if (rect.height > 0 && rect.width > 0 && rect.y > 160 && rect.y < 350) {
                        const text = el.innerText.trim();
                        if (text.length < 10 && (text.includes('展开') || text.includes('ˇ') || text.includes('▸') || text.includes('▶') || el.className.includes('expand') || el.className.includes('tree'))) {
                            expandCandidates.push({
                                tag: el.tagName,
                                class: el.className,
                                text: text,
                                x: Math.round(rect.x),
                                y: Math.round(rect.y),
                                w: Math.round(rect.width),
                                h: Math.round(rect.height)
                            });
                        }
                    }
                });
                return JSON.stringify(expandCandidates.slice(0, 30));
            }
        ''')
        print('Expand candidates:')
        print(result)
        
        await page.screenshot(path='daily_task/crm_find.png')

asyncio.run(main())
