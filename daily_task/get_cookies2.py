#!/usr/bin/env python3
"""Get cookies using launch_persistent_context"""
from playwright.sync_api import sync_playwright
import sys, os, json
sys.stdout.reconfigure(encoding='utf-8')

chrome_profile = os.path.join(os.environ['LOCALAPPDATA'], 'Google', 'Chrome', 'User Data', 'Default')
cookie_file = 'C:/Users/wangzengzeng/Desktop/crm_cookies.json'

print(f"Chrome profile: {chrome_profile}")

with sync_playwright() as p:
    try:
        # Use launch_persistent_context
        context = p.chromium.launch_persistent_context(
            user_data_dir=chrome_profile,
            headless=False,
            args=['--no-first-run', '--no-default-browser-check']
        )
        print("Persistent context launched!")
        
        page = context.pages[0] if context.pages else context.new_page()
        
        page.goto("https://cc.vipthink.cn", timeout=15000)
        page.wait_for_timeout(3000)
        print(f"URL: {page.url}")
        print(f"Title: {page.title()}")
        
        if 'login' in page.url:
            print("LOGIN REQUIRED")
            page.screenshot(path='C:/Users/wangzengzeng/Desktop/crm_need_login.png')
        else:
            page.goto("https://cc.vipthink.cn/#/student/cc_m_list?admin_group_list=8,70,172&main_type=today_lesson_end", timeout=15000)
            page.wait_for_timeout(5000)
            print(f"Final URL: {page.url}")
            
            cookies = context.cookies(["https://cc.vipthink.cn"])
            print(f"Got {len(cookies)} cookies")
            
            with open(cookie_file, 'w') as f:
                json.dump(cookies, f, indent=2, default=str)
            print(f"Cookies saved to: {cookie_file}")
            
            page.screenshot(path='C:/Users/wangzengzeng/Desktop/crm_logged.png')
            print("Screenshot saved")
        
        context.close()
    except Exception as e:
        print(f"Error: {e}")
        import traceback; traceback.print_exc()
