---
name: skill-eval-form
description: 檢驗 Skill 的實際效果。想知道某個 Skill 在該用時會不會自動載入、會不會誤用、照做的結果是否符合預期，或比較修改前後的差異時，使用此 Skill。
---

# SOP

## Phase 1 -- 設計案例

- 1-1. `READ` 讀取目標 Skill 的 `SKILL.md`、它引用的檔案，以及同一個 skills 資料夾中其他 Skill 的 `description`。
- 1-2. `THINK` 依[案例規則](rules/eval-case.md)與想知道的問題，決定案例，以及是否要比較不同版本。
- 1-3. `WRITE` 在 skills 資料夾以外的新資料夾，複製[案例範本](templates/cases.json)並參考[填好的範例](templates/cases.example.json)填寫。案例要用到的檔案放在與 `cases.json` 同一層的 `fixture/`。要讓 AI 修改的檔案不可放在 `fixture/.claude/` 或 `fixture/.agents/`，否則寫入會被擋下。

## Phase 2 -- 執行案例

- 2-1. `DELEGATE` 在本 Skill 的資料夾用 `uv run --script scripts/run_cases.py "<cases.json 的完整路徑>" "<skills 資料夾的完整路徑>" "<結果資料夾的完整路徑>"`，在全新的對話中執行每個案例，並統計目標 Skill 的載入次數；要比較版本時，每個版本各執行一次。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。

## Phase 3 -- 判讀結果

- 3-1. `READ` 讀取結果資料夾的 `summary.json`，以及寫有預期結果的案例每一次的回覆與改動的檔案。對於 `runs` 中 `blocked` 不為空的每一次執行，也讀取該次的 `transcript.jsonl`。
- 3-2. `THINK` 依[判讀規則](rules/eval-result.md)，判斷每一次是否符合預期，並找出不符合的原因。
- 3-3. `WRITE` 複製[報告範本](templates/eval-report.md)的內容，並參考[填好的範例](templates/eval-report.example.md)填寫，在對話中交給使用者。
