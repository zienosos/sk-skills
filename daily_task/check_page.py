#!/usr/bin/env python3
"""Check current page content"""
from playwright.sync_api import sync_playwright
import sys
sys.stdout.reconfigure(encoding='utf-8')

PORT = 18998

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp(f"http://localhost:{PORT}", timeout=8000)
    ctx = browser.contexts[0]
    page = ctx.pages[0]
    
    print(f"URL: {page.url}")
    body = page.inner_text('body')
    print(f"Body (first 1000): {body[:1000]}")
    
    # Check table
    result = page.evaluate("""
        () => {
            const rows = document.querySelectorAll('.el-table__body-wrapper tbody tr');
            const data = [];
            rows.forEach((row, i) => {
                const cells = row.querySelectorAll('td');
                if (cells.length >= 3) {
                    data.push({
                        cols: cells.length,
                        first3: Array.from(cells).slice(0,3).map(c => c.innerText.trim().substring(0,20))
                    });
                }
            });
            return data;
        }
    """)
    print(f"Table rows: {result}")
    
    browser.close()
