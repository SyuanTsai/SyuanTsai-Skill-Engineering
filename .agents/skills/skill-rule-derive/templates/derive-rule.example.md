# 展開前後範例：報銷審核

## 首次展開：在指定步驟加入引用

使用者要求：「在 `expense-review` 的 1-2，餐費每人超過 300 元就退回。」

### Before

```markdown
- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `THINK` 判斷每個項目通過或退回。
```

### After

```markdown
- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `THINK` 依[報銷規則](rules/expense.md)，判斷每個項目通過或退回。
```

`/skill-rule-form` 在 `rules/expense.md` 寫入餐費上限。1-1 仍只讀報銷單與收據，執行到 1-2 才讀取報銷規則。

## 後續追加：沿用同一份規則檔

使用者要求：「在 1-2 再加一條，未附收據的項目一律退回。」

1-2 已引用適用的規則檔，因此 SOP 不變。以下只列出 `rules/expense.md` 的規則標題，完整內容由 `/skill-rule-form` 撰寫。

### Before

```markdown
## Rule ERev-EX-1：餐費每人不得超過 300 元
```

### After

```markdown
## Rule ERev-EX-1：餐費每人不得超過 300 元
## Rule ERev-EX-2：未附收據的項目一律退回
```
