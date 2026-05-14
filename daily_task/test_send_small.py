import json
import urllib.request
import base64
import hashlib
import os

DINGTALK_WEBHOOK = "https://oapi.dingtalk.com/robot/send?access_token=592d6fb54a8d0f9499694e5e2c1d5403b22266a3df4e97d11e604b15114e3eb2"

def send_text(text):
    data = {"msgtype": "text", "text": {"content": text}}
    req = urllib.request.Request(DINGTALK_WEBHOOK, data=json.dumps(data).encode('utf-8'),
                               headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode('utf-8'))

def send_image(img_path):
    with open(img_path, 'rb') as f:
        img_data = f.read()
    md5 = hashlib.md5(img_data).hexdigest()
    base64_data = base64.b64encode(img_data).decode('utf-8')
    
    data = {"msgtype": "image", "image": {"media_id": base64_data, "md5": md5}}
    req = urllib.request.Request(DINGTALK_WEBHOOK, data=json.dumps(data).encode('utf-8'),
                               headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode('utf-8'))

# 发送文字
result = send_text("两位主管大人，这是今天的例子等级表。")
print(f"文字: {result}")

# 发送图片
img1 = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output_tiny\海外投放_tiny.jpg"
img2 = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output_tiny\KOL_tiny.jpg"

for img in [img1, img2]:
    if os.path.exists(img):
        result = send_image(img)
        print(f"{os.path.basename(img)}: {result}")
