---
name: skill-template-derive
description: 當使用者指定既有 Skill 的某個 SOP 步驟，想固定該步驟產出檔案的格式時，使用此 Skill，讓範本在執行該步驟時才載入。
---

# SOP

## Phase 1 -- 定位步驟與範本

- 1-1. `READ` 讀取目標 Skill 的 `SKILL.md` 與指定步驟已引用的範本。
- 1-2. `THINK` 根據步驟原文與使用者需求，分辨要固定的是檔案格式還是判斷標準；若無法確定是哪一步或要固定什麼，先向使用者釐清。
- 1-3. `DELEGATE` 若需求包含判斷標準，交給 [/skill-rule-derive](../skill-rule-derive/SKILL.md) 處理；若只有判斷標準，到此結束。
- 1-4. `THINK` 對照[展開前後範例](templates/derive-template.example.md)，優先沿用符合產出格式的範本，沒有合適的範本才在目標 Skill 的 `templates/` 下另選檔名。

## Phase 2 -- 展開範本

- 2-1. `DELEGATE` 將指定步驟、產出檔案的格式與範本路徑交給 [/skill-template-form](../skill-template-form/SKILL.md)，新增或修訂範本與填好的範例。
- 2-2. `DELEGATE` 若步驟未引用範本與範例、未寫明複製後填寫，或仍重複格式細節，交給 [/skill-sop](../skill-sop/SKILL.md) 只修改指定步驟，保留原動作、對象與執行條件，改成在該步驟複製範本，並參考範例填寫。

## Phase 3 -- 檢查展開結果

- 3-1. `READ` 從指定步驟循相對連結讀取範本與範例。
- 3-2. `THINK` 確認範本涵蓋要固定的格式、只在用到時載入，且未改變其他步驟的行為；若有不符，回到 1-2。
