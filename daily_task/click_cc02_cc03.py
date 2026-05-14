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
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_init.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot saved")

    # Find all elements that contain CC02 or CC03 text and are visible
    print("\nSearching for CC02/CC03 elements...")
    resp = send_ws(ws, {"id": 2, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; function walk(node, depth) { if(depth > 10) return; var children = node.childNodes; for(var i=0; i<children.length; i++) { var child = children[i]; if(child.nodeType === 3) { // text node var text = child.textContent || ''; if(text.indexOf('CC02') >= 0 || text.indexOf('CC03') >= 0) { var parent = child.parentElement; if(parent) { var r = parent.getBoundingClientRect(); if(r.width > 0 && r.height > 0) { result.push({text: text.trim(), tag: parent.tagName, x: Math.round(r.x), y: Math.round(r.y), cx: Math.round(r.x + r.width/2), cy: Math.round(r.y + r.height/2), parentText: parent.innerText.substring(0, 30)}); } } } } else if(child.nodeType === 1) { walk(child, depth + 1); } } } walk(document.body, 0); return JSON.stringify(result.slice(0, 20)); })();"}})
    print(f"Found elements: {resp.get('result', {}).get('value', '')}")

    # Try clicking on elements containing CC02 text
    print("\nTrying to click CC02...")
    resp = send_ws(ws, {"id": 3, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; function walk(node, depth) { if(depth > 10) return; var children = node.childNodes; for(var i=0; i<children.length; i++) { var child = children[i]; if(child.nodeType === 3) { var text = child.textContent || ''; if(text.indexOf('CC02') >= 0) { var parent = child.parentElement; if(parent) { var r = parent.getBoundingClientRect(); if(r.width > 0 && r.height > 0) { parent.click(); result.push('clicked: ' + text.trim() + ' at (' + Math.round(r.x + r.width/2) + ',' + Math.round(r.y + r.height/2) + ')'); return; } } } } else if(child.nodeType === 1) { walk(child, depth + 1); } } } walk(document.body, 0); return JSON.stringify(result); })();"}})
    print(f"Click result: {resp.get('result', {}).get('value', '')}")
    time.sleep(1)

    # Take screenshot after CC02 click
    resp = send_ws(ws, {"id": 4, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_cc02.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot after CC02 click saved")

    # Try clicking on elements containing CC03 text
    print("\nTrying to click CC03...")
    resp = send_ws(ws, {"id": 5, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; function walk(node, depth) { if(depth > 10) return; var children = node.childNodes; for(var i=0; i<children.length; i++) { var child = children[i]; if(child.nodeType === 3) { var text = child.textContent || ''; if(text.indexOf('CC03') >= 0) { var parent = child.parentElement; if(parent) { var r = parent.getBoundingClientRect(); if(r.width > 0 && r.height > 0) { parent.click(); result.push('clicked: ' + text.trim() + ' at (' + Math.round(r.x + r.width/2) + ',' + Math.round(r.y + r.height/2) + ')'); return; } } } } else if(child.nodeType === 1) { walk(child, depth + 1); } } } walk(document.body, 0); return JSON.stringify(result); })();"}})
    print(f"Click result: {resp.get('result', {}).get('value', '')}")
    time.sleep(1)

    # Take final screenshot
    resp = send_ws(ws, {"id": 6, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_cc03.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Final screenshot saved")

    ws.close()
    print("\nDone!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
