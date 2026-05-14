import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("=== 连接Edge CDP ===")
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0] if context.pages else await context.new_page()
        
        print("\n=== 第一步：查询平台用户ID ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(15)  # 增加等待时间
        
        cdp = await page.context.new_cdp_session(page)
        
        # 检查页面内容
        print("检查页面...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const menu = document.querySelector('.sub-menu-name');
                return menu ? 'menu found' : 'menu not found';
            }""",
            "returnByValue": True
        })
        print(f"菜单状态: {result}")
        
        # 点击用户管理
        print("1. 点击「用户管理」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const spans = document.querySelectorAll('.sub-menu-name');
                for (let s of spans) { if (s.textContent.trim() === '用户管理') {
                    const r = s.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2, text: s.textContent}; } }
                return null;
            }""",
            "returnByValue": True
        })
        print(f"用户管理: {result}")
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # 检查用户查询是否出现
        print("2. 检查「用户查询」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const spans = document.querySelectorAll('.sub-menu-name');
                for (let s of spans) { if (s.textContent.trim() === '用户查询') {
                    const r = s.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
                return null;
            }""",
            "returnByValue": True
        })
        print(f"用户查询: {result}")
        
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(6)
        
        # 检查表单
        print("3. 检查表单元素...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                return {
                    selects: document.querySelectorAll('.el-select').length,
                    inputs: document.querySelectorAll('input').length,
                    buttons: document.querySelectorAll('button').length
                };
            }""",
            "returnByValue": True
        })
        print(f"表单元素: {result}")
        
        # 点击手机号下拉框
        print("4. 点击「手机号」下拉框...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const selects = document.querySelectorAll('.el-select');
                if (selects[0]) { const r = selects[0].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; }
                return null;
            }""",
            "returnByValue": True
        })
        print(f"下拉框: {result}")
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # 选择"手机号"
        print("5. 选择「手机号」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const items = document.querySelectorAll('.el-select-dropdown__item');
                for (let i of items) { if (i.textContent.includes('手机号')) {
                    const r = i.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
                return null;
            }""",
            "returnByValue": True
        })
        print(f"手机号选项: {result}")
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # 输入电话
        print("6. 输入电话 52931866...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const inputs = document.querySelectorAll('input');
                for (let i = 0; i < inputs.length; i++) {
                    if (!inputs[i].readOnly && !inputs[i].disabled) {
                        inputs[i].focus();
                        return i;
                    }
                }
                return -1;
            }""",
            "returnByValue": True
        })
        print(f"可输入的input index: {result}")
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(1)
        
        # 点击查询
        print("7. 点击「查询」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const btns = document.querySelectorAll('button');
                for (let b of btns) { if (b.textContent.trim() === '查询') {
                    const r = b.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
                return null;
            }""",
            "returnByValue": True
        })
        print(f"查询按钮: {result}")
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(6)
        
        # 获取用户ID
        print("8. 获取用户ID...")
        text = await page.inner_text('body')
        import re
        match = re.search(r'平台用户id[:\s]*(\d{10})', text)
        user_id = match.group(1) if match else None
        if user_id:
            print(f"*** 查到平台用户ID: {user_id} ***")
        else:
            print("未找到用户ID，检查页面内容...")
            # 打印页面文本前500字
            print(f"页面文本: {text[:500]}")
        
        print("\n=== 流程完成 ===")
        print(f"用户ID: {user_id}")

asyncio.run(main())
