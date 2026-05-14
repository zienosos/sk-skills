#!/usr/bin/env python3
"""Click user group label to open cascader"""
from playwright.sync_api import sync_playwright
import sys
sys.stdout.reconfigure(encoding='utf-8')

PORT = 18998

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp(f"http://localhost:{PORT}", timeout=8000)
    ctx = browser.contexts[0]
    page = ctx.pages[0]
    
    page.goto("https://cc.vipthink.cn/#/student/cc_m_list?admin_group_list=8,70,172&main_type=today_lesson_end", timeout=20000)
    page.wait_for_timeout(5000)
    
    # Try clicking at 用户群 label center
    page.mouse.click(1485, 234)  # center of 用户群 label
    print("Clicked at (1485, 234)")
    page.wait_for_timeout(3000)
    
    page.screenshot(path='C:/Users/wangzengzeng/Desktop/crm_label_click.png', full_page=False)
    
    # Check if cascader opened
    result = page.evaluate("""
        () => {
            const nodes = document.querySelectorAll('.el-cascader-node');
            const visible = Array.from(nodes).filter(n => {
                const r = n.getBoundingClientRect();
                return r.width > 0 && r.height > 0;
            });
            return {
                totalNodes: nodes.length,
                visibleNodes: visible.length,
                visibleTexts: visible.slice(0, 10).map(n => n.querySelector('.el-cascader-node__label')?.innerText || n.innerText?.trim() || '')
            };
        }
    """)
    print(f"After click: {result}")
    
    browser.close()
