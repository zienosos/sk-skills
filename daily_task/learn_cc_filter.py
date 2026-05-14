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

    # Take screenshot
    resp = send_ws(ws, {"id": 1, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_ecc_cc_filter.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot saved")

    # Find and describe the cascader/dropdown structure for CC groups
    print("\nAnalyzing 归属CC dropdown structure...")
    
    # Find cascader elements
    resp = send_ws(ws, {"id": 2, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var cascaders = document.querySelectorAll('.el-cascader'); for(var c of cascaders) { if(c.offsetParent !== null) { var r = c.getBoundingClientRect(); var input = c.querySelector('input'); result.push({tag: 'el-cascader', x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), placeholder: input ? input.placeholder : ''}); } } return JSON.stringify(result); })();"}})
    print(f"Cascaders: {resp.get('result', {}).get('value', '')}")
    
    # Find checkbox items in the cascader panel
    resp = send_ws(ws, {"id": 3, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var items = document.querySelectorAll('.el-cascader-panel .el-checkbox'); for(var i of items) { var r = i.getBoundingClientRect(); if(r.width > 0) { var label = i.querySelector('span'); result.push({text: label ? label.innerText : '', x: Math.round(r.x), y: Math.round(r.y), checked: i.querySelector('input').checked}); } } return JSON.stringify(result); })();"}})
    print(f"Checkboxes: {resp.get('result', {}).get('value', '')}")

    ws.close()
    print("\nDone!")
except Exception as e:
    print(f"Error: {e}")
