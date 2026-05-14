import json
import websocket
import urllib.request
import base64
import time

req = urllib.request.Request("http://127.0.0.1:18999/json")
with urllib.request.urlopen(req, timeout=5) as resp:
    pages = json.loads(resp.read().decode('utf-8'))

page_id = pages[0]['id']
ws_url = f"ws://127.0.0.1:18999/devtools/page/{page_id}"

ws = websocket.create_connection(ws_url, timeout=15)

def native_click(x, y, delay=0.3):
    ws.send(json.dumps({"id": 999, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1}}))
    ws.recv()
    ws.send(json.dumps({"id": 998, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1}}))
    ws.recv()
    time.sleep(delay)

def screenshot():
    ws.send(json.dumps({"id": 900, "method": "Page.captureScreenshot", "params": {"format": "png"}}))
    response = ws.recv()
    result = json.loads(response)
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot.png", "wb") as f:
        f.write(base64.b64decode(result['result']['data']))

print("=== Filter and Refresh ===")

# Step 1: Click 分发类型 dropdown
print("Step 1: Click 分发类型 dropdown...")
native_click(448, 242, 0.5)
time.sleep(1)

# Take screenshot to see options
screenshot()
print("分发类型 dropdown opened")

ws.close()
