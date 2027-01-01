# 改動範圍規則

## Rule SEng-CS-1：依根因或刪除的影響決定改動範圍

Level：Must

範圍由小到大依序是單一檔案的內容、單一步驟、整個 Skill 的流程、Skill 之間的分工。選能真正消除根因或處理刪除影響的範圍：只有一條規則寫錯，就只修那條規則；根因在流程或分工，就重寫該處，不能用小修小補掩蓋。

Good Example：

只有餐費上限寫錯，改動限於這條規則。

```markdown
改動範圍：在 `expense-review` 的 `rules/expense.md` 修正 ERev-EX-1，將每人上限從 500 元改為 300 元。
```

Bad Example：

同樣只有餐費上限寫錯，卻連審核流程也重寫。

```markdown
改動範圍：在 `expense-review` 的 `rules/expense.md` 修正 ERev-EX-1，將每人上限從 500 元改為 300 元，並重寫整個審核流程。
```

## Rule SEng-CS-2：保留使用者要的結果，刪除被取代的做法

Level：Must

以使用者要的結果為準。新做法取代舊做法時，方案必須同時列出要刪除的舊步驟、規則或檔案，不能讓兩套做法並存。

Good Example：

改用腳本加總後，方案列出要刪除的舊步驟。

```markdown
預期結果：`expense-review` 列出各類別的報銷總額。
新做法：交給 `scripts/sum_expenses.py` 加總。
要刪除的內容：原本由 AI 逐類加總的步驟。
```

Bad Example：

改用腳本加總後，方案仍保留原本的加總步驟。

```markdown
預期結果：`expense-review` 列出各類別的報銷總額。
新做法：交給 `scripts/sum_expenses.py` 加總。
要刪除的內容：無。
```
