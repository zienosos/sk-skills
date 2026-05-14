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

print("=== Click 海外直播业务线-益智海外销售个人业绩达成 ===")

# Click at the reported position
native_click(227, 589, 2)
print("Clicked at (227, 589)")

time.sleep(3)
screenshot()
print("Done")
ws.close()
