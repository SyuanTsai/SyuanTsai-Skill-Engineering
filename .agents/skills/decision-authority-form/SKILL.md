---
name: decision-authority-form
description: 記錄每個規則或需求項目由誰決定（Authority），並記下被否決的內容。AI 新增或修改規則、需求項目、流程步驟、範本或腳本時，或使用者同意、否決、改寫這些內容時，使用此 Skill。
---

# SOP

## Phase 1 -- 標記決策來源

- 1-1. `THINK` 依[變更規則](rules/authority-change.md)，判斷這次誰對該項目做了什麼。
- 1-2. `READ` 若 AI 要新增或修改內容，依[否決規則](rules/rejection.md)，讀取對應的否決紀錄；沒有紀錄就略過。
- 1-3. `THINK` 若要加入的內容曾被否決，依[否決規則](rules/rejection.md)處理。
- 1-4. `THINK` 對照[轉換表](rules/authority-change.md)與[狀態表](rules/authority-state.md)，決定該項目的代碼或處理方式。
- 1-5. `WRITE` 依[轉換結果](rules/authority-change.md)更新該項目。若是新的規則或需求項目，依文件類型複製[規則範本](templates/rule.md)或[通用項目範本](templates/item.md)，並參考[規則範例](templates/rule.example.md)或[項目範例](templates/item.example.md)填寫；若是既有項目，只在範本指定的位置更新 `Authority`。
- 1-6. `WRITE` 若使用者否決了內容，依[否決規則](rules/rejection.md)寫入否決紀錄。
