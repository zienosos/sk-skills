import requests
import json

# 钉钉机器人webhook
webhook_url = "https://oapi.dingtalk.com/robot/send?access_token=592d6fb54a8d0f9499694e5e2c1d5403b22266a3df4e97d11e604b15114e3eb2"

# 消息内容
message = {
    "msgtype": "markdown",
    "markdown": {
        "title": "VIPTHINK产品知识同步",
        "text": """### 📚 VIPTHINK产品知识同步

#### 今日学习内容
✅ VIPTHINK品牌背景与定位  
✅ 9阶成长课程体系  
✅ 5个课包详细信息  

#### 4388课包关键信息
- **有效期**：10个月
- **价格**：4388元
- **总课时**：45课时（35普通+5赠送+5打卡）
- **试学期**：4个月
- **请假/补课**：7次

#### 全部课包有效期一览
| 课包 | 有效期 | 总课时 | 单价 |
|------|--------|--------|------|
| 3688 | 9个月 | 36课时 | 102.44元 |
| 4388 | **10个月** ⭐ | 45课时 | 97.51元 |
| 5888 | 12个月 | 60课时 | 98.13元 |
| 8688 | 16个月 | 99课时 | 87.76元 |
| 13888 | 25个月 | 178课时 | 78.02元 |

**同步时间**：2026-04-17 17:36  
**状态**：已保存到本地记忆"""
    }
}

# 发送请求
headers = {"Content-Type": "application/json"}
response = requests.post(webhook_url, headers=headers, data=json.dumps(message))

# 输出结果
print(f"状态码: {response.status_code}")
print(f"响应内容: {response.text}")

if response.status_code == 200:
    result = response.json()
    if result.get("errcode") == 0:
        print("\n✅ 钉钉消息发送成功！")
    else:
        print(f"\n❌ 发送失败: {result.get('errmsg')}")
else:
    print(f"\n❌ 请求失败: HTTP {response.status_code}")
