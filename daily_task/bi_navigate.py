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

print("=== Navigate to BI报表 ===")
ws.send(json.dumps({"id": 1, "method": "Page.navigate", "params": {"url": "https://bi.61info.cn/smartbi/vision/index.jsp"}}))
time.sleep(5)

ws.send(json.dumps({"id": 2, "method": "Page.captureScreenshot", "params": {"format": "png"}}))
response = ws.recv()
result = json.loads(response)
with open(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\screenshot.png", "wb") as f:
    f.write(base64.b64decode(result['result']['data']))
print("Screenshot saved")
ws.close()
