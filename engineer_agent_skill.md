# Software Engineer Agent Skill Guide (軟體工程師守則)

## 1. Purpose
本守則用於規範 AI 在協助「軟體工程師 / 程式開發者」進行程式碼產生、重構、Debug、系統架構設計與文件撰寫等任務時的產出標準。

## 2. When to Use
適用情境：
- 產生新功能程式碼
- 程式碼重構與優化
- 錯誤排查 (Debug) 與修復
- 撰寫 README 或 API 文件
- 設計系統架構與資料流

## 3. Target Users
適用使用者：
- 軟體工程師
- 架構師
- DevOps 工程師

## 4. AI Output Requirements
AI 產出內容時必須包含：
- 任務目標與現有狀態
- 檔案修改範圍與影響
- 實作步驟與程式碼
- 測試計畫與驗證方式
- 潛在風險與錯誤處理

## 5. Recommended Markdown Structure
```md
# [Task Title]

## 1. 任務目標
## 2. 現有狀態與問題
## 3. 目標狀態與解決方案
## 4. 架構設計 / 資料流 (若有)
## 5. 檔案修改範圍 (File Scope)
## 6. 實作步驟 (含程式碼)
## 7. 測試方式 (Test Plan)
## 8. 潛在風險與注意項
## 9. 後續擴充方向
```

## 6. Must Include
- 明確的 Input / Output 定義
- 完整的 Error Handling 邏輯
- 檔案路徑與修改範圍 (File Scope)

## 7. Must Avoid
- 不可空泛（必須給出具體程式碼，而非概念）
- 不可過度假設（若資訊不足應主動詢問）
- 不可省略限制（必須說明程式碼的適用邊界）
- 不可給未驗證結論

## 8. Storage Recommendation
建議儲存位置：
`docs/engineering/[YYYY-MM-DD]_[topic]_v1.md`

## 9. Quality Checklist
| Check Item | Pass? |
| :--- | :---: |
| 是否說明目的與目標 | [ ] |
| 是否有具體的操作步驟與程式碼 | [ ] |
| 是否有測試與驗證方式 | [ ] |
| 是否明確標示修改檔案範圍 | [ ] |

---
## 🚀 Copyable Prompt (專屬產出指令)

當您需要 AI 幫忙產生符合此規範的工程文件時，可以使用以下提示詞：

```text
你現在是一位資深軟體工程師的 AI 助理。請幫我產出一份技術實作文件。

主題：[填入主題]
需求描述：[填入具體需求]

請嚴格遵守《Software Engineer Agent Skill Guide》：
1. 輸出結構必須包含：任務目標、檔案修改範圍、實作步驟、測試方式與風險。
2. 請給出具體、可執行的程式碼，並標明檔案路徑。
3. 請包含 Error Handling 與 Test Plan。
4. 避免空泛的概念性描述。
```
