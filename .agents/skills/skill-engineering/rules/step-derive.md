# 展開規則

## Rule SEng-SD-1：依步驟內容分別展開

Level：Must

判斷標準寫成規則，產出檔案的固定格式寫成範本，符合[腳本委派邊界](../../skill-script-derive/rules/script-boundary.md)的工作交給腳本。同一步含有多種內容時，分開處理。

Good Example：

把退回條件和審核結果的格式分開，分別寫進規則與範本。

```markdown
`expense-review` 的審核結果：
- 規則：餐費每人超過 300 元就退回。
- 範本：`review.md` 依序列出通過與退回的項目。
```

Bad Example：

把審核結果的格式也寫進規則。

```markdown
`expense-review` 的審核結果：
- 規則：餐費每人超過 300 元就退回。
- 規則：`review.md` 依序列出通過與退回的項目。
```

## Rule SEng-SD-2：只展開有需要的步驟

Level：Must

一句話就能說清楚的步驟維持原樣，不預先建立規則、範本或腳本。

Good Example：

讀取哪些資料已經寫清楚，保留原步驟。

```markdown
- 1-1. `READ` 讀取報銷單與收據。
```

Bad Example：

讀取哪些資料已經寫清楚，卻預先建了一份規則檔。

```markdown
- 1-1. `READ` 依[讀取規則](rules/read.md)讀取報銷單與收據。
```
