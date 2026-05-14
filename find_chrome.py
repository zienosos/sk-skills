import asyncio
from playwright.async_api import async_playwright
import os
import glob

# Try to find Chrome
chrome_paths = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe",
    r"%USERPROFILE%\AppData\Local\Google\Chrome\Application\chrome.exe",
]

# Also check registry
import winreg

def find_chrome_from_registry():
    try:
        key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe")
        value, _ = winreg.QueryValueEx(key, "")
        winreg.CloseKey(key)
        return value
    except:
        return None

chrome_path = find_chrome_from_registry()
if not chrome_path:
    # Try environment variables
    localappdata = os.environ.get('LOCALAPPDATA', '')
    if localappdata:
        possible_path = os.path.join(localappdata, r"Google\Chrome\Application\chrome.exe")
        if os.path.exists(possible_path):
            chrome_path = possible_path

print(f"Chrome path: {chrome_path}")

async def main():
    async with async_playwright() as p:
        if chrome_path and os.path.exists(chrome_path):
            print(f"Using Chrome at: {chrome_path}")
            # Try using the found Chrome
            browser = await p.chromium.launch(
                headless=False,
                executable_path=chrome_path
            )
        else:
            # Try auto-detection
            print("Trying auto-detection...")
            browser = await p.chromium.launch(headless=False)
        
        page = await browser.new_page()
        await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
        await page.wait_for_timeout(5000)
        
        print('Page loaded, URL:', page.url)
        await page.screenshot(path='chrome_browser.png')
        print('Screenshot saved')
        
        await browser.close()

asyncio.run(main())
