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
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot_ecc_loggedin.png", "wb") as f:
        f.write(base64.b64decode(resp['result']['data']))
    print("Screenshot saved")

    # Get page URL and title
    resp = send_ws(ws, {"id": 2, "method": "Runtime.evaluate", "params": {"expression": "window.location.href"}})
    print(f"URL: {resp.get('result', {}).get('value', '')}")
    
    resp = send_ws(ws, {"id": 3, "method": "Runtime.evaluate", "params": {"expression": "document.title"}})
    print(f"Title: {resp.get('result', {}).get('value', '')}")

    ws.close()
except Exception as e:
    print(f"Error: {e}")
