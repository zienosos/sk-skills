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
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_debug_dropdown.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot saved")

    # Analyze all visible elements with CC02 or CC03 text
    print("\nSearching for CC02/CC03 text...")
    resp = send_ws(ws, {"id": 2, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var items = document.querySelectorAll('*'); for(var i=0; i<items.length; i++) { try { var text = items[i].innerText || ''; if((text.indexOf('CC02') >= 0 || text.indexOf('CC03') >= 0) && text.length < 20) { var r = items[i].getBoundingClientRect(); if(r.width > 0 && r.height > 0 && r.height < 100) { result.push({tag: items[i].tagName, text: text.trim(), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } } catch(e) {} } return JSON.stringify(result.slice(0, 20)); })();"}})
    print(f"Elements with CC02/CC03: {resp.get('result', {}).get('value', '')}")

    # Find all clickable elements in the cascader panel
    print("\nSearching for cascader panel...")
    resp = send_ws(ws, {"id": 3, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var items = document.querySelectorAll('[class*=\"cascader\"]'); for(var i=0; i<items.length; i++) { var r = items[i].getBoundingClientRect(); if(r.width > 0 && r.height > 0) { result.push({tag: items[i].tagName, class: items[i].className.substring(0, 50), text: items[i].innerText.substring(0, 50), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}); } } return JSON.stringify(result); })();"}})
    print(f"Cascader elements: {resp.get('result', {}).get('value', '')}")

    # Try to find any dropdown/popup content
    print("\nSearching for popups...")
    resp = send_ws(ws, {"id": 4, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var items = document.querySelectorAll('[class*=\"popup\"], [class*=\"dropdown\"], [class*=\"panel\"]'); for(var i=0; i<items.length; i++) { var r = items[i].getBoundingClientRect(); if(r.width > 100 && r.height > 100) { result.push({class: items[i].className.substring(0, 50), x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), text: items[i].innerText.substring(0, 100)}); } } return JSON.stringify(result); })();"}})
    print(f"Popups/panels: {resp.get('result', {}).get('value', '')}")

    ws.close()
    print("\nDone!")
except Exception as e:
    print(f"Error: {e}")
