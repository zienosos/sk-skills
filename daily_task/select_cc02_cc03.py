import json
import websocket
import urllib.request
import base64
import time

def send_ws(ws, msg, timeout=30):
    ws.send(json.dumps(msg))
    start = time.time()
    while time.time() - start < timeout:
        try:
            resp = ws.recv()
            return json.loads(resp)
        except websocket._exceptions.WebSocketTimeoutException:
            time.sleep(1)
    raise TimeoutError("WebSocket timeout")

try:
    req = urllib.request.Request("http://127.0.0.1:18999/json")
    with urllib.request.urlopen(req, timeout=5) as resp:
        pages = json.loads(resp.read().decode('utf-8'))

    page_id = '1544B1328032D80D0547BE3F1F2BC33B'
    ws_url = f"ws://127.0.0.1:18999/devtools/page/{page_id}"
    ws = websocket.create_connection(ws_url, timeout=60)
    print(f"Connected")

    # Take initial screenshot
    resp = send_ws(ws, {"id": 1, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_select1.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot 1 saved")

    # Find all checkboxes with text containing CC02 or CC03
    print("\nLooking for 港澳CC02组 and 港澳CC03组...")
    
    # Find the cascader dropdown panel
    resp = send_ws(ws, {"id": 2, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var panels = document.querySelectorAll('.el-cascader-panel'); for(var p of panels) { if(p.offsetParent !== null) { var items = p.querySelectorAll('.el-checkbox'); for(var i of items) { var r = i.getBoundingClientRect(); if(r.width > 0) { var label = i.querySelector('span:not(.el-checkbox__inner)'); var text = label ? label.innerText : ''; var input = i.querySelector('input'); result.push({text: text, checked: input.checked, x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } } } return JSON.stringify(result); })();"}})
    print(f"Checkboxes in cascader: {resp.get('result', {}).get('value', '')}")

    # Click on 港澳CC02组
    print("\nClicking 港澳CC02组...")
    resp = send_ws(ws, {"id": 3, "method": "Runtime.evaluate", "params": {"expression": "(function() { var items = document.querySelectorAll('.el-cascader-panel .el-checkbox'); for(var i of items) { var label = i.querySelector('span:not(.el-checkbox__inner)'); if(label && label.innerText.indexOf('港澳CC02组') >= 0) { var r = i.getBoundingClientRect(); return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: label.innerText}); } } return ''; })();"}})
    val = resp.get('result', {}).get('value', '')
    if val:
        coords = json.loads(val)
        print(f"Found 港澳CC02组 at ({coords['x']}, {coords['y']})")
        send_ws(ws, {"id": 4, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        send_ws(ws, {"id": 5, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        time.sleep(1)
        print("Clicked 港澳CC02组")
    
    # Take screenshot after CC02 click
    resp = send_ws(ws, {"id": 6, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_select2.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot 2 saved")

    # Click on 港澳CC03组
    print("\nClicking 港澳CC03组...")
    resp = send_ws(ws, {"id": 7, "method": "Runtime.evaluate", "params": {"expression": "(function() { var items = document.querySelectorAll('.el-cascader-panel .el-checkbox'); for(var i of items) { var label = i.querySelector('span:not(.el-checkbox__inner)'); if(label && label.innerText.indexOf('港澳CC03组') >= 0) { var r = i.getBoundingClientRect(); return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: label.innerText}); } } return ''; })();"}})
    val = resp.get('result', {}).get('value', '')
    if val:
        coords = json.loads(val)
        print(f"Found 港澳CC03组 at ({coords['x']}, {coords['y']})")
        send_ws(ws, {"id": 8, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        send_ws(ws, {"id": 9, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        time.sleep(1)
        print("Clicked 港澳CC03组")
    
    # Take screenshot after CC03 click
    resp = send_ws(ws, {"id": 10, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_select3.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot 3 saved")

    # Check current checkbox states
    resp = send_ws(ws, {"id": 11, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var items = document.querySelectorAll('.el-cascader-panel .el-checkbox'); for(var i of items) { var label = i.querySelector('span:not(.el-checkbox__inner)'); if(label && (label.innerText.indexOf('CC') >= 0)) { var input = i.querySelector('input'); result.push({text: label.innerText, checked: input.checked}); } } return JSON.stringify(result); })();"}})
    print(f"Current CC checkboxes: {resp.get('result', {}).get('value', '')}")

    ws.close()
    print("\nDone!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
