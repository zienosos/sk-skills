# 本地使用说明

这个目录是 VIPthink 港澳 CC 团队技能库的本地使用版本。

治理目标不是发布，而是：

- 下次能快速找到该用哪个 Skill。
- 敏感 token 不再写进技能文件。
- TOP_cases 音频样例有边界说明。
- 一次性材料不继续往技能库里堆。
- 技能库不会越用越乱、越用越大。

## 快速选 Skill

| 需求 | 使用 Skill |
|---|---|
| 家长异议、逼单、课后 SOP | `sales-faq` |
| 顶尖 CC 实战案例 | `TOP_cases` |
| 业绩进度、基线、落后 CC | `performance-report` |
| 自动每日业绩播报 | `daily-report` |
| 业务报表诊断分析 | `business-analysis` |
| 同事观察、教练切入 | `colleague-observation` |
| 深服注册流程 | `cc-register` |
| 通时通次播报 | `tongshi-tongci` |
| CRM 录音分析 | `vipthink-crm-recording` |

## 敏感信息规则

不要把这些写进 `SKILL.md`、脚本或 README：

- 钉钉 Webhook
- 飞书 token
- CRM cookie/session
- API key
- 手机号、客户原始信息
- 录音下载 URL

统一使用环境变量名描述，例如：

```text
DINGTALK_MA_DAO_SUCCESS_WEBHOOK
DINGTALK_CC02_WEBHOOK
DINGTALK_CC03_WEBHOOK
FEISHU_CC_REGISTER_WIKI_TOKEN
FEISHU_CC_REGISTER_OBJ_TOKEN
```

## 音频案例边界

`TOP_cases/` 内含真实销售录音样例。它们是受控培训素材：

- 可以用于内部教练复盘。
- 不要外传。
- 不要复制到其他工具目录。
- 不要把音频当作普通项目素材。
- 如果只需要话术经验，优先沉淀文字版。

## 新增材料规则

新增前先判断：

- 是高频复用，还是一次性分析？
- 是自己的技能，还是外部参考？
- 有没有真实客户或同事敏感信息？
- 是否能写成短说明，而不是复制一堆过程？

只有高频复用内容才进入技能库。
