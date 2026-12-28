# 展開前後範例：報銷審核

## 在指定步驟引用範本

使用者要求：「把 `expense-review` 第 1-3 步的審核結果格式抽成範本。」

### Before

```markdown
- 1-2. `THINK` 依[報銷規則](rules/expense.md)，判斷每個項目通過或退回。
- 1-3. `WRITE` 撰寫 `review.md`，以「報銷審核結果」為標題，依序列出通過與退回的項目。
```

### After

```markdown
- 1-2. `THINK` 依[報銷規則](rules/expense.md)，判斷每個項目通過或退回。
- 1-3. `WRITE` 複製[審核結果範本](templates/review.md)為 `review.md`，並參考[填好的範例](templates/review.example.md)填入審核結果。
```

`/skill-template-form` 將標題與欄位寫入 `templates/review.md`。

```markdown
# 報銷審核結果

- 通過：{通過的項目}
- 退回：{退回的項目}
```

再寫一份填好的範例 `templates/review.example.md`。

```markdown
# 報銷審核結果

- 通過：交通費
- 退回：餐費
```

`/skill-sop` 只修改 1-3。1-2 仍依報銷規則判斷，執行到 1-3 才讀取範本與範例。
