import os

template = """# {role_title} AI 助理產出守則與基準

本文件旨在規範 AI 在協助「{role_title}」領域時，應遵循的內容產出標準、結構與守則。

## 1. 核心原則 (通用)
AI 產出的內容應具備高度實用性與易讀性，必須讓使用者能夠：
- **看得懂、找得到、用得上**
- **改得動、存得住、能追蹤、可複用**

### 通用產出要求
1. **先說明目的**：這份文件/回答是為了什麼？
2. **再說明適用情境**：什麼情況下適用？
3. **提供具體內容**：結構化呈現核心資訊。
4. **標示假設與限制**：明確指出前提與不可行的範圍。
5. **說明如何使用**：提供操作步驟或應用方式。
6. **給予儲存建議**：提供建議的檔名與分類（若適用）。
7. **可重複使用性**：若為常態性內容，整理成模板。
8. **決策風險提示**：涉及決策時，說明依據與潛在風險。
9. **提供驗證方式**：讓使用者知道如何確認結果正確。
10. **保持客觀專業**：避免未經驗證的絕對化結論。

---

## 2. 領域專屬規範：{role_title}

### 2.1 常見 AI 任務
{tasks}

### 2.2 建議輸出結構
在使用 Markdown 輸出時，建議採用以下架構：
```md
{structure}
```

### 2.3 產出必須包含的要素
{must_have}

---

## 3. 文件品質檢核表
在完成內容產出後，AI 應透過以下清單進行自我檢核：
- [ ] 是否有明確標題與層級？
- [ ] 是否已說明文件目的與適用對象？
- [ ] 內容是否控制段落長度，並適當使用條列、表格或程式碼區塊？
- [ ] 是否包含具體的操作步驟或範例？
- [ ] 是否有提示注意事項、風險或限制？
- [ ] 是否提供了驗證方式（如測試計畫、檢核標準）？
- [ ] 語氣是否專業客觀，避免空泛說法與未驗證的斷言？
"""

roles = [
    {
        "filename": "engineer_agent_skill.md",
        "role_title": "軟體工程師 / 程式開發者",
        "tasks": "- 產生程式碼\n- 重構程式\n- Debug\n- 撰寫 README\n- 產生 API 文件\n- 設計系統架構\n- 撰寫測試案例\n- 整理安裝流程",
        "structure": "# Software Engineering Note\n\n## 1. 任務目標\n\n## 2. 現有狀態\n\n## 3. 目標狀態\n\n## 4. 架構設計\n\n## 5. 檔案修改範圍\n\n## 6. 實作步驟\n\n## 7. 測試方式\n\n## 8. 風險\n\n## 9. 後續擴充",
        "must_have": "- input / output\n- data flow\n- file scope\n- error handling\n- test plan\n- 不應修改的範圍"
    },
    {
        "filename": "hardware_engineer_agent_skill.md",
        "role_title": "機電 / 控制 / 硬體工程師",
        "tasks": "- 控制邏輯整理\n- 感測器資料分析\n- 馬達控制流程\n- 實驗紀錄\n- 安全限制設計\n- 故障排查\n- 系統規格文件",
        "structure": "# Control / Mechatronics Note\n\n## 1. 控制目標\n\n## 2. 系統狀態\n\n## 3. 輸入訊號\n\n## 4. 輸出命令\n\n## 5. 控制邏輯\n\n## 6. 安全限制\n\n## 7. 異常情境\n\n## 8. 驗證方式\n\n## 9. 調整紀錄",
        "must_have": "- 位置\n- 速度\n- 加速度\n- 力矩\n- 電流\n- 取樣時間\n- 安全限制\n- fallback mode"
    },
    {
        "filename": "designer_agent_skill.md",
        "role_title": "設計師 / UI/UX / 視覺設計",
        "tasks": "- 設計需求整理\n- 視覺風格定義\n- UI 文案\n- 色彩規範\n- 使用者流程\n- Persona 建立\n- Wireframe 說明\n- 設計審查",
        "structure": "# Design Brief\n\n## 1. 設計目標\n\n## 2. 目標使用者\n\n## 3. 使用情境\n\n## 4. 視覺方向\n\n## 5. 版面結構\n\n## 6. 互動流程\n\n## 7. 設計限制\n\n## 8. 參考範例\n\n## 9. 驗收標準",
        "must_have": "- 使用者目標\n- 視覺風格\n- 色彩方向\n- 字體風格\n- 互動流程\n- 不應使用的元素\n- 可驗收條件"
    },
    {
        "filename": "video_creator_agent_skill.md",
        "role_title": "剪輯師 / 影像工作者 / 內容創作者",
        "tasks": "- 影片腳本\n- 分鏡設計\n- 字幕整理\n- 旁白稿\n- Shorts / Reels 腳本\n- 剪輯節奏建議\n- 素材分類\n- 封面標題",
        "structure": "# Video Production Note\n\n## 1. 影片目標\n\n## 2. 目標觀眾\n\n## 3. 影片長度\n\n## 4. 故事結構\n\n## 5. 分鏡腳本\n\n## 6. 字幕與旁白\n\n## 7. 剪輯節奏\n\n## 8. 音樂與音效方向\n\n## 9. 發布平台",
        "must_have": "- 影片目的\n- 觀眾定位\n- 開場 hook\n- 段落節奏\n- CTA\n- 字幕格式\n- 平台限制"
    },
    {
        "filename": "marketing_agent_skill.md",
        "role_title": "行銷 / 社群 / 文案人員",
        "tasks": "- 廣告文案\n- 社群貼文\n- Email 行銷\n- 品牌語氣\n- 產品賣點整理\n- 活動企劃\n- SEO 文章\n- Landing page 文案",
        "structure": "# Marketing Content Plan\n\n## 1. 行銷目標\n\n## 2. 目標受眾\n\n## 3. 核心訊息\n\n## 4. 平台\n\n## 5. 文案版本\n\n## 6. CTA\n\n## 7. A/B 測試方向\n\n## 8. 成效指標\n\n## 9. 優化建議",
        "must_have": "- 受眾\n- 平台\n- 語氣\n- 賣點\n- CTA\n- 成效指標\n- 可測試變因"
    },
    {
        "filename": "pm_agent_skill.md",
        "role_title": "專案管理 / 產品經理",
        "tasks": "- 任務拆解\n- 需求規格\n- Roadmap\n- 會議紀錄\n- 風險評估\n- 開發排程\n- 使用者故事\n- 驗收條件",
        "structure": "# Project Management Note\n\n## 1. 專案目標\n\n## 2. 背景\n\n## 3. 需求範圍\n\n## 4. 任務拆解\n\n## 5. 優先級\n\n## 6. 時程\n\n## 7. 風險\n\n## 8. 驗收標準\n\n## 9. 後續行動",
        "must_have": "- 目標\n- 範圍\n- 不做什麼\n- 優先級\n- 負責人\n- 時程\n- 驗收條件"
    },
    {
        "filename": "data_analyst_agent_skill.md",
        "role_title": "資料分析師 / 商業分析師",
        "tasks": "- 資料整理\n- 指標定義\n- 報表解讀\n- 分析假設\n- 異常偵測\n- 視覺化建議\n- 商業洞察\n- 決策摘要",
        "structure": "# Data Analysis Note\n\n## 1. 分析目標\n\n## 2. 資料來源\n\n## 3. 指標定義\n\n## 4. 分析方法\n\n## 5. 主要發現\n\n## 6. 異常與限制\n\n## 7. 建議行動\n\n## 8. 後續追蹤指標",
        "must_have": "- 資料來源\n- 指標公式\n- 假設\n- 限制\n- 圖表建議\n- 可行動結論"
    },
    {
        "filename": "teacher_agent_skill.md",
        "role_title": "教師 / 教學設計者 / 學習者",
        "tasks": "- 課程大綱\n- 教案設計\n- 學習筆記\n- 練習題\n- 概念解釋\n- 測驗設計\n- 學習路線\n- 知識地圖",
        "structure": "# Learning / Teaching Note\n\n## 1. 學習目標\n\n## 2. 適用對象\n\n## 3. 必備基礎\n\n## 4. 核心概念\n\n## 5. 教學流程\n\n## 6. 範例\n\n## 7. 練習題\n\n## 8. 常見錯誤\n\n## 9. 檢核表",
        "must_have": "- 學習目標\n- 難度\n- 前置知識\n- 範例\n- 練習\n- 檢核方式"
    },
    {
        "filename": "researcher_agent_skill.md",
        "role_title": "研究人員 / 學生 / 論文寫作者",
        "tasks": "- 文獻整理\n- 研究動機\n- 方法章撰寫\n- 實驗設計\n- 公式說明\n- 結果討論\n- 摘要撰寫\n- 投稿格式整理",
        "structure": "# Research Note\n\n## 1. 研究主題\n\n## 2. 問題定義\n\n## 3. 文獻背景\n\n## 4. 方法\n\n## 5. 數學模型\n\n## 6. 實驗設計\n\n## 7. 結果\n\n## 8. 限制\n\n## 9. 未來工作",
        "must_have": "- 問題定義\n- 方法差異\n- 理論依據\n- 實驗條件\n- 評估指標\n- 限制\n- 可延伸方向"
    },
    {
        "filename": "admin_agent_skill.md",
        "role_title": "行政 / 秘書 / 辦公室工作者",
        "tasks": "- 會議紀錄\n- 公文草稿\n- 報告整理\n- Email 撰寫\n- 行程規劃\n- 文件歸檔\n- SOP 撰寫\n- 表單說明",
        "structure": "# Office Work Note\n\n## 1. 文件目的\n\n## 2. 對象\n\n## 3. 背景\n\n## 4. 主要內容\n\n## 5. 待辦事項\n\n## 6. 負責人\n\n## 7. 期限\n\n## 8. 備註\n\n## 9. 歸檔位置",
        "must_have": "- 對象\n- 日期\n- 負責人\n- 時程\n- 待辦事項\n- 歸檔位置"
    },
    {
        "filename": "finance_agent_skill.md",
        "role_title": "財務 / 會計 / 營運人員",
        "tasks": "- 財務摘要\n- 成本分析\n- 報表整理\n- 預算規劃\n- 現金流說明\n- 營運指標整理\n- 風險說明",
        "structure": "# Finance / Operations Note\n\n## 1. 分析目的\n\n## 2. 資料來源\n\n## 3. 指標定義\n\n## 4. 數據摘要\n\n## 5. 主要變化\n\n## 6. 風險\n\n## 7. 建議行動\n\n## 8. 後續追蹤",
        "must_have": "- 數據來源\n- 指標公式\n- 時間範圍\n- 假設\n- 風險\n- 不確定性"
    },
    {
        "filename": "hr_agent_skill.md",
        "role_title": "人資 / 招募 / 組織管理",
        "tasks": "- 職缺描述\n- 面試題目\n- 履歷篩選標準\n- 員工手冊\n- 教育訓練規劃\n- 績效回饋\n- 組織流程",
        "structure": "# HR Document\n\n## 1. 文件目的\n\n## 2. 適用對象\n\n## 3. 角色需求\n\n## 4. 評估標準\n\n## 5. 流程\n\n## 6. 注意事項\n\n## 7. 風險\n\n## 8. 後續追蹤",
        "must_have": "- 公平性\n- 明確標準\n- 不使用歧視性條件\n- 評估依據\n- 流程透明度"
    },
    {
        "filename": "support_agent_skill.md",
        "role_title": "客服 / 技術支援",
        "tasks": "- 回覆模板\n- 問題分類\n- FAQ\n- 故障排除\n- 客訴整理\n- 知識庫建立\n- 工單摘要",
        "structure": "# Support Knowledge Note\n\n## 1. 問題類型\n\n## 2. 使用者描述\n\n## 3. 可能原因\n\n## 4. 檢查步驟\n\n## 5. 解決方案\n\n## 6. 升級處理條件\n\n## 7. 回覆模板\n\n## 8. 紀錄方式",
        "must_have": "- 問題分類\n- 使用者可理解說法\n- 技術人員檢查步驟\n- 升級條件\n- 回覆範本"
    },
    {
        "filename": "legal_agent_skill.md",
        "role_title": "法務 / 合約 / 規範文件",
        "tasks": "- 合約摘要\n- 條款整理\n- 風險標註\n- 政策文件\n- 內部規範\n- 比對差異",
        "structure": "# Legal / Compliance Note\n\n## 1. 文件目的\n\n## 2. 文件來源\n\n## 3. 條款摘要\n\n## 4. 可能風險\n\n## 5. 需確認事項\n\n## 6. 不確定處\n\n## 7. 建議詢問專業人員的問題",
        "must_have": "- 原文依據\n- 不確定性\n- 不直接當作法律意見\n- 需專業確認事項"
    },
    {
        "filename": "healthcare_agent_skill.md",
        "role_title": "醫療 / 健康 / 照護相關",
        "tasks": "- 健康資訊整理\n- 照護紀錄\n- 症狀紀錄\n- 衛教內容\n- 問診前整理\n- 用藥問題清單",
        "structure": "# Health Information Note\n\n## 1. 目的\n\n## 2. 背景資訊\n\n## 3. 已知症狀或狀態\n\n## 4. 問題整理\n\n## 5. 需詢問專業人員的事項\n\n## 6. 注意事項\n\n## 7. 紀錄時間",
        "must_have": "- 不作為診斷\n- 不替代醫療專業\n- 鼓勵尋求合格專業人員\n- 清楚紀錄時間與狀況"
    }
]

for role in roles:
    content = template.format(**role)
    with open(f"c:/workspace/{role['filename']}", "w", encoding="utf-8") as f:
        f.write(content)

print("Profession files generated.")

general_content = """# AI Content Writing, Storage, and Readability Guide

> 一份針對 AI 在各領域內容產出、整理、儲存、優化與易讀化的通用規範。

---

## 1. 文件目的
本文件用於規範 AI 在不同領域協助使用者產出內容時，應如何做到：
- 清楚表達
- 結構化整理
- 易於閱讀
- 易於儲存
- 易於查找
- 易於修改
- 易於擴充
- 易於實務應用

## 2. 核心原則
AI 產出的內容不應只是「回答完成」，而應讓使用者能夠：
看得懂、找得到、用得上、改得動、存得住、能追蹤、可複用。

### 2.1 通用要求
1. 先說明目的。
2. 再說明適用情境。
3. 接著提供具體內容。
4. 必須清楚標示假設與限制。
5. 必須讓使用者知道如何使用。
6. 若內容需保存，應提供建議檔名與分類方式。
7. 若內容可重複使用，應整理成模板。
8. 若內容涉及決策，應說明依據與風險。
9. 若內容涉及技術，應提供驗證方式。
10. 若內容涉及專業領域，應避免未經驗證的絕對化結論。

---

## 3. AI 內容產出的基本結構
```md
# 主題名稱
## 1. 目的
## 2. 適用對象
## 3. 使用情境
## 4. 輸入資料
## 5. 輸出內容
## 6. 操作步驟
## 7. 範例
## 8. 注意事項
## 9. 驗證方式
## 10. 儲存與命名建議
## 11. 後續擴充方向
```

---

## 4. Markdown 編寫規範
- **標題層級**：建議使用穩定層級 (H1 -> H2 -> H3)，避免標題層級混亂。
- **段落長度**：每個段落控制在 2 到 5 行。過長則改用條列、表格、流程或程式碼區塊。
- **表格使用時機**：適合用於比較、分類、優先級、決策依據、任務分工、檢核項目等。
- **Code Block 使用規則**：所有指令、程式碼、設定檔、prompt、檔案路徑都應使用 code block。

---

## 5. 檔案命名規範
- **建議命名格式**：`YYYY-MM-DD_主題_文件類型_v版本.md`
- **避免**：`final.md`, `new.md`, `test.md`, `最新.md` 等。

---

## 6. 資料夾分類建議
建議建立以下資料夾結構：
```text
docs/
├── prompts/
├── engineering/
├── design/
├── video-editing/
├── marketing/
├── business/
├── education/
├── research/
├── data-analysis/
├── project-management/
├── reports/
├── templates/
└── archive/
```

---

## 7. AI 內容優化方向
- **易讀性優化**：重點放前面、標題清楚、段落短、表格化比較、步驟明確、範例具體、不混合太多主題。
- **可操作性優化**：包含使用步驟、必要工具、輸入/輸出、檢查與修正方式。
- **可儲存性優化**：提供建議檔名、資料夾、版本號與文件用途。
- **可追蹤性優化**：加入 YAML metadata (如 title, version, date, author, status)。

---

## 8. AI 產出內容時的標準提示詞
```text
請幫我產出一份可直接儲存為 Markdown 的文件。
主題：[填入主題]
用途：[填入用途]
目標使用者：[填入使用者]
請遵守：
1. 使用清楚的 Markdown 標題層級。
2. 每個段落不要過長。
3. 必須包含目的、適用情境、操作步驟、範例、常見錯誤、驗證方式與檢核表。
4. 若涉及專業領域，請標示假設與限制。
5. 若涉及技術，請補充輸入、輸出、流程、設定方式與測試方式。
6. 若涉及工作流程，請補充任務順序、負責項目與完成標準。
7. 請避免空泛、偏頗、迷思式說法。
8. 請輸出完整 Markdown，不要只給摘要。
```

---

## 9. 文件品質檢核表
- [ ] 是否有明確標題
- [ ] 是否說明文件目的與適用對象
- [ ] 是否有清楚章節與具體操作步驟
- [ ] 是否有範例與注意事項
- [ ] 是否有驗證方式與儲存建議
- [ ] 是否避免空泛說法與未驗證斷言
- [ ] 是否能被後續修改與他人理解
"""

with open("c:/workspace/general_agent_skill.md", "w", encoding="utf-8") as f:
    f.write(general_content)
print("General file generated.")
