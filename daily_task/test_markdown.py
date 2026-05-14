import json
import urllib.request
import base64
import hashlib
import os

DINGTALK_WEBHOOK = "https://oapi.dingtalk.com/robot/send?access_token=592d6fb54a8d0f9499694e5e2c1d5403b22266a3df4e97d11e604b15114e3eb2"

# 读取图片并转为base64
img1 = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output\overseas_final.jpg"
img2 = r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output\kol_final.jpg"

with open(img1, 'rb') as f:
    img1_data = base64.b64encode(f.read()).decode('utf-8')

with open(img2, 'rb') as f:
    img2_data = base64.b64encode(f.read()).decode('utf-8')

# 发送文字
text_data = {
    "msgtype": "text",
    "text": {"content": "两位主管大人，这是今天的例子等级表。"}
}
req = urllib.request.Request(DINGTALK_WEBHOOK, data=json.dumps(text_data).encode('utf-8'),
                           headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req, timeout=10) as resp:
    print(f"文字: {json.loads(resp.read().decode('utf-8'))}")

# 尝试发送link格式的图片
# DingTalk link消息可以带图片
for name, img_data in [("海外投放", img1_data), ("KOL", img2_data)]:
    link_data = {
        "msgtype": "link",
        "link": {
            "text": f"{name}例子等级表",
            "title": f"{name} - 港澳CC配额报表",
            "picUrl": f"data:image/jpeg;base64,{img_data}",
            "messageUrl": "https://cc.vipthink.cn"
        }
    }
    req = urllib.request.Request(DINGTALK_WEBHOOK, data=json.dumps(link_data).encode('utf-8'),
                               headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read().decode('utf-8'))
            print(f"{name} link: {result}")
    except Exception as e:
        print(f"{name} link error: {e}")
