---
name: skill-engineering
description: 建立、優化或刪除 Skill 的總入口。當使用者描述想要的 Skill，或對既有 Skill 的結果不滿意時，使用此 Skill，先與使用者確認方案，再調度其他 Skill 完成。
---

# SOP

## Phase 1 -- 確認需求與範圍

- 1-1. `THINK` 判斷使用者要建立、優化還是刪除 Skill；若無法確定目標 Skill 或想要的結果，先向使用者釐清。
- 1-2. `DELEGATE` 若目標 Skill 已存在，在本 Skill 的資料夾用 `uv run --script scripts/find_references.py "<skills 資料夾的完整路徑>" "<目標 Skill 名稱>"` 找出它與其他 Skill 的引用關係。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
- 1-3. `DELEGATE` 若要優化既有 Skill，在本 Skill 的資料夾用 `uv run --script scripts/prepare_directories.py "<目標 Skill 資料夾的完整路徑>"` 找出與目錄表的差異。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
- 1-4. `READ` 若目標 Skill 已存在，讀取其 `SKILL.md`、它引用的檔案、其他 Skill 中引用它的檔案，以及引用掃描結果中 `unscanned_files` 列出的檔案。

## Phase 2 -- 找出根因

- 2-1. `THINK` 若要優化既有 Skill，依[根因規則](rules/root-cause.md)與使用者遇到的情況或想改善的地方，找出根因；若不是優化，跳到 3-1。
- 2-2. `WRITE` 複製[根因報告範本](templates/root-cause-report.md)的內容，並參考[填好的範例](templates/root-cause-report.example.md)填寫，在對話中交給使用者。
- 2-3. `READ` 取得使用者對根因的確認，確認前不進入 Phase 3；若使用者不同意，回到 2-1。

## Phase 3 -- 提出方案

- 3-1. `THINK` 若目標 Skill 已存在，依[改動範圍規則](rules/change-scope.md)，決定要改動的範圍。若要新增用來做 Skill 的 Skill，或為它改名，依[命名規則](rules/skill-name.md)決定名稱。
- 3-2. `DELEGATE` 若需要新增或調整流程，將需求、根因與改動範圍交給 [/skill-sop](../skill-sop/SKILL.md)，只在對話中擬出並檢查 SOP 草稿，不寫入檔案；若流程不變，沿用現有 SOP。
- 3-3. `THINK` 依[展開規則](rules/step-derive.md)，逐步判斷 SOP 的哪些步驟要展開或修訂。若展開會改變步驟，一併更新 SOP 草稿。
- 3-4. `THINK` 若目標 Skill 已存在，對照方案與既有檔案，找出不再需要的內容，以及要跟著更新的引用。
- 3-5. `THINK` 依[目錄規則](rules/directory-layout.md)，決定要新增的目錄：新 Skill 列出目錄表的全部目錄，既有 Skill 只列這次改動需要的目錄，其他差異列出並建議保留或搬移。
- 3-6. `WRITE` 複製[提案範本](templates/change-proposal.md)的內容，並參考[填好的範例](templates/change-proposal.example.md)填寫，在對話中交給使用者。
- 3-7. `READ` 取得使用者對方案的確認，確認前不修改檔案；若使用者要調整，回到 3-1。

## Phase 4 -- 執行方案

- 4-1. `WRITE` 若是新 Skill，或名稱、使用時機有變，寫入 `SKILL.md` 的 `name` 與 `description`，並讓資料夾名稱與 `name` 一致。
- 4-2. `WRITE` 若方案要搬移與目錄表不符的項目，依方案搬移，不覆蓋既有檔案。
- 4-3. `DELEGATE` 若方案列出要新增的目錄，在本 Skill 的資料夾用 `uv run --script scripts/prepare_directories.py "<目標 Skill 資料夾的完整路徑>" <方案列出的目錄名稱>` 建立這些目錄。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
- 4-4. `DELEGATE` 若 SOP 有變，將確認過的 SOP 交給 [/skill-sop](../skill-sop/SKILL.md)，照原文寫入對應的 Skill；若需要增減內容，回到 3-6。
- 4-5. `DELEGATE` 將要展開或修訂的步驟原文與確認過的內容，依類型交給 [/skill-rule-derive](../skill-rule-derive/SKILL.md)、[/skill-template-derive](../skill-template-derive/SKILL.md) 或 [/skill-script-derive](../skill-script-derive/SKILL.md)。若還需要改動確認過的步驟，回到 3-6。
- 4-6. `WRITE` 更新方案中列出的其他引用。
- 4-7. `WRITE` 刪除方案中列為不再需要的規則、範本、腳本或整個 Skill；若因此留下空目錄，放入空的 `.gitkeep`。

## Phase 5 -- 檢查整體結果

- 5-1. `DELEGATE` 在本 Skill 的資料夾用 `uv run --script scripts/find_references.py "<skills 資料夾的完整路徑>" "<目標 Skill 名稱>"` 找出失效的連結與剩下的引用；若有改名，新舊名稱各執行一次。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
- 5-2. `DELEGATE` 若目標 Skill 沒有被刪除，在本 Skill 的資料夾用 `uv run --script scripts/prepare_directories.py "<目標 Skill 資料夾的完整路徑>"` 檢查與目錄表的差異。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
- 5-3. `READ` 重讀所有修改過的檔案，並讀取引用掃描結果中 `unscanned_files` 列出的檔案。
- 5-4. `THINK` 依使用者的需求或遇到的情況重走流程，確認能得到預期結果、符合方案、引用都有效，除了方案中保留的差異，目錄與檔案位置符合[目錄規則](rules/directory-layout.md)，且沒有留下不再使用的檔案；若執行有誤，回到 Phase 4 對應的步驟；若方案有誤，回到 3-1。
