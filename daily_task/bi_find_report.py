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

def get_coords(text):
    ws.send(json.dumps({"id": 1, "method": "Runtime.evaluate", "params": {"expression": "(function() { var items = document.querySelectorAll('*'); for(var i of items) { if(i.innerText && i.innerText.includes('" + text + "') && i.offsetParent !== null) { var r = i.getBoundingClientRect(); if(r.width > 0 && r.height > 0) { return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: i.innerText.substring(0,50)}); } } } return ''; })();"}}))
    response = ws.recv()
    outer = json.loads(response)
    return outer.get('result', {}).get('result', {}).get('value', '{}')

def screenshot():
    ws.send(json.dumps({"id": 900, "method": "Page.captureScreenshot", "params": {"format": "png"}}))
    response = ws.recv()
    result = json.loads(response)
    with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot.png", "wb") as f:
        f.write(base64.b64decode(result['result']['data']))

print("=== Find 益智海外销售个人业绩达成 ===")
result = get_coords("益智海外销售个人业绩达成")
print(f"Found: {result}")

if result:
    coords = json.loads(result)
    native_click(coords['x'], coords['y'], 2)
    print(f"Clicked at ({coords['x']}, {coords['y']})")
else:
    # Try partial match
    result = get_coords("个人业绩达成")
    print(f"Partial match: {result}")
    if result:
        coords = json.loads(result)
        native_click(coords['x'], coords['y'], 2)
        print(f"Clicked at ({coords['x']}, {coords['y']})")

time.sleep(3)
screenshot()
print("Done")
ws.close()
