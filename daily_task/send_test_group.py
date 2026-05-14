import urllib.request
import json
import base64
import os

WEBHOOK = "https://oapi.dingtalk.com/robot/send?access_token=f95fbcbf3bb4877c52b34af74fa789e42a0993f50a16ab720eebe873a00ee84a"

# Send text
text_data = {
    "msgtype": "text",
    "text": {"content": "两位主管大人，这是今天的例子等级表。"}
}
req = urllib.request.Request(WEBHOOK, data=json.dumps(text_data).encode('utf-8'),
                          headers={'Content-Type': 'application/json'})
with urllib.request.urlopen(req, timeout=10) as resp:
    print(f"Text: {json.loads(resp.read().decode('utf-8'))}")

# Send images
for name, filename in [("海外投放", 'overseas_final.jpg'), ("KOL", 'kol_final.jpg')]:
    img_path = os.path.join(r"C:\Users\wangzengzeng\.openclaw\workspace-vipthink\daily_task\output", filename)
    if os.path.exists(img_path):
        with open(img_path, 'rb') as f:
            img_base64 = base64.b64encode(f.read()).decode('utf-8')
        
        link_data = {
            "msgtype": "link",
            "link": {
                "text": f"{name}例子等级表",
                "title": f"{name} - 港澳CC配额报表",
                "picUrl": f"data:image/jpeg;base64,{img_base64}",
                "messageUrl": "https://cc.vipthink.cn"
            }
        }
        req = urllib.request.Request(WEBHOOK, data=json.dumps(link_data).encode('utf-8'),
                                   headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode('utf-8'))
            print(f"{name}: {result}")
