#!/usr/bin/env python3
"""Click filter buttons and get data"""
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
    
    # Click "今日完课" tab (at x=1037, y=70)
    page.mouse.click(1037, 70)
    print("Clicked 今日完课 tab")
    page.wait_for_timeout(3000)
    
    # Check data
    result = page.evaluate("""
        () => {
            const rows = document.querySelectorAll('.el-table__body-wrapper tbody tr');
            const data = [];
            rows.forEach(row => {
                const cells = row.querySelectorAll('td');
                if (cells.length >= 5) {
                    data.push({
                        cols: cells.length,
                        sample: Array.from(cells).slice(0,5).map(c => c.innerText.trim().substring(0,15))
                    });
                }
            });
            return {rows: rows.length, data: data.slice(0,5)};
        }
    """)
    print(f"After clicking 今日完课: {result}")
    
    # Also try clicking the 用户群 filter "全部" button
    # It's likely at x=583, y=70
    page.mouse.click(583, 70)
    print("Clicked 全部 filter")
    page.wait_for_timeout(3000)
    
    # Now try opening the user group filter
    result2 = page.evaluate("""
        () => {
            // Find all buttons that say 全部
            const btns = document.querySelectorAll('button, .el-button');
            const allBtns = [];
            btns.forEach((b, i) => {
                const text = b.innerText.trim();
                if (text === '全部') {
                    const rect = b.getBoundingClientRect();
                    allBtns.push({i, x: rect.x, y: rect.y, w: rect.width, h: rect.height, visible: rect.width > 0});
                }
            });
            return allBtns;
        }
    """)
    print(f"'全部' buttons: {result2}")
    
    page.screenshot(path='C:/Users/wangzengzeng/Desktop/crm_filters.png', full_page=False)
    
    # Try to find and click user group filter
    result3 = page.evaluate("""
        () => {
            // Find all form item labels
            const labels = document.querySelectorAll('.el-form-item__label');
            const labelData = [];
            labels.forEach(l => {
                const text = l.innerText.trim();
                if (text) labelData.push(text);
            });
            return labelData;
        }
    """)
    print(f"Form labels: {result3}")
    
    browser.close()
