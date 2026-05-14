import json
import websocket
import urllib.request
import base64
import time

# Get the page ID
req = urllib.request.Request("http://127.0.0.1:18999/json")
with urllib.request.urlopen(req, timeout=5) as resp:
    pages = json.loads(resp.read().decode('utf-8'))

page_id = pages[0]['id']
ws_url = f"ws://127.0.0.1:18999/devtools/page/{page_id}"

print(f"Page title: {pages[0]['title']}")
print(f"Page URL: {pages[0]['url']}")

ws = websocket.create_connection(ws_url, timeout=10)

# Take a screenshot
cmd = {
    "id": 1,
    "method": "Page.captureScreenshot",
    "params": {"format": "png"}
}
ws.send(json.dumps(cmd))
result = json.loads(ws.recv())

# Save screenshot
screenshot_data = result['result']['data']
with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot.png", "wb") as f:
    f.write(base64.b64decode(screenshot_data))

print("Screenshot saved!")
ws.close()
