import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://localhost:9222')
        page = browser.contexts[0].pages[0]
        
        print(f'Current URL: {page.url}')
        await page.screenshot(path='final_result.png')
        print('Screenshot saved')
        
        content = await page.content()
        if '同类商品' in content or '已购买' in content:
            print('结果：该号码已注册过此产品')
        elif '成功' in content or '恭喜' in content or '领取' in content:
            print('结果：注册成功！')
        elif '5666' in page.url:
            print('结果：跳转到了其他页面，可能注册成功')
        else:
            print('结果：请查看截图')
        
        await browser.close()

asyncio.run(main())
