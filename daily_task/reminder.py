import urllib.request
import json

# 钉钉机器人webhook
WEBHOOK = "https://oapi.dingtalk.com/robot/send?access_token=592d6fb54a8d0f9499694e5e2c1d5403b22266a3df4e97d11e604b15114e3eb2"

# 发送提醒
data = {
    "msgtype": "text",
    "text": {"content": "王曾曾，今天的港澳CC配额报表已准备好，需要的时候跟我说一声，马上发给你！"}
}

req = urllib.request.Request(
    WEBHOOK,
    data=json.dumps(data).encode('utf-8'),
    headers={'Content-Type': 'application/json'}
)

with urllib.request.urlopen(req, timeout=10) as resp:
    result = json.loads(resp.read().decode('utf-8'))
    print(f"提醒发送结果: {result}")
