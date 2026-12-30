---
name: decision-authority-form
description: 記錄每個規則或需求項目由誰決定（Authority）。AI 新增或修改規則、需求項目時，或使用者同意、否決、改寫這些項目時，以及項目互相衝突時，使用此 Skill。
---

# SOP

## Phase 1 -- 標記決策來源與處理衝突

- 1-1. `THINK` 依[變更規則](rules/authority-change.md)，判斷這次誰對該項目做了什麼。
- 1-2. `THINK` 對照[轉換表](rules/authority-change.md)與[狀態表](rules/authority-state.md)，決定該項目的代碼或處理方式。
- 1-3. `WRITE` 依[轉換結果](rules/authority-change.md)更新該項目。若是新項目，依文件類型複製[規則範本](templates/rule.md)或[通用項目範本](templates/item.md)，並參考[規則範例](templates/rule.example.md)或[項目範例](templates/item.example.md)填寫；若是既有項目，只在範本指定的位置更新 `Authority`。
- 1-4. `THINK` 若項目互相衝突，依[權重規則](rules/authority-state.md)處理。
- 1-5. `WRITE` 若使用者想審核，在對話中複製[待看清單範本](templates/review-list.md)，依[清單規則](rules/authority-state.md)並參考[範例](templates/review-list.example.md)填寫。
