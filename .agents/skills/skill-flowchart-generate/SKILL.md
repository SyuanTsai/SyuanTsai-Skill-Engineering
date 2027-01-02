---
name: skill-flowchart-generate
description: 讀懂任何 Skill 的工作流程，畫成給人看的流程圖。使用者想看某個 Skill 怎麼運作，或 Skill 的流程新增、修改完成後，使用此 Skill。
---

# SOP

## Phase 1 -- 讀懂流程

- 1-1. `READ` 讀取目標 Skill 的 `SKILL.md`；若它把整段流程交給引用檔案說明，再讀取該檔案。
- 1-2. `THINK` 依[流程解析規則](rules/flow-analysis.md)，找出主流程的步驟、判斷、跳轉與結束。

## Phase 2 -- 畫出流程圖

- 2-1. `READ` 若目標 Skill 的 `references/flowchart.md` 已存在，讀取它；若不是由本 Skill 產生，先取得使用者同意；若使用者不同意，到此結束。
- 2-2. `WRITE` 複製[流程圖範本](templates/flowchart.md)，參考[填好的範例](templates/flowchart.example.md)，依[用字與畫法規則](rules/flow-wording.md)填寫，存成目標 Skill 的 `references/flowchart.md`；若使用者指定其他位置，存到該處。
- 2-3. `DELEGATE` 在本 Skill 的資料夾用 `uv run --script scripts/check_flowchart.py "<流程圖檔案的完整路徑>"` 檢查流程圖。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
- 2-4. `THINK` 若腳本回報錯誤，回到 2-2 依錯誤訊息修正。

## Phase 3 -- 對照原文

- 3-1. `READ` 重讀流程圖與目標 Skill 的流程原文。
- 3-2. `THINK` 從原文的主流程逐步對到圖上，再從圖上逐格對回原文，確認沒有漏畫、多畫或接錯，並核對用字符合[用字與畫法規則](rules/flow-wording.md)；若有不符，回到 2-2。
