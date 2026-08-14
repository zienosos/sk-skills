# Quick Commands

## 查看技能列表

```bash
find /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills -maxdepth 2 -name SKILL.md -print
```

## 搜索某个触发词

```bash
rg -n "家长说太贵|业绩|录音分析|通时通次|深服注册" /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills
```

## 检查敏感 token

```bash
rg -n "access_token=|Bearer |app_secret|tenant_access_token|cookie|session|password\\s*=|WEBHOOK_URL\\s*=\\s*\"https://" /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills
```

## 查看音频样例

```bash
find /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills/TOP_cases -type f \( -iname "*.mp3" -o -iname "*.wav" -o -iname "*.m4a" \) -print
```

## 目录大小

```bash
du -sh /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills
find /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills -type f | wc -l
```

## 卫生检查

```bash
/Users/zienosos/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node /Users/zienosos/Documents/Codex/workbenches/local-hygiene-check.mjs /Users/zienosos/Documents/Codex/2026-05-24/hello/sk-skills
```

注意：卫生检查会提示音频文件。这里的音频属于受控案例素材，不是脏文件，但要防止继续无边界扩张。
