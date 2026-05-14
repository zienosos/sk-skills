import json
import websocket
import urllib.request
import base64
import time

def send_ws(ws, msg, timeout=20):
    ws.send(json.dumps(msg))
    start = time.time()
    while time.time() - start < timeout:
        try:
            resp = ws.recv()
            return json.loads(resp)
        except websocket._exceptions.WebSocketTimeoutException:
            time.sleep(0.5)
    raise TimeoutError("WebSocket timeout")

try:
    req = urllib.request.Request("http://127.0.0.1:18999/json")
    with urllib.request.urlopen(req, timeout=5) as resp:
        pages = json.loads(resp.read().decode('utf-8'))

    print(f"Found {len(pages)} pages")
    
    # Use the CC page (1544B132...) which is likely already logged in
    page_id = '1544B1328032D80D0547BE3F1F2BC33B'
    ws_url = f"ws://127.0.0.1:18999/devtools/page/{page_id}"
    ws = websocket.create_connection(ws_url, timeout=30)
    print(f"Connected to page {page_id}")

    # Navigate to ECC
    print("\nNavigating to ecc.vipthink.cn...")
    resp = send_ws(ws, {"id": 1, "method": "Page.navigate", "params": {"url": "https://ecc.vipthink.cn"}})
    print(f"Navigation response: {resp}")
    time.sleep(5)
    
    # Take screenshot
    resp = send_ws(ws, {"id": 2, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_ecc_nav.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot saved")

    # Get page URL
    resp = send_ws(ws, {"id": 3, "method": "Runtime.evaluate", "params": {"expression": "window.location.href"}})
    print(f"Page URL: {resp.get('result', {}).get('value', '')}")
    
    # Get page title
    resp = send_ws(ws, {"id": 4, "method": "Runtime.evaluate", "params": {"expression": "document.title"}})
    print(f"Page title: {resp.get('result', {}).get('value', '')}")

    # Find 扫码登录 button
    print("\nLooking for 扫码登录 button...")
    resp = send_ws(ws, {"id": 5, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var items = document.querySelectorAll('*'); for(var i=0; i<items.length; i++) { try { if(items[i].innerText && items[i].innerText.indexOf('扫码') >= 0) { var r = items[i].getBoundingClientRect(); if(r.width > 20 && r.height > 10) { result.push({tag: items[i].tagName, text: items[i].innerText, x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}); } } } catch(e) {} } return JSON.stringify(result); })();"}})
    print(f"Found: {resp.get('result', {}).get('value', '')}")

    ws.close()
    print("\nDone!")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
