# 範本檔格式

## Rule STem-F-TF-1：範本檔的全部內容就是要產出的檔案

Level：Must

使用範本時，複製一份再改寫。範本裡不可夾帶使用說明。逐條的判斷標準寫在規則檔。

Good Example：

範本裡只有審核結果的標題與欄位。

```markdown
# 報銷審核結果

- 通過：{通過的項目}
- 退回：{退回的項目}
```

Bad Example：

範本開頭多了一行使用說明。

```markdown
請將報銷項目依審核結果填入下方欄位。

# 報銷審核結果

- 通過：{通過的項目}
- 退回：{退回的項目}
```

## Rule STem-F-TF-2：變動的內容用填位符號標出

Level：Must

填位符號預設寫成 `{說明}`，只有與產出檔案的語法衝突時，才改用其他寫法。同一份範本只用一種寫法。

Good Example：

通過的項目每次都可能不同，用填位符號標出。

```markdown
- 通過：{通過的項目}
- 退回：{退回的項目}
```

Bad Example：

把這次通過的交通費寫死在範本裡。

```markdown
- 通過：交通費
- 退回：{退回的項目}
```

## Rule STem-F-TF-3：用來產出檔案的範本必須附填好的範例

Level：Must

範例與範本放在同一個資料夾，檔名在副檔名前加上 `.example`。範例的格式與範本相同，填位符號都換成實際內容。

Good Example：

審核結果的範本附有填好的範例。

```text
templates/review.md
templates/review.example.md
```

Bad Example：

審核結果只有範本，沒有填好的範例。

```text
templates/review.md
```
