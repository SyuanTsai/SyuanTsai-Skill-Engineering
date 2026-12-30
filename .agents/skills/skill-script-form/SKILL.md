---
name: skill-script-form
description: 規範 Skill 腳本檔（scripts/*.py）的格式。撰寫或修改腳本時使用。
---

# SOP

## Phase 1 -- 編寫腳本

- 1-1. `READ` 若目標 Skill 已有腳本，讀取與這次職責相關的腳本。
- 1-2. `THINK` 根據腳本要完成的工作，決定輸入與預期輸出。
- 1-3. `WRITE` 依[腳本檔格式](rules/script-format.md)，撰寫或修改腳本。

## Phase 2 -- 檢查腳本

- 2-1. `DELEGATE` 依[腳本步驟格式](rules/script-step.md)，在目標 Skill 的資料夾傳入所需的測試參數執行腳本，例如 `uv run --script scripts/{檔名}.py "<測試資料的完整路徑>"`。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
- 2-2. `THINK` 對照腳本檔格式與預期輸出，確認腳本格式與執行結果都符合；若有不符，回到 1-2。
