# sk-skills

VIPthink 港澳 CC 团队本地 AI 教练技能库。

这个目录的用途是本地高频使用，不是 GitHub 发布项目。日常使用先看：

- `LOCAL_USAGE.md`：按业务场景选择 Skill
- `QUICK_COMMANDS.md`：搜索、检查、盘点命令
- `HYGIENE.md`：防止目录变脏、变乱、变大的规则
- `project-meta.yml`：本地治理登记信息

## 包含内容

| 目录 | 用途 |
|---|---|
| `sales-faq` | 港澳销售 FAQ、异议处理、课后 SOP |
| `TOP_cases` | 顶尖 CC 实战案例，含受控音频样例 |
| `performance-report` | 业绩进度、基线、落后 CC 汇报 |
| `daily-report` | 每日自动业绩播报 |
| `business-analysis` | 报表诊断、渠道链路分析 |
| `colleague-observation` | 同事观察、教练切入点记录 |
| `cc-register` | CC 深服注册流程 |
| `tongshi-tongci` | 通时通次播报 |
| `vipthink-crm-recording` | CRM 录音分析流程 |

## 本地使用边界

- 只把高频复用的 Skill 和必要样例放进来。
- 一次性分析、临时报表、原始 Excel/CSV 不放进技能库。
- 新下载录音、CRM cookie/session、客户原始信息不放进技能库。
- 钉钉 Webhook、飞书 token、API key 只写环境变量名，不写真实值。
- `TOP_cases` 音频是受控培训素材，不复制到其他项目，也不外传。

## 常用检查

```bash
find /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills -maxdepth 2 -name SKILL.md -print
du -sh /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills
```

更完整的敏感信息扫描命令见 `QUICK_COMMANDS.md`。

## 维护原则

新增内容前先判断它是不是会反复使用。能沉淀成一句规则、一个触发词或一个短案例，就不要复制整包过程材料。技能库应该越来越好找、越来越轻，而不是越来越像杂物箱。
