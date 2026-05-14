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
        
        # Try to show expand icons and click them
        result = await page.evaluate('''
            () => {
                // Find all expand icons and remove display:none
                const icons = document.querySelectorAll('.el-table__expand-icon');
                icons.forEach(icon => {
                    icon.style.display = '';
                    console.log('Unhidden:', icon.innerHTML);
                });
                
                // Also try to find the expand icon's parent link
                const links = document.querySelectorAll('a[href*="expand"], .expand-icon');
                links.forEach(l => console.log('Found link:', l.outerHTML));
                
                // Try triggering expand on row click
                const rows = document.querySelectorAll('.el-table__row');
                rows.forEach((row, i) => {
                    row.addEventListener('click', () => console.log('Row clicked:', i));
                });
                
                // Check if tree data exists
                const treeStore = document.querySelector('[class*="tree-store"]');
                console.log('Tree store:', treeStore ? 'found' : 'not found');
                
                return {
                    expandIconCount: icons.length,
                    rowCount: rows.length
                };
            }
        ''')
        print('Result:', result)
        
        # Now try clicking on the expand icon for row 1 (03组)
        cdp = await page.context.new_cdp_session(page)
        
        await page.screenshot(path='daily_task/crm_before_expand.png')
        
        # Click on row 1's expand icon area
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': 231, 'y': 219, 'button': 'none'})
        await asyncio.sleep(0.2)
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mousePressed', 'x': 231, 'y': 219, 'button': 'left', 'clickCount': 1})
        await cdp.send('Input.dispatchMouseEvent', {'type': 'mouseReleased', 'x': 231, 'y': 219, 'button': 'left', 'clickCount': 1})
        await asyncio.sleep(2)
        
        text = await page.evaluate('''() => document.body.innerText''')
        print('After click on row 1:')
        lines = text.split('\n')
        for i, l in enumerate(lines):
            if any(k in l for k in ['H00', '赵', '陈', '杨', '周', '李', '罗', '潘', '嘉', '敏', '广', '柱']):
                print(f'  {i}: {l[:80]}')
        
        await page.screenshot(path='daily_task/crm_after_expand.png')

asyncio.run(main())
