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

    # Step 1: Click on 归属CC dropdown to open it
    print("\nStep 1: Opening 归属CC dropdown...")
    
    # Find and click the cascader input
    resp = send_ws(ws, {"id": 1, "method": "Runtime.evaluate", "params": {"expression": "(function() { var inputs = document.querySelectorAll('.el-cascader__input'); for(var i of inputs) { if(i.offsetParent !== null) { var r = i.getBoundingClientRect(); if(r.width > 0) return JSON.stringify({x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return ''; })();"}})
    val = resp.get('result', {}).get('value', '')
    print(f"Cascader input: {val}")
    
    if val:
        coords = json.loads(val)
        print(f"Clicking at ({coords['x']}, {coords['y']})")
        send_ws(ws, {"id": 2, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        send_ws(ws, {"id": 3, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        time.sleep(2)
    else:
        # Try alternative: click on the label "归属CC"
        print("Trying alternative - clicking on 归属CC label...")
        resp = send_ws(ws, {"id": 4, "method": "Runtime.evaluate", "params": {"expression": "(function() { var labels = document.querySelectorAll('label, .el-form-item__label'); for(var l of labels) { if(l.innerText && l.innerText.indexOf('归属CC') >= 0) { var r = l.getBoundingClientRect(); if(r.width > 0) return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}); } } return ''; })();"}})
        val = resp.get('result', {}).get('value', '')
        if val:
            coords = json.loads(val)
            send_ws(ws, {"id": 5, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
            send_ws(ws, {"id": 6, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
            time.sleep(2)
    
    # Take screenshot to see dropdown
    resp = send_ws(ws, {"id": 7, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_step1.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot 1 saved")

    # Step 2: Find and click 港澳CC02组
    print("\nStep 2: Finding 港澳CC02组...")
    
    # Try to find text containing CC02
    resp = send_ws(ws, {"id": 8, "method": "Runtime.evaluate", "params": {"expression": "(function() { var allElements = document.querySelectorAll('*'); var result = []; for(var i=0; i<allElements.length; i++) { try { var text = allElements[i].innerText || ''; if(text.indexOf('CC02') >= 0 || text.indexOf('CC03') >= 0) { var r = allElements[i].getBoundingClientRect(); if(r.width > 0 && r.height > 0 && r.height < 50) { result.push({tag: allElements[i].tagName, text: text.substring(0, 50), x: Math.round(r.x), y: Math.round(r.y), cx: Math.round(r.x + r.width/2), cy: Math.round(r.y + r.height/2)}); } } } catch(e) {} } return JSON.stringify(result); })();"}})
    print(f"Found: {resp.get('result', {}).get('value', '')}")
    
    # Try clicking on CC02 text
    resp = send_ws(ws, {"id": 9, "method": "Runtime.evaluate", "params": {"expression": "(function() { var allElements = document.querySelectorAll('*'); for(var i=0; i<allElements.length; i++) { try { var text = allElements[i].innerText || ''; if(text.indexOf('港澳CC02组') >= 0) { var r = allElements[i].getBoundingClientRect(); if(r.width > 0) return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: text}); } } catch(e) {} } return ''; })();"}})
    val = resp.get('result', {}).get('value', '')
    if val:
        coords = json.loads(val)
        print(f"Clicking 港澳CC02组 at ({coords['x']}, {coords['y']})")
        send_ws(ws, {"id": 10, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        send_ws(ws, {"id": 11, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        time.sleep(1)
        print("Clicked CC02")
    
    # Take screenshot
    resp = send_ws(ws, {"id": 12, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_step2.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot 2 saved")

    # Step 3: Find and click 港澳CC03组
    print("\nStep 3: Finding 港澳CC03组...")
    resp = send_ws(ws, {"id": 13, "method": "Runtime.evaluate", "params": {"expression": "(function() { var allElements = document.querySelectorAll('*'); for(var i=0; i<allElements.length; i++) { try { var text = allElements[i].innerText || ''; if(text.indexOf('港澳CC03组') >= 0) { var r = allElements[i].getBoundingClientRect(); if(r.width > 0) return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: text}); } } catch(e) {} } return ''; })();"}})
    val = resp.get('result', {}).get('value', '')
    if val:
        coords = json.loads(val)
        print(f"Clicking 港澳CC03组 at ({coords['x']}, {coords['y']})")
        send_ws(ws, {"id": 14, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        send_ws(ws, {"id": 15, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        time.sleep(1)
        print("Clicked CC03")
    
    # Take screenshot
    resp = send_ws(ws, {"id": 16, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_step3.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot 3 saved")

    ws.close()
    print("\nDone!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
