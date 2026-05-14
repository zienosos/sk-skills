import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        # Try to use the Chrome from the ms-playwright path that's already installed
        # and try to launch with user data dir
        try:
            browser = await p.chromium.launch_persistent_context(
                headless=False,
                user_data_dir=r'C:\Users\wangzengzeng\AppData\Local\Google\Chrome\User Data',
                args=['--no-first-run', '--no-default-browser-check']
            )
            page = browser.pages[0] if browser.pages else await browser.new_page()
            await page.goto('https://bizcenter-h5-cms.61info.cn/#/')
            await page.wait_for_load_state('networkidle')
            print(f'URL: {page.url}')
            await page.screenshot(path='result.png')
            print('Done')
            await browser.close()
        except Exception as e:
            print(f'Error: {e}')

asyncio.run(main())
