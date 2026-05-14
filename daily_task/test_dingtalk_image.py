import json
import urllib.request
import base64
import os

DINGTALK_WEBHOOK = "https://oapi.dingtalk.com/robot/send?access_token=592d6fb54a8d0f9499694e5e2c1d5403b22266a3df4e97d11e604b15114e3eb2"

img_path = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output\海外投放_final.png"

with open(img_path, 'rb') as f:
    img_data = f.read()
    base64_data = base64.b64encode(img_data).decode('utf-8')

# Calculate MD5
import hashlib
md5_hash = hashlib.md5(img_data).hexdigest()

print(f"Image size: {len(img_data)} bytes")
print(f"MD5: {md5_hash}")

# Send image
data = {
    "msgtype": "image",
    "image": {
        "media_id": base64_data,  # For robot, we use base64
        "md5": md5_hash
    }
}

req = urllib.request.Request(
    DINGTALK_WEBHOOK,
    data=json.dumps(data).encode('utf-8'),
    headers={'Content-Type': 'application/json'}
)

try:
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode('utf-8'))
        print(f"Result: {result}")
except Exception as e:
    print(f"Error: {e}")
