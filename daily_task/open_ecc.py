import json
import websocket
import urllib.request
import base64
import time

def send_ws(ws, msg, timeout=15):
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
    for p in pages:
        print(f"  - {p['id']}: {p.get('title', 'No title')} - {p.get('url', 'No URL')[:60]}")
    
    # Find or create ECC page
    ecc_page = None
    for p in pages:
        url = p.get('url', '')
        if 'ecc.vipthink' in url:
            ecc_page = p
            print(f"\nFound ECC page: {p['id']}")
            break
    
    page_id = ecc_page['id']
    ws_url = f"ws://127.0.0.1:18999/devtools/page/{page_id}"
    ws = websocket.create_connection(ws_url, timeout=30)
    print(f"Connected to page {page_id}")

    # Take screenshot
    resp = send_ws(ws, {"id": 1, "method": "Page.captureScreenshot", "params": {"format": "png"}})
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_login.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot saved")

    # Find scan button (扫码登录)
    print("\nLooking for 扫码登录 button...")
    resp = send_ws(ws, {"id": 2, "method": "Runtime.evaluate", "params": {"expression": "(function() { var result = []; var items = document.querySelectorAll('*'); for(var i=0; i<items.length; i++) { try { if(items[i].innerText && (items[i].innerText.indexOf('扫码') >= 0 || items[i].innerText.indexOf('登录') >= 0)) { var r = items[i].getBoundingClientRect(); if(r.width > 30 && r.height > 20 && r.width < 300) { result.push({tag: items[i].tagName, text: items[i].innerText, x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), w: Math.round(r.width), h: Math.round(r.height)}); } } } catch(e) {} } return JSON.stringify(result); })();"}})
    print(f"Found buttons: {resp.get('result', {}).get('value', '')}")

    # Try to find and click the login button
    resp = send_ws(ws, {"id": 3, "method": "Runtime.evaluate", "params": {"expression": "(function() { var btns = document.querySelectorAll('button, a, div[role]'); for(var b of btns) { if(b.innerText && b.innerText.indexOf('扫码') >= 0 && b.innerText.length < 10) { var r = b.getBoundingClientRect(); return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: b.innerText}); } } return ''; })();"}})
    val = resp.get('result', {}).get('value', '')
    print(f"Scan button: {val}")
    
    if val:
        coords = json.loads(val)
        print(f"Clicking at ({coords['x']}, {coords['y']})")
        send_ws(ws, {"id": 4, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        send_ws(ws, {"id": 5, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": coords['x'], "y": coords['y'], "button": "left", "clickCount": 1}})
        time.sleep(3)
        
        resp = send_ws(ws, {"id": 6, "method": "Page.captureScreenshot", "params": {"format": "png"}})
        with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_after_login.png", "wb") as f:
            f.write(base64.b64decode(resp['result']['data']))
        print("Screenshot after clicking saved")

    ws.close()
    print("\nDone! Check the screenshots.")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
