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

def native_double_click(x, y, delay=0.3):
    # First click
    ws.send(json.dumps({"id": 999, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 1}}))
    ws.recv()
    ws.send(json.dumps({"id": 998, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 1}}))
    ws.recv()
    time.sleep(0.1)
    # Second click
    ws.send(json.dumps({"id": 997, "method": "Input.dispatchMouseEvent", "params": {"type": "mousePressed", "x": x, "y": y, "button": "left", "clickCount": 2}}))
    ws.recv()
    ws.send(json.dumps({"id": 996, "method": "Input.dispatchMouseEvent", "params": {"type": "mouseReleased", "x": x, "y": y, "button": "left", "clickCount": 2}}))
    ws.recv()
    time.sleep(delay)

def screenshot():
    ws.send(json.dumps({"id": 900, "method": "Page.captureScreenshot", "params": {"format": "png"}}))
    response = ws.recv()
    result = json.loads(response)
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot.png", "wb") as f:
        f.write(base64.b64decode(result['result']['data']))

print("=== Double-click 益智海外销售个人业绩达成 ===")
native_double_click(405, 575, 3)
print("Double-clicked at (405, 575)")

time.sleep(3)
screenshot()
print("Done")
ws.close()
