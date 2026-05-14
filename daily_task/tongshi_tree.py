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
        
        # Find ALL elements with specific tree-related classes or text
        result = await page.evaluate('''
            () => {
                // Find any element with text containing 港澳
                const allEls = document.querySelectorAll('*');
                let hongKongEls = [];
                allEls.forEach(el => {
                    const text = el.innerText || '';
                    if (text.includes('港澳CC') || (text.length > 3 && text.length < 15 && !el.querySelector('*') && !text.includes('\\n'))) {
                        const rect = el.getBoundingClientRect();
                        if (rect.height > 5 && rect.width > 20) {
                            hongKongEls.push({
                                tag: el.tagName,
                                text: text.substring(0, 50),
                                x: Math.round(rect.x),
                                y: Math.round(rect.y),
                                visible: rect.width > 0 && rect.height > 0
                            });
                        }
                    }
                });
                return JSON.stringify(hongKongEls.slice(0, 50));
            }
        ''')
        print('Elements with 港澳CC or small text:')
        print(result[:5000])
        
        # Also try to find the tree structure
        tree = await page.evaluate('''
            () => {
                // Look for el-tree-node, el-tree-item, or similar
                const trees = document.querySelectorAll('.el-tree, .el-tree-node, [class*="tree"]');
                let result = [];
                trees.forEach(t => {
                    result.push({
                        tag: t.tagName,
                        class: t.className,
                        rect: {x: Math.round(t.getBoundingClientRect().x), y: Math.round(t.getBoundingClientRect().y)}
                    });
                });
                return JSON.stringify(result);
            }
        ''')
        print('\\nTree elements:')
        print(tree)

asyncio.run(main())
