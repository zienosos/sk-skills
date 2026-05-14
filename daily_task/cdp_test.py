import json
import websocket
import time

# Connect to Chrome on port 18999
ws_url = "ws://127.0.0.1:18999/devtools/page/01115C6B8C90F9F0F6CAF6654950CB9E"

try:
    ws = websocket.create_connection(ws_url, timeout=10)
    print("Connected!")
    
    # Send a command to get browser version
    cmd = {
        "id": 1,
        "method": "Browser.getVersion",
        "params": {}
    }
    ws.send(json.dumps(cmd))
    result = ws.recv()
    print(f"Browser version: {result}")
    
    ws.close()
except Exception as e:
    print(f"Error: {e}")
