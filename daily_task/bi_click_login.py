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

def get_coords(selector):
    ws.send(json.dumps({"id": 1, "method": "Runtime.evaluate", "params": {"expression": selector}}))
    response = ws.recv()
    outer = json.loads(response)
    return outer.get('result', {}).get('result', {}).get('value', '{}')

def screenshot():
    ws.send(json.dumps({"id": 900, "method": "Page.captureScreenshot", "params": {"format": "png"}}))
    response = ws.recv()
    result = json.loads(response)
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot.png", "wb") as f:
        f.write(base64.b64decode(result['result']['data']))

print("=== Click login ===")

# Find and click login button - try different selectors
result = get_coords("(function() { var items = document.querySelectorAll('button, [class*=\"btn\"], [class*=\"login\"]'); for(var i of items) { if(i.offsetParent !== null) { var r = i.getBoundingClientRect(); if(r.width > 0) { return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: i.innerText.substring(0,50)}); } } } return JSON.stringify([]); })();")

print(f"All buttons: {result}")

# Try clicking at common login button position
# Based on screenshot, login might be around center of page
native_click(960, 560, 2)

time.sleep(3)
screenshot()
print("Done")
ws.close()
