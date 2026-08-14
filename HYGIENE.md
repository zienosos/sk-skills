# Hygiene Rules

目标：防止 sk-skills 越用越乱、越用越脏、越用越大。

## 可以长期保留

- 每个 Skill 的 `SKILL.md`
- 少量必要脚本
- 测试 prompts
- TOP_cases 的文字案例
- 受控音频样例
- 本地使用说明

## 不要长期保留

- 明文 Webhook/token/API key
- CRM cookie/session
- 新下载的原始录音
- 未脱敏客户信息
- 一次性分析中间文件
- 大体量 Excel/CSV
- 外部参考项目完整拷贝

## 音频规则

当前音频样例属于 TOP_cases 的培训素材，按受控材料处理。

新增音频前必须确认：

- 是否真的比文字案例更有价值？
- 是否已经确认内部使用边界？
- 是否有对应文字摘要？
- 是否会让目录持续变大？

默认优先沉淀文字，不继续堆音频。

## Token 规则

所有 Webhook/token 都只写环境变量名，不写真实值。

推荐变量：

```text
DINGTALK_MA_DAO_SUCCESS_WEBHOOK
DINGTALK_CC02_WEBHOOK
DINGTALK_CC03_WEBHOOK
FEISHU_CC_REGISTER_WIKI_TOKEN
FEISHU_CC_REGISTER_OBJ_TOKEN
```

## 运行状态文件规则

技能库里不要长期堆运行状态。

- `last_mtime.txt` 这类状态文件只服务本地自动任务。
- 新增状态文件优先放到 `runtime/`、缓存目录或对应脚本自己的临时区。
- 不把 Excel、CSV、录音、转写结果当作 Skill 内容保存。

## 每月检查

```bash
du -sh .
find . -type f \( -iname "*.xlsx" -o -iname "*.xls" -o -iname "*.csv" -o -iname ".env" -o -iname "*cookie*" -o -iname "*session*" \) -print
rg -n "access_token=|Bearer |app_secret|tenant_access_token|cookie|session|WEBHOOK_URL\\s*=\\s*\"https://" .
/Users/zienosos/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node /Users/zienosos/Documents/Codex/workbenches/local-hygiene-check.mjs .
```

发现明文 token，立即替换成环境变量名。
