import json
import websocket

# Get the page ID
import urllib.request
import json as json_module

req = urllib.request.Request("http://127.0.0.1:18999/json")
with urllib.request.urlopen(req, timeout=5) as resp:
    pages = json_module.loads(resp.read().decode('utf-8'))

page_id = pages[0]['id']
ws_url = f"ws://127.0.0.1:18999/devtools/page/{page_id}"

print(f"Connecting to {ws_url}")

ws = websocket.create_connection(ws_url, timeout=10)
print("Connected!")

# Take a screenshot
cmd = {
    "id": 1,
    "method": "Page.captureScreenshot",
    "params": {"format": "png"}
}
ws.send(json.dumps(cmd))
result = ws.recv()
print(f"Screenshot result: {result[:500]}")

ws.close()
