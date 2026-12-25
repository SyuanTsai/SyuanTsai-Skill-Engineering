# 步驟動詞規則

## Rule S-SOP-3：每步從四個動詞選一個開頭，且只做一件主要的事

Level：Must

每步只做一件主要的事，必須以下列其中一個動詞開頭，並將動詞加上反引號：

- `READ`：取得資訊。
- `THINK`：分析、推導、評估或做出決策。
- `WRITE`：建立或修改具體的產出物。
- `DELEGATE`：將執行職責委派給 Script、工具或其他 Skill。

Good Example：

一步只做一件事，動詞都加上反引號。

```markdown
- 1-1. `READ` 讀取 `orders.csv`。
- 1-2. `THINK` 判斷哪些訂單要列入報表。
- 1-3. `DELEGATE` 將選出的訂單交給 `scripts/build_report.py`，產生報表。
- 1-4. `WRITE` 撰寫報表摘要，列出重點。
```

Bad Example：

四件事擠在同一步，動詞也沒加反引號。

```markdown
- 1-1. READ 讀取 `orders.csv`、判斷哪些訂單要列入、產生報表並撰寫摘要。
```

## Rule S-SOP-4：每一步都是要執行的動作

Level：Must

提醒與背景說明不能單獨寫成一步。

Good Example：

兩步都有要做的事。

```markdown
- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `THINK` 判斷每個項目通過或退回。
```

Bad Example：

1-2 只是提醒，沒有要執行的動作。

```markdown
- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `THINK` 注意審核必須公平。
- 1-3. `THINK` 判斷每個項目通過或退回。
```

## Rule S-SOP-5：`READ` 只取得尚未提供或需要重新確認的資訊

Level：Must

若資訊已在對話中提供且不需要重新確認，步驟不可重複讀取。

Good Example：

只讀取對話中還沒有的設定檔。

```markdown
- 1-1. `READ` 讀取 `config.json`。
```

Bad Example：

需求已經在對話中，不需要再讀。

```markdown
- 1-1. `READ` 讀取使用者的需求。
- 1-2. `READ` 讀取 `config.json`。
```

## Rule S-SOP-6：規則檔與範本在用到的那一步才讀取

Level：Must

規則檔或範本必須在實際套用它的步驟中讀取，不提前獨立讀取。

Good Example：

修正用語時才讀取用語規則。

```markdown
- 1-1. `READ` 讀取 `draft.md`。
- 1-2. `WRITE` 依[用語規則](rules/wording.md)修正 `draft.md`。
```

Bad Example：

先讀了規則，卻到後面的步驟才用。

```markdown
- 1-1. `READ` 讀取[用語規則](rules/wording.md)。
- 1-2. `READ` 讀取 `draft.md`。
- 1-3. `WRITE` 修正 `draft.md` 的用語。
```

## Rule S-SOP-7：規則檔已有的內容，步驟不重複寫

Level：Must

步驟仍要寫清楚要做什麼、對象與條件；規則檔已定義的細節不在步驟中重複。

Good Example：

步驟寫出要做什麼與對象，餐費上限只留在報銷規則。

```markdown
- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `THINK` 依[報銷規則](rules/expense.md)，判斷每個項目通過或退回。
```

Bad Example：

餐費上限在報銷規則已經有了，步驟又寫一次。

```markdown
- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `THINK` 依[報銷規則](rules/expense.md)，判斷每個項目通過或退回，餐費每人上限 300 元。
```
