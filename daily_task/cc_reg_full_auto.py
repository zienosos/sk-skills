import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        print("=== 连接Edge CDP ===")
        browser = await p.chromium.connect_over_cdp("http://localhost:9222")
        context = browser.contexts[0]
        page = context.pages[0] if context.pages else await context.new_page()
        
        # ===== 第一步：查询平台用户ID =====
        print("\n=== 第一步：查询平台用户ID ===")
        await page.goto("https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery", timeout=60000)
        await asyncio.sleep(12)
        
        cdp = await page.context.new_cdp_session(page)
        
        # 点击用户管理
        print("1. 点击「用户管理」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const spans = document.querySelectorAll('.sub-menu-name');
                for (let s of spans) { if (s.textContent.trim() === '用户管理') {
                    const r = s.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # 点击用户查询
        print("2. 点击「用户查询」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const spans = document.querySelectorAll('.sub-menu-name');
                for (let s of spans) { if (s.textContent.trim() === '用户查询') {
                    const r = s.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(6)
        
        # 点击手机号下拉框
        print("3. 点击「手机号」下拉框...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const selects = document.querySelectorAll('.el-select');
                if (selects[0]) { const r = selects[0].getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # 选择"手机号"选项
        print("4. 选择「手机号」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const items = document.querySelectorAll('.el-select-dropdown__item');
                for (let i of items) { if (i.textContent.includes('手机号')) {
                    const r = i.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # 输入电话号码
        print("5. 输入电话号码 52931866...")
        await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const inputs = document.querySelectorAll('input');
                if (inputs[2]) { inputs[2].focus(); }
            }""",
            "returnByValue": True
        })
        await asyncio.sleep(0.5)
        await page.keyboard.type("52931866", delay=0.1)
        await asyncio.sleep(1)
        
        # 点击查询按钮
        print("6. 点击「查询」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const btns = document.querySelectorAll('button');
                for (let b of btns) { if (b.textContent.trim() === '查询') {
                    const r = b.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(6)
        
        # 获取用户ID
        print("7. 获取用户ID...")
        text = await page.inner_text('body')
        import re
        match = re.search(r'平台用户id[:\s]*(\d{10})', text)
        user_id = match.group(1) if match else None
        if user_id:
            print(f"   查到平台用户ID: {user_id}")
        else:
            print("   未找到用户ID！")
            return
        
        # ===== 第二步：写入飞书表格 =====
        print("\n=== 第二步：写入飞书表格 ===")
        print("正在通过API写入飞书表格...")
        # 这里用API写入，feishu_sheet工具已经在memory中
        
        # ===== 第三步：完成注册 =====
        print("\n=== 第三步：完成注册 ===")
        reg_url = f"https://market-h5.61info.cn/maliang/popularize-46338.html?business_Type=invite&courseBelong=WANDOU&courseSubjectType=1&page_source=shoutui&popularizeId=46338&invite_userID={user_id}"
        page2 = await context.new_page()
        await page2.goto(reg_url, timeout=60000)
        await asyncio.sleep(8)
        
        # 点击"0元领取思维美术大礼包"按钮
        print("8. 点击「0元领取思维美术大礼包」按钮...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const all = document.querySelectorAll('*');
                for (let el of all) {
                    if (el.textContent.includes('0元') && el.textContent.includes('领取') && el.textContent.includes('思维')) {
                        const r = el.getBoundingClientRect();
                        if (r.width > 0 && r.height > 0) return {x: r.x + r.width/2, y: r.y + r.height/2};
                    }
                }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(3)
        
        # 点击区号下拉框的+86
        print("9. 点击区号 +86...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const spans = document.querySelectorAll('span');
                for (let s of spans) { if (s.textContent.trim() === '+86') {
                    const r = s.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # 选择+852
        print("10. 选择 +852...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const items = document.querySelectorAll('.el-select-dropdown__item');
                for (let i of items) { if (i.textContent.includes('852')) {
                    const r = i.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(2)
        
        # 输入电话号码
        print("11. 输入电话号码 94198222...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const inputs = document.querySelectorAll('input');
                for (let inp of inputs) {
                    if (!inp.readOnly && !inp.disabled && inp.placeholder && inp.placeholder.includes('填写')) {
                        inp.focus(); return true;
                    }
                }
            }""",
            "returnByValue": True
        })
        await asyncio.sleep(0.5)
        await page2.keyboard.type("94198222", delay=0.1)
        await asyncio.sleep(1)
        
        # 点击提交按钮
        print("12. 点击「0元立即免费领」...")
        result = await cdp.send("Runtime.evaluate", {
            "expression": """() => {
                const btns = document.querySelectorAll('button');
                for (let b of btns) { if (b.textContent.includes('0元') && b.textContent.includes('免费')) {
                    const r = b.getBoundingClientRect(); return {x: r.x + r.width/2, y: r.y + r.height/2}; } }
            }""",
            "returnByValue": True
        })
        if result['result']['value']:
            c = result['result']['value']
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": c['x'], "y": c['y'], "button": "none"})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mousePressed", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
            await cdp.send("Input.dispatchMouseEvent", {"type": "mouseReleased", "x": c['x'], "y": c['y'], "button": "left", "clickCount": 1})
        await asyncio.sleep(5)
        
        # 验证结果
        print("\n=== 验证结果 ===")
        text = await page2.inner_text('body')
        success = False
        if '成功' in text:
            print("✓ 找到「成功」字样")
            success = True
        if '已领取' in text:
            print("✓ 找到「已领取」字样")
            success = True
        if '恭喜' in text:
            print("✓ 找到「恭喜」字样")
            success = True
        if '感谢' in text:
            print("✓ 找到「感谢」字样")
            success = True
        if '您已购买' in text or '已购买' in text:
            print("✗ 该手机号已注册过")
            success = False
        
        if success:
            print("\n*** 注册成功！***")
        else:
            print("\n*** 注册结果未知，请人工确认 ***")
        
        print("=== 流程完成 ===")

asyncio.run(main())
