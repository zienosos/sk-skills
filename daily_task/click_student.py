#!/usr/bin/env python3
"""Click on student name cell to open detail dialog"""
from playwright.sync_api import sync_playwright
import sys
sys.stdout.reconfigure(encoding='utf-8')

PORT = 18998

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp(f"http://localhost:{PORT}", timeout=8000)
    ctx = browser.contexts[0]
    page = ctx.pages[0]
    
    # Navigate
    page.goto("https://cc.vipthink.cn/#/student/cc_m_list?admin_group_list=8,70,172&main_type=today_lesson_end", timeout=20000)
    page.wait_for_timeout(5000)
    
    # Try clicking on each cell in each row to find the student name
    result = page.evaluate("""
        () => {
            const rows = document.querySelectorAll('.el-table__body-wrapper tbody tr');
            const results = [];
            rows.forEach((row, ri) => {
                const cells = row.querySelectorAll('td');
                cells.forEach((cell, ci) => {
                    const text = cell.innerText.trim();
                    // Clickable cells usually have buttons or links
                    const hasBtn = cell.querySelector('button, a, [role="button"]');
                    // Also try cells with specific styling
                    if (text && text.length > 1 && text.length < 20 && !text.match(/^\\d+$/) && hasBtn) {
                        results.push({row: ri, col: ci, text, hasButton: !!hasBtn});
                    }
                });
            });
            return results;
        }
    """)
    print(f"Clickable cells: {result}")
    
    # Try clicking the first student row
    result2 = page.evaluate("""
        () => {
            const rows = document.querySelectorAll('.el-table__body-wrapper tbody tr');
            if (rows.length === 0) return {error: 'no rows'};
            
            // Print all cell texts for row 0
            const cells = rows[0].querySelectorAll('td');
            const data = [];
            cells.forEach((c, i) => {
                const text = c.innerText.trim();
                const hasBtn = !!c.querySelector('button, a');
                data.push({col: i, text: text.substring(0, 30), hasBtn});
            });
            
            // Try clicking each cell in row 0
            let clickedCol = -1;
            for (let i = 0; i < Math.min(cells.length, 10); i++) {
                const cell = cells[i];
                const text = cell.innerText.trim();
                if (text && text !== '无') {
                    cell.click();
                    clickedCol = i;
                    return {clicked: i, text: text.substring(0, 30), totalCells: cells.length};
                }
            }
            return {data, clickedCol, error: 'no valid cell found'};
        }
    """)
    print(f"Click result: {result2}")
    page.wait_for_timeout(5000)
    
    # Check if dialog appeared
    result3 = page.evaluate("""
        () => {
            const dialogs = document.querySelectorAll('.el-dialog__wrapper');
            const visible = [];
            dialogs.forEach((d, i) => {
                if (d.offsetParent !== null) {
                    const text = d.innerText.substring(0, 300);
                    const tabs = d.querySelectorAll('.el-tabs__item');
                    visible.push({index: i, text, tabs: Array.from(tabs).map(t => t.innerText.trim())});
                }
            });
            
            // Also check for any visible overlay/modal
            const modals = document.querySelectorAll('.el-modal, .el-dialog, [class*="dialog"]');
            return {visibleDialogs: visible.length, dialogDetails: visible, modals: modals.length};
        }
    """)
    print(f"Dialog check: {result3}")
    
    page.screenshot(path='C:/Users/wangzengzeng/Desktop/crm_click_cell.png', full_page=False)
    print("Screenshot saved")
    
    browser.close()
