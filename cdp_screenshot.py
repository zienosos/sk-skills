import json
import base64
import websocket

# Get the tab ID for the CRM page
import urllib.request
import urllib.parse

# Get the WebSocket URL for the CRM page
url = "http://127.0.0.1:18800/json"
req = urllib.request.Request(url)
with urllib.request.urlopen(req) as response:
    tabs = json.loads(response.read())

# Find the CRM tab
crm_tab = None
for tab in tabs:
    if "cc.vipthink.cn" in tab.get("url", ""):
        crm_tab = tab
        break

if not crm_tab:
    print("CRM tab not found!")
    print("Available tabs:")
    for tab in tabs:
        print(f"  - {tab.get('title', 'No title')}: {tab.get('url', '')}")
else:
    print(f"Found CRM tab: {crm_tab['title']}")
    ws_url = crm_tab["webSocketDebuggerUrl"]
    print(f"WebSocket URL: {ws_url}")
    
    # Connect to the tab via WebSocket
    ws = websocket.create_connection(ws_url)
    
    # Send Page.enable command
    ws.send(json.dumps({"id": 1, "method": "Page.enable"}))
    
    # Send Page.captureScreenshot command
    ws.send(json.dumps({"id": 2, "method": "Page.captureScreenshot"}))
    
    # Receive response
    result = ws.recv()
    ws.close()
    
    response = json.loads(result)
    if "result" in response and "data" in response["result"]:
        screenshot_data = response["result"]["data"]
        # Decode base64 and save
        with open("C:/Users/wangzengzeng/.openclaw/workspace-vipthink/crm_page_screenshot.png", "wb") as f:
            f.write(base64.b64decode(screenshot_data))
        print("Screenshot saved!")
    else:
        print(f"Unexpected response: {response}")
