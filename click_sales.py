import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        
        # Find CC page
        for ctx in browser.contexts:
            for pg in ctx.pages:
                if "cc.vipthink" in pg.url:
                    await pg.screenshot(path="cc_before_click.png")
                    print(f"Before click - URL: {pg.url}")
                    
                    # Get left menu elements
                    menu_html = await pg.inner_html('body')
                    print("Page content length:", len(menu_html))
                    
                    # Try to find and click 销售统计
                    try:
                        # Wait for element
                        await pg.wait_for_timeout(2000)
                        
                        # Get all clickable elements
                        elements = await pg.query_selector_all('*')
                        print(f"Total elements: {len(elements)}")
                        
                        # Try clicking by text
                        try:
                            # Find element containing "销售统计"
                            sales_elem = await pg.get_by_text("销售统计", exact=False)
                            if sales_elem:
                                await sales_elem.click()
                                print("Clicked 销售统计")
                                await pg.wait_for_timeout(2000)
                        except Exception as e:
                            print(f"Error finding 销售统计: {e}")
                        
                        await pg.screenshot(path="cc_after_sales.png")
                        print("After clicking 销售统计")
                    except Exception as e:
                        print(f"Error: {e}")
                    
                    return

asyncio.run(main())
