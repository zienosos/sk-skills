#!/usr/bin/env python3
"""Navigate and wait for data, then filter"""
from playwright.sync_api import sync_playwright
import sys, time
sys.stdout.reconfigure(encoding='utf-8')

PORT = 18998

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp(f"http://localhost:{PORT}", timeout=8000)
    ctx = browser.contexts[0]
    page = ctx.pages[0]
    
    print("Navigating...")
    page.goto("https://cc.vipthink.cn/#/student/cc_m_list", timeout=20000)
    page.wait_for_load_state("networkidle", timeout=15000)
    
    # Wait for initial data to load
    print("Waiting for data...")
    page.wait_for_timeout(8000)
    
    # Check if data loaded
    result = page.evaluate("""
        () => {
            const rows = document.querySelectorAll('.el-table__body-wrapper tbody tr');
            return {rows: rows.length, url: window.location.href};
        }
    """)
    print(f"After wait: {result}")
    
    # Apply filter via URL
    print("Navigating with filter...")
    page.goto("https://cc.vipthink.cn/#/student/cc_m_list?admin_group_list=8,70,172&main_type=today_lesson_end", timeout=20000)
    page.wait_for_timeout(8000)
    
    result2 = page.evaluate("""
        () => {
            const rows = document.querySelectorAll('.el-table__body-wrapper tbody tr');
            return {rows: rows.length, url: window.location.href};
        }
    """)
    print(f"After filter URL: {result2}")
    
    # Try clicking user group cascader
    print("Clicking user group cascader...")
    page.evaluate("""
        () => {
            const cascaders = document.querySelectorAll('.el-cascader');
            if (cascaders.length > 0) {
                cascaders[cascaders.length - 1].click(); // Last cascader is usually user group
            }
        }
    """)
    page.wait_for_timeout(2000)
    
    page.screenshot(path='C:/Users/wangzengzeng/Desktop/crm_reload.png', full_page=False)
    
    result3 = page.evaluate("""
        () => {
            const rows = document.querySelectorAll('.el-table__body-wrapper tbody tr');
            const cascaders = document.querySelectorAll('.el-cascader-node');
            return {
                rows: rows.length,
                cascaderNodes: cascaders.length,
                nodes: Array.from(cascaders).slice(0, 10).map(n => n.querySelector('.el-cascader-node__label')?.innerText || n.innerText?.trim() || '')
            };
        }
    """)
    print(f"After cascader open: {result3}")
    
    browser.close()
