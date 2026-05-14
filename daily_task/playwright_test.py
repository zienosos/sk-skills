#!/usr/bin/env python3
"""Test Playwright browser launch"""
from playwright.sync_api import sync_playwright
import sys
sys.stdout.reconfigure(encoding='utf-8')

print("Starting Playwright test...")

with sync_playwright() as p:
    print("Launching chromium...")
    browser = p.chromium.launch(
        headless=True,
        args=['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage']
    )
    print(f"Browser launched: {browser}")
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080}
    )
    page = context.new_page()
    print(f"Page created: {page}")
    page.goto("https://www.google.com", timeout=15000)
    print(f"Navigated to: {page.url}")
    print(f"Title: {page.title()}")
    page.screenshot(path='C:/Users/wangzengzeng/Desktop/pw_test.png')
    print("Screenshot saved")
    browser.close()
    print("Done!")
