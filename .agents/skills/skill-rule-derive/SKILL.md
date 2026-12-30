---
name: skill-rule-derive
description: 當使用者指定既有 Skill 的某個 SOP 步驟，想展開或追加該步驟要遵守的規則時，使用此 Skill，讓規則檔在執行該步驟時才載入。
---

# SOP

## Phase 1 -- 定位步驟與規則檔

- 1-1. `READ` 讀取目標 Skill 的 `SKILL.md` 與指定步驟已引用的規則檔。
- 1-2. `THINK` 根據步驟原文與使用者需求，找出要展開的判斷標準；若無法確定是哪一步或要把關什麼，先向使用者釐清。
- 1-3. `THINK` 對照[展開前後範例](templates/derive-rule.example.md)，優先沿用主題與適用範圍相符的規則檔，沒有合適的檔案才在目標 Skill 的 `rules/` 下另選檔名。

## Phase 2 -- 展開規則

- 2-1. `DELEGATE` 將指定步驟、判斷標準與規則檔路徑交給 [/skill-rule-form](../skill-rule-form/SKILL.md)，新增或修訂規則，已有相同規則則不重複新增。
- 2-2. `DELEGATE` 若缺少引用或步驟仍重複規則細節，交給 [/skill-sop](../skill-sop/SKILL.md) 只修改指定步驟，保留原動作、對象與執行條件，改在該步驟直接引用規則檔。

## Phase 3 -- 檢查展開結果

- 3-1. `READ` 從修改後的指定步驟循相對連結讀取規則檔。
- 3-2. `THINK` 確認新規則涵蓋需求、只在用到時載入，且未改變其他步驟的行為；若有不符，回到 1-2。
