#!/usr/bin/env python3
"""Complete flow: filter -> get students -> click detail -> get recordings"""
from playwright.sync_api import sync_playwright
import sys, time
sys.stdout.reconfigure(encoding='utf-8')

PORT = 18998

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}")

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp(f"http://localhost:{PORT}", timeout=8000)
    ctx = browser.contexts[0]
    page = ctx.pages[0]
    
    # Step 1: Navigate to student list
    log("Step 1: Navigating to student list...")
    page.goto("https://cc.vipthink.cn/#/student/cc_m_list?admin_group_list=8,70,172&main_type=today_lesson_end", timeout=20000)
    page.wait_for_load_state("networkidle", timeout=15000)
    page.wait_for_timeout(3000)
    log(f"URL: {page.url}")
    
    # Step 2: Open user group cascader (用户群)
    log("Step 2: Opening user group filter...")
    result = page.evaluate("""
        () => {
            const formItems = document.querySelectorAll('.el-form-item');
            let cascaderIndex = -1;
            formItems.forEach((item, i) => {
                const label = item.querySelector('.el-form-item__label');
                if (label && label.innerText.trim() === '用户群') {
                    cascaderIndex = i;
                }
            });
            const cascaders = document.querySelectorAll('.el-cascader');
            if (cascaderIndex >= 0 && cascaders[cascaderIndex]) {
                cascaders[cascaderIndex].click();
                return {clicked: cascaderIndex};
            }
            return {error: 'not found', formItemsCount: formItems.length, cascadersCount: cascaders.length};
        }
    """)
    log(f"Cascader: {result}")
    page.wait_for_timeout(2000)
    
    # Step 3: Expand 海外益智港澳团队
    log("Step 3: Expanding 海外益智港澳团队...")
    page.evaluate("""
        () => {
            const nodes = document.querySelectorAll('.el-cascader-node');
            for (let n of nodes) {
                const label = n.querySelector('.el-cascader-node__label');
                if (label && label.innerText.trim() === '海外益智港澳团队') {
                    n.click();
                    return;
                }
            }
        }
    """)
    page.wait_for_timeout(1500)
    
    # Step 4: Select 港澳CC03组
    log("Step 4: Selecting 港澳CC03组...")
    r1 = page.evaluate("""
        () => {
            const nodes = document.querySelectorAll('.el-cascader-node');
            for (let n of nodes) {
                const label = n.querySelector('.el-cascader-node__label');
                if (label && label.innerText.trim() === '港澳CC03组') {
                    n.click();
                    return 'clicked 港澳CC03组';
                }
            }
            return 'not found';
        }
    """)
    log(f"Select 03: {r1}")
    page.wait_for_timeout(800)
    
    # Step 5: Expand again and select 港澳CC02组
    log("Step 5: Selecting 港澳CC02组...")
    page.evaluate("""
        () => {
            const nodes = document.querySelectorAll('.el-cascader-node');
            for (let n of nodes) {
                const label = n.querySelector('.el-cascader-node__label');
                if (label && label.innerText.trim() === '海外益智港澳团队') {
                    n.click();
                    return;
                }
            }
        }
    """)
    page.wait_for_timeout(1500)
    
    r2 = page.evaluate("""
        () => {
            const nodes = document.querySelectorAll('.el-cascader-node');
            for (let n of nodes) {
                const label = n.querySelector('.el-cascader-node__label');
                if (label && label.innerText.trim() === '港澳CC02组') {
                    n.click();
                    return 'clicked 港澳CC02组';
                }
            }
            return 'not found';
        }
    """)
    log(f"Select 02: {r2}")
    page.wait_for_timeout(1000)
    
    # Step 6: Press Enter to confirm
    log("Step 6: Confirming filter...")
    page.keyboard.press("Enter")
    page.wait_for_timeout(3000)
    
    # Step 7: Get table data
    log("Step 7: Getting student data...")
    result = page.evaluate("""
        () => {
            const rows = document.querySelectorAll('.el-table__body-wrapper tbody tr');
            const data = [];
            rows.forEach(row => {
                const cells = row.querySelectorAll('td');
                if (cells.length >= 24) {
                    data.push({
                        // Find the name (学生) and ID columns
                        // Based on data: col1=姓名, col2=ID
                        name: cells[1].innerText.trim(),
                        id: cells[2].innerText.trim(),
                        followup: cells[4].innerText.trim().substring(0, 60),
                        group: (cells[23].innerText.match(/港澳CC[\d]+组/)?.[0] || '')
                    });
                }
            });
            const pagination = document.querySelector('.el-pagination__total');
            return {
                rows: data.length,
                students: data,
                total: pagination?.innerText || ''
            };
        }
    """)
    log(f"Students: {result['rows']} | Total: {result['total']}")
    for s in result['students']:
        log(f"  {s['name']} ({s['id']}) | 组别:{s['group']}")
    
    page.screenshot(path='C:/Users/wangzengzeng/Desktop/crm_final_list.png')
    log("Screenshot saved")
    
    browser.close()
    log("Done!")
