---
name: skill-script-derive
description: 當使用者指定既有 Skill 的某個 SOP 步驟，想改由腳本執行時，使用此 Skill，將需要 AI 判斷的部分留在步驟中。
---

# SOP

## Phase 1 -- 定位步驟與腳本

- 1-1. `READ` 讀取目標 Skill 的 `SKILL.md` 與指定步驟已引用的腳本。
- 1-2. `THINK` 依[腳本委派邊界](rules/script-boundary.md)、步驟原文與使用者需求，分辨哪些工作交給腳本，哪些留給 AI。若無法確定，先向使用者釐清。
- 1-3. `THINK` 確認是否有適合交給腳本的工作；若沒有，向使用者說明原因後結束。
- 1-4. `THINK` 對照[展開前後範例](templates/derive-script.example.md)，優先沿用職責與輸入輸出相符的腳本，沒有合適的腳本才在目標 Skill 的 `scripts/` 下另選檔名。

## Phase 2 -- 展開腳本

- 2-1. `DELEGATE` 將腳本的職責、輸入、預期輸出與檔案路徑交給 [/skill-script-form](../skill-script-form/SKILL.md)，撰寫或修改腳本並實際執行。
- 2-2. `DELEGATE` 交給 [/skill-sop](../skill-sop/SKILL.md) 依[腳本委派邊界](rules/script-boundary.md)與[腳本步驟格式](../skill-script-form/rules/script-step.md)，只修改指定步驟來呼叫腳本。若同時需要腳本與 AI 判斷，依先後順序拆成多步，每步只做其中一種，並重新編號。

## Phase 3 -- 檢查展開結果

- 3-1. `READ` 重讀修改後的指定步驟、該步驟呼叫的腳本，以及呼叫同一腳本的其他步驟。
- 3-2. `THINK` 確認腳本只執行分派的工作、步驟傳入的資料與執行結果符合需求，腳本與 AI 判斷沒有擠在同一步，且未改變其他步驟的行為。若有不符，回到 1-2。
