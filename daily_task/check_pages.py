import json
import websocket
import urllib.request
import base64
import time

def send_ws(ws, msg, timeout=15):
    ws.send(json.dumps(msg))
    start = time.time()
    while time.time() - start < timeout:
        try:
            resp = ws.recv()
            return json.loads(resp)
        except websocket._exceptions.WebSocketTimeoutException:
            time.sleep(0.5)
    raise TimeoutError("WebSocket timeout")

try:
    req = urllib.request.Request("http://127.0.0.1:18999/json")
    with urllib.request.urlopen(req, timeout=5) as resp:
        pages = json.loads(resp.read().decode('utf-8'))

    print(f"Found {len(pages)} pages:")
    for p in pages:
        url = p.get('url', '')
        title = p.get('title', 'No title')
        print(f"  - {p['id']}: {title[:40]} | {url[:60]}")
        
        # Check for ECC
        if 'ecc.vipthink' in url:
            print(f"\n*** Found ECC page: {p['id']} ***")

    # Try connecting to the CC page again
    page_id = '1544B1328032D80D0547BE3F1F2BC33B'
    ws_url = f"ws://127.0.0.1:18999/devtools/page/{page_id}"
    ws = websocket.create_connection(ws_url, timeout=30)
    
    # Check current URL
    resp = send_ws(ws, {"id": 1, "method": "Runtime.evaluate", "params": {"expression": "window.location.href"}})
    current_url = resp.get('result', {}).get('value', '')
    print(f"\nCC Page current URL: {current_url}")
    
    # Check title
    resp = send_ws(ws, {"id": 2, "method": "Runtime.evaluate", "params": {"expression": "document.title"}})
    current_title = resp.get('result', {}).get('value', '')
    print(f"CC Page title: {current_title}")
    
    ws.close()

except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
