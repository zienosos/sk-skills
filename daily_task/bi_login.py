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

print("=== BI Login ===")
time.sleep(2)

# Find and click username field
result = get_coords("(function() { var inputs = document.querySelectorAll('input'); for(var i of inputs) { if(i.type !== 'hidden' && i.offsetParent !== null) { var r = i.getBoundingClientRect(); if(r.width > 50 && r.height > 20) { return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), type: i.type, placeholder: i.placeholder}); } } } return ''; })();")
print(f"Input fields: {result}")

if result:
    coords = json.loads(result)
    native_click(coords['x'], coords['y'], 0.3)
    ws.send(json.dumps({"id": 100, "method": "Input.insertText", "params": {"text": "26035"}}))
    ws.recv()
    print("Input username")

time.sleep(0.5)

# Find password field
result = get_coords("(function() { var inputs = document.querySelectorAll('input[type=\"password\"]'); for(var i of inputs) { if(i.offsetParent !== null) { var r = i.getBoundingClientRect(); return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2)}); } } return ''; })();")
print(f"Password field: {result}")

if result:
    coords = json.loads(result)
    native_click(coords['x'], coords['y'], 0.3)
    ws.send(json.dumps({"id": 101, "method": "Input.insertText", "params": {"text": "123456"}}))
    ws.recv()
    print("Input password")

time.sleep(0.5)

# Find login button
result = get_coords("(function() { var btns = document.querySelectorAll('button, input[type=\"submit\"]'); for(var b of btns) { if((b.innerText || b.value) && (b.innerText.includes('登录') || b.innerText.includes('登录') || b.value.includes('登录'))) { var r = b.getBoundingClientRect(); return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), text: b.innerText || b.value}); } } return ''; })();")
print(f"Login button: {result}")

if result:
    coords = json.loads(result)
    native_click(coords['x'], coords['y'], 2)
    print("Clicked login")
else:
    # Try to find any submit button
    result = get_coords("(function() { var forms = document.querySelectorAll('form'); if(forms.length > 0) { var r = forms[0].getBoundingClientRect(); return JSON.stringify({x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height + 50)}); } return ''; })();")
    print(f"Form area: {result}")

time.sleep(3)
screenshot()
print("Done")
ws.close()
