---
name: decision-authority-form
description: 規範 Authority 標記的格式，用一行標明每個項目是人決定、AI 依外部來源寫的，還是 AI 自己加的。撰寫、修改、同意或否決規則與需求，或處理互相衝突的規則時，使用此 Skill。
---

# SOP

## Phase 1 -- 標記決策來源與處理衝突

- 1-1. `THINK` 依[變更規則](rules/authority-change.md)，判斷這次誰對該項目做了什麼。
- 1-2. `THINK` 對照[轉換表](rules/authority-change.md)與[狀態表](rules/authority-state.md)，決定該項目的代碼或處理方式。
- 1-3. `WRITE` 依[轉換結果](rules/authority-change.md)更新該項目。若是新項目，依文件類型複製[規則範本](templates/rule.md)或[通用項目範本](templates/item.md)，並參考[規則範例](templates/rule.example.md)或[項目範例](templates/item.example.md)填寫；若是既有項目，只在範本指定的位置更新 `Authority`。
- 1-4. `THINK` 若項目互相衝突，依[權重規則](rules/authority-state.md)處理。
- 1-5. `WRITE` 若使用者想審核，在對話中複製[待看清單範本](templates/review-list.md)，依[清單規則](rules/authority-state.md)並參考[範例](templates/review-list.example.md)填寫。
