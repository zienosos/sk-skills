---
name: vipthink-performance-report
description: 港澳CC每日业绩汇报技能。当用户提到"业绩"、"汇报"、"基线"、"进度"、"落后CC"时自动触发。读取桌面益智业绩表.xlsx，生成钉钉消息并发送至港澳5月马到成功群。触发词：「最新业绩」「最新进度」「今日基线」「发一下业绩汇报」「业绩汇报」。
---

# 港澳CC业绩汇报 Skill

## 核心功能
1. 读取桌面 `益智业绩表.xlsx` 的2026年5月sheet
2. 根据今日日期自动计算基线百分比
3. 提取整体/02组/03组的GMV进度和今日需完成
4. 找出达成率低于基线的落后CC
5. 生成并发送钉钉格式化消息

## 数据源
- 文件：`C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx`
- Sheet：`2026年5月`

## 执行步骤

### 步骤1：读取Excel数据
使用 `openpyxl` 读取文件：
```python
import openpyxl
from datetime import datetime

today = datetime.now()
day = today.day

wb = openpyxl.load_workbook(r'C:\Users\wangzengzeng\Desktop\益智业绩表.xlsx', data_only=True)
ws = wb['2026年5月']
```

### 步骤2：计算今日基线
```python
baseline_map = {
    1:0, 2:1, 3:2, 4:4, 5:6, 6:9, 7:12, 8:16, 9:21, 10:26,
    11:29, 12:30, 13:32, 14:34, 15:38, 16:43, 17:48, 18:51,
    19:52, 20:54, 21:57, 22:61, 23:66, 24:71, 25:74, 26:76,
    27:79, 28:82, 29:86, 30:92, 31:100
}
baseline = baseline_map.get(day, 0)
```

### 步骤3：读取汇总数据
| 行 | 内容 |
|----|------|
| 2 | 03组汇总数据 |
| 3 | 02组汇总数据 |
| 4 | 整体汇总数据 |
| 14-31 | 各CC明细 |

每行通常包含：组名、GMV、达成率等列（具体列位以实际Excel为准）

### 步骤4：识别落后CC
达成率 < 今日基线 的CC即为落后

### 步骤5：生成消息格式
```
📊 港澳CC每日业绩汇报
YYYY年MM月DD日 HH:MM

🎯 今日基线：XX%
💰 整体今日需完成：XXX,XXX
📈 港澳进度：单量XX.X% | GMVXX.X%

【02组】主管：@陈嘉辉
当前进度：XX.XX% | 今日需完成：XXX,XXX
⚠️ 落后CC：落后CC名单（用 / 分隔）

【03组】主管：@周春华
当前进度：XX.XX% | 今日需完成：XXX,XXX
⚠️ 落后CC：落后CC名单（用 / 分隔）

💪 一起冲单！加油！
```

### 步骤6：发送钉钉
```python
import requests

webhook = "https://oapi.dingtalk.com/robot/send?access_token=93b759980ae566ac2131777f6de2b50441a9ab122dfcbe3801588ab0538b8c4c"
requests.post(webhook, json={"msgtype": "text", "text": {"content": message}})
```

---

## 触发方式
- **手动触发**：用户说"最新业绩"、"最新进度"、"今日基线"、"发一下业绩汇报"
- **自动触发**：每天10:30通过Windows计划任务 `ClawX_DailyReport`
- **不主动发送**：避免骚扰同事，除非用户明确要求

---

## 用户确认检查点

**发送前必须确认：**
> 「我幫你睇下今日業績數據，confirm我就發去馬到成功群？」

收到确认后才发送。避免发错群或数据有误。

---

## 边界条件（Fallback）

| 場景 | 處理方式 |
|------|---------|
| Excel文件找不到 | 提示「益智业绩表.xlsx未喺桌面搵到，請確認文件位置」 |
| Sheet名稱不對 | 嘗試常見名稱：`2026年5月`、`5月`、`May` |
| 數據行位置有變 | 根據關鍵詞搜索行（如「03组汇总」），唔 hardcode行號 |
| 落後CC名單為空 | 顯示「⚠️ 落后CC：無」，唔顯示空白 |
| 釘釘發送失敗 | 顯示錯誤信息，提示用戶手動複製消息內容 |
| 數值為None或空 | 顯示「--」，唔顯示「None」 |

---

## 脚本
- `daily_task/read_report.py` - 主脚本，讀取Excel並發送釘釘消息
- 參數：`--silent`（不發送，僅打印消息內容，用於調試）
- 參數：`--date YYYY-MM-DD`（指定日期，預設今日）

---

## Webhook
- 港澳5月馬到成功群：
  `https://oapi.dingtalk.com/robot/send?access_token=93b759980ae566ac2131777f6de2b50441a9ab122dfcbe3801588ab0538b8c4c`
