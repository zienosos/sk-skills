---
name: cc-register
description: CC深服注冊自動化技能。根據用戶提供的A（號碼）和B（区號+號碼），完成CC深服注冊全流程：查詢平台用戶ID→寫入飛書表格→打開注冊頁面→填表提交→驗證成功。觸發詞：「注册CC深服」「深服注冊」「CC深服注冊」「深服注冊流程」。
---

# CC深服注册自动化技能

## 功能說明

根據用戶提供的A（號碼）和B（区號+號碼），完成CC深服注冊的全流程操作。

---

## 觸發方式

用戶發「注册CC深服」並附格式：
```
A：號碼
B：區號 號碼
```
示例：
```
A：52931866
B：852 94198222
```

---

## 快速入口

| 步驟 | 內容 |
|------|------|
| 1 | 查詢平台用戶ID（CRM頁面） |
| 2 | 寫入飛書表格（平台用戶ID） |
| 3 | 打開注冊頁面（URL帶invite_userID） |
| 4 | 點擊「0元領取」紅色按鈕 |
| 5 | 選區號 + 填電話 + 提交 |
| 6 | 驗證「成功」「已領」「恭喜」 |

---

## 完整流程

### 第一步：查詢平台用戶ID

1. 連接Edge調試端口：`http://localhost:9222`
2. 導航到：`https://bizcenter-h5-cms.61info.cn/#/userManagement/userQuery`
3. 等待頁面加載12秒
4. 點擊左側菜單「用戶管理」（用CDP原生點擊，坐標約101,108）
5. 點擊「用戶查詢」（用CDP原生點擊）
6. 在表單裡：
   - 手機號下拉（已默認選中「手機號」）
   - Focus input[2]（y=101的輸入框）
   - 輸入A的號碼
7. 點擊「查詢」按鈕（用CDP原生點擊）
8. 從頁面文本匹配 `平台用戶id[：:\s]*(\d{10,})` 獲取10位數字

### 第二步：在飛書表格填入用戶ID

1. Wiki token: `AFIfwiufJiKqijk40SsciVVhnEb`
2. obj_token: `BCgDsFcoRh4G76tvx7zcFg4kn7W`（這是電子表格）
3. 用 `feishu_sheet` API寫入A列下一個空行
4. B列自動生成注冊連結，格式如 `xxx.html?invite_userID=XXXXXXXX`
5. **⚠️ B列連結=號後面的號碼是「平台大用戶ID」**

### 第三步：完成注冊

1. 打開B列生成的連結（URL帶invite_userID參數）
2. 點擊「0元領取思維美術大禮包」紅色按鈕（用CDP原生點擊）
3. 表單彈出後：
   - **判斷區號**：根據B帳號格式
     - `+852` 或 `852` 開頭 → 選 **852**
     - `+853` 或 `853` 開頭 → 選 **853**
     - `+86` 或 `86` 開頭 → 選 **86**
   - 點擊區號下拉框 → 選對應區號（用CDP原生點擊）
   - 在電話輸入框輸入B的號碼（唔係區號嗰個框！）
4. 點擊「0元立即免費領」提交（用CDP原生點擊）
5. 驗證：頁面必須出現「成功」「已領」「恭喜」等字樣才算成功

---

## CDP原生鼠標事件（必須使用！）

```python
cdp = await page.context.new_cdp_session(page)
await cdp.send("Input.dispatchMouseEvent", {
    "type": "mouseMoved",
    "x": x,
    "y": y,
    "button": "none"
})
await cdp.send("Input.dispatchMouseEvent", {
    "type": "mousePressed",
    "x": x,
    "y": y,
    "button": "left",
    "clickCount": 1
})
await cdp.send("Input.dispatchMouseEvent", {
    "type": "mouseReleased",
    "x": x,
    "y": y,
    "button": "left",
    "clickCount": 1
})
```
其中x,y通過 `element.getBoundingClientRect()` 獲取。

**⚠️ 重要：這個Vue SPA不能用JS `.click()`！必須用CDP原生鼠標事件！**

---

## 所需工具

- Edge瀏覽器路徑：`C:\Program Files (x86)\Microsoft\EdgeCore\136.0.3240.92\msedge.exe`
- Playwright Python庫（已安裝）
- 調試端口：9222

---

## Edge調試端口啟動命令

```
"C:\Program Files (x86)\Microsoft\EdgeCore\136.0.3240.92\msedge.exe" --remote-debugging-port=9222
```

---

## 常見問題

| 場景 | 處理方式 |
|------|---------|
| 系統提示「您已購買同類商品」 | 說明該手機號之前已注冊過，告知用戶無需重複注冊 |
| 頁面無反應 | 檢查是否已展開表單或頁面是否正確導航 |
| 頁面打唔開 | 檢查Edge是否已開啟調試端口（9222）；檢查URL是否正確 |
| 找不到平台用戶ID | 檢查頁面是否正確加載；嘗試等待更長時間（15秒） |
| 區號下拉選項不匹配 | 嚴格按B帳號格式判斷：+852→852，+853→853，+86→86 |
| 提交後頁面無「成功」字樣 | 等待3秒後再驗證；如仍無，嘗試重新填寫提交 |
| 每次操作前 | 確認Edge已開啟調試端口 |

---

## 用戶確認檢查點

**每個步驟完成後應告知用戶進度：**
> 「第一步完成：查到平台用戶ID係XXXXXXXX」
> 「第二步完成：已寫入飛書表格」
> 「第三步完成：注冊頁面已打開，正在填寫...」
> 「✅ 注冊成功！」

如有異常，立即暫停並告知用戶。

---

## 飛書表格信息

| 字段 | 內容 |
|------|------|
| Wiki token | `AFIfwiufJiKqijk40SsciVVhnEb` |
| obj_token | `BCgDsFcoRh4G76tvx7zcFg4kn7W`（電子表格） |
| A列 | 平台用戶ID（10位數字） |
| B列 | 自動生成的注冊連結（帶invite_userID） |

---

## 邊界條件（Fallback）

| 場景 | 處理方式 |
|------|---------|
| CRM頁面找不到用戶 | 告知用戶「搵唔到該號碼，請確認係咪已係平台用戶」 |
| 飛書表格寫入失敗 | 嘗試重新寫入；檢查token是否有效 |
| 注冊連結打唔開 | 檢查URL是否完整；更換瀏覽器重試 |
| 頁面找不到「0元領取」按鈕 | 等待頁面完全加載後重試；檢查是否已彈出表單 |
| 電話輸入框位置偏差 | 通過 `getBoundingClientRect()` 重新獲取坐標 |
| 連續操作失敗超過2次 | 告知用戶「操作遇到問題，請稍後重試或手動處理」 |
