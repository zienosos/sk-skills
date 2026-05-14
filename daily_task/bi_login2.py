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

print("=== Click remember password and login ===")

# Click remember password checkbox
result = get_coords("(function() { var items = document.querySelectorAll('[type=\"checkbox\"], [class*=\"remember\"], [class*=\"checkbox\"]'); for(var i of items) { if(i.offsetParent !== null) { var r = i.getBoundingClientRect(); if(r.width > 0) { return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), className: i.className}); } } } return ''; })();")
print(f"Remember checkbox: {result}")

if result:
    coords = json.loads(result)
    native_click(coords['x'], coords['y'], 0.3)
    print("Clicked remember password")

time.sleep(0.5)

# Find and click login button
result = get_coords("(function() { var items = document.querySelectorAll('button, [class*=\"btn\"], [class*=\"login\"]'); for(var i of items) { if(i.offsetParent !== null && (i.innerText.includes('登录') || i.innerText.includes('登录'))) { var r = i.getBoundingClientRect(); return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: i.innerText}); } } return ''; })();")
print(f"Login button: {result}")

if result:
    coords = json.loads(result)
    native_click(coords['x'], coords['y'], 2)
    print("Clicked login")
else:
    # Try pressing Enter
    ws.send(json.dumps({"id": 200, "method": "Input.dispatchKeyEvent", "params": {"type": "keyPressed", "key": "Enter"}}))
    ws.recv()
    print("Pressed Enter")

time.sleep(3)
screenshot()
print("Done")
ws.close()
