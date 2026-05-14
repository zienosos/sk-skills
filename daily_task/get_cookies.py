#!/usr/bin/env python3
"""Get cookies from user's actual Chrome profile and save for API use"""
from playwright.sync_api import sync_playwright
import sys, os, json
sys.stdout.reconfigure(encoding='utf-8')

chrome_profile = os.path.join(os.environ['LOCALAPPDATA'], 'Google', 'Chrome', 'User Data', 'Default')
cookie_file = 'C:/Users/wangzengzeng/Desktop/crm_cookies.json'

print(f"Chrome profile: {chrome_profile}")
print(f"Exists: {os.path.exists(chrome_profile)}")

with sync_playwright() as p:
    try:
        # Launch with actual profile
        browser = p.chromium.launch(
            headless=False,
            args=[
                f'--user-data-dir={chrome_profile}',
                '--no-first-run',
                '--no-default-browser-check',
            ]
        )
        print("Browser launched with user profile!")
        
        context = browser.contexts[0]
        page = context.new_page()
        
        # Go to CRM
        page.goto("https://cc.vipthink.cn", timeout=15000)
        page.wait_for_timeout(3000)
        print(f"URL: {page.url}")
        print(f"Title: {page.title()}")
        
        if 'login' in page.url:
            print("LOGIN REQUIRED in profile")
        else:
            # Navigate to target page
            page.goto("https://cc.vipthink.cn/#/student/cc_m_list?admin_group_list=8,70,172&main_type=today_lesson_end", timeout=15000)
            page.wait_for_timeout(5000)
            print(f"Final URL: {page.url}")
            
            # Get cookies
            cookies = context.cookies(["https://cc.vipthink.cn"])
            print(f"Got {len(cookies)} cookies")
            
            with open(cookie_file, 'w') as f:
                json.dump(cookies, f, indent=2)
            print(f"Cookies saved to: {cookie_file}")
            
            # Screenshot
            page.screenshot(path='C:/Users/wangzengzeng/Desktop/crm_profile_logged_in.png')
            print("Screenshot saved")
        
        browser.close()
    except Exception as e:
        print(f"Error: {e}")
        import traceback; traceback.print_exc()
