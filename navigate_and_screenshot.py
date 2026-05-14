import json
import base64
import websocket
import urllib.request
import time

def get_websocket_url(tab_id, ws_port=18800):
    return f"ws://127.0.0.1:{ws_port}/devtools/page/{tab_id}"

def get_tab_id_by_url_match(url_pattern):
    url = "http://127.0.0.1:18800/json"
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req) as response:
        tabs = json.loads(response.read())
    
    for tab in tabs:
        tab_url = tab.get("url", "")
        if url_pattern in tab_url:
            return tab["id"], tab["webSocketDebuggerUrl"]
    return None, None

# First navigate to CRM if not already there
tab_id, ws_url = get_tab_id_by_url_match("cc.vipthink.cn")
if not tab_id:
    # Find newtab
    url = "http://127.0.0.1:18800/json"
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req) as response:
        tabs = json.loads(response.read())
    
    for tab in tabs:
        if "newtab" in tab.get("url", "").lower():
            tab_id = tab["id"]
            ws_url = tab["webSocketDebuggerUrl"]
            break

if not ws_url:
    print("No tab found!")
    exit(1)

print(f"Using tab: {tab_id}")
ws = websocket.create_connection(ws_url, headers={"Origin": "http://127.0.0.1:18800"})

# Enable Page domain
ws.send(json.dumps({"id": 1, "method": "Page.enable"}))
ws.recv()

# Navigate to CRM login page
ws.send(json.dumps({
    "id": 2, 
    "method": "Page.navigate", 
    "params": {"url": "https://cc.vipthink.cn/#/login"}
}))

# Wait and collect responses
time.sleep(5)

# Try to capture screenshot
ws.send(json.dumps({"id": 3, "method": "Page.captureScreenshot"}))
ws.settimeout(10)
try:
    result = ws.recv()
    while result:
        response = json.loads(result)
        if "result" in response and "data" in response["result"]:
            screenshot_data = response["result"]["data"]
            with open("C:/Users/wangzengzeng/.openclaw/workspace-vipthink/crm_login_screenshot.png", "wb") as f:
                f.write(base64.b64decode(screenshot_data))
            print("Screenshot saved!")
            break
        result = ws.recv()
except:
    pass
ws.close()
