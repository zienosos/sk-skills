# -*- coding: utf-8 -*-
"""
钉钉消息卡片测试脚本
"""
import requests
import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 私发Webhook（测试用，实际发群里要换群机器人）
# 这里用用户私聊的 webhook 方式发
WEBHOOK_URL = "https://oapi.dingtalk.com/robot/send?access_token=93b759980ae566ac2131777f6de2b50441a9ab122dfcbe3801588ab0538b8c4c"

# 钉钉 Markdown 格式消息（支持部分Markdown语法）
def send_markdown():
    """发Markdown格式（支持emoji和加粗）"""
    headers = {"Content-Type": "application/json"}
    payload = {
        "msgtype": "markdown",
        "markdown": {
            "title": "港澳CC每日业绩汇报",
            "text": """## 📊 港澳CC每日业绩汇报
> 2026年05月10日 10:30

---

### 🎯 今日基线
**26%**

### 💰 整体今日需完成
**38,409**

### 📈 港澳进度
单量 **23.8%** | GMV **23.8%**

---

### 【02组】主管：@陈嘉辉
> 当前进度：**22.31%** | 今日需完成：**37,830**
> ⚠️ 落后CC：赵广柱 / 敏玲 / 子龙 / 金定 / 罗特 / 礼萍 / 金雅

### 【03组】主管：@周春华
> 当前进度：**25.92%** | 今日需完成：**579**
> ⚠️ 落后CC：吉柚 / 陈迪鑫 / 家欣 / 振成 / 景驰

---

💪 **一起冲单！加油！**
"""
        },
        "at": {"atMobiles": [], "isAtAll": False}
    }
    resp = requests.post(WEBHOOK_URL, headers=headers, data=json.dumps(payload), timeout=10)
    return resp.json()

def send_action_card():
    """发独立跳转卡片（更华丽）"""
    headers = {"Content-Type": "application/json"}
    payload = {
        "msgtype": "action_card",
        "action_card": {
            "title": "📊 港澳CC每日业绩汇报",
            "btn_orientation": "1",
            "btns": [
                {
                    "title": "📈 查看完整数据",
                    "action_url": "https://oapi.dingtalk.com/robot/send?access_token=93b759980ae566ac2131777f6de2b50441a9ab122dfcbe3801588ab0538b8c4c"
                }
            ],
            "markdown": """## 港澳CC每日业绩汇报
> 2026年05月10日 10:30

---

🎯 **今日基线**：26%
💰 **整体今日需完成**：38,409
📈 **港澳进度**：单量 23.8% | GMV 23.8%

**【02组】主管：@陈嘉辉**
进度：22.31% | 今日需完成：37,830
落后CC：赵广柱/敏玲/子龙/金定/罗特/礼萍/金雅

**【03组】主管：@周春华**
进度：25.92% | 今日需完成：579
落后CC：吉柚/陈迪鑫/家欣/振成/景驰

---
💪 一起冲单！加油！
"""
        }
    }
    resp = requests.post(WEBHOOK_URL, headers=headers, data=json.dumps(payload), timeout=10)
    return resp.json()

if __name__ == "__main__":
    print("=== Markdown 格式 ===")
    r1 = send_markdown()
    print(r1)
