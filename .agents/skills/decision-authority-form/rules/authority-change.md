# Authority 變更

## Rule DAut-F-3：用同一個情況分辨改文字和改規格

Level：Must

同一個情況照新舊文字各做一次。結果相同是改文字，結果不同或判斷不出來就當作改規格。

Good Example：

用剛好 300 元的餐費試出差別。

```text
「超過 300 元退回」改成「滿 300 元退回」。原本通過，現在退回，屬於改規格。
```

Bad Example：

只看改了幾個字，漏掉結果的差異。

```text
「超過 300 元退回」改成「滿 300 元退回」。只換了幾個字，屬於改文字。
```

## Rule DAut-F-4：依這次發生的事更新 Authority

Level：Must

- AI 一改規格，先前的同意就失效。
- 同意只能提高權重，不能降低。
- 只有人自己說出內容，才能標為 Hum。

| 這次發生的事 | 原狀態 | 結果 |
|---|---|---|
| 人說出規則或用自己的話重講 | 任何 | Hum |
| AI 依外部來源寫出 | — | Doc 類 |
| AI 自己加，包括人說「幫我補完」 | — | AI |
| AI 只調文字 | Hum | Hum+AI |
| AI 只調文字 | 其他 | 不變 |
| AI 改規格 | Hum、Hum+AI、AI+Edit | Hum>AI |
| AI 改規格 | AI+One、AI+All | 有依據改為 Doc 類，否則改為 AI |
| AI 查文件，結果與人說的一致 | Hum | 不變 |
| 文件不同，人只要求查證 | 任何 | 不變，AI 列出差異 |
| 文件不同，人要求照文件改 | Hum | Doc 類 |
| 人動手改內容 | 任何 AI 狀態 | AI+Edit |
| 人單獨同意這一條 | AI、Hum>AI | AI+One |
| 人整批同意，例如「都可以」 | AI | AI+All |
| 人整批同意 | Hum>AI | 不變 |
| 人同意有外部依據的項目 | Doc 類 | 不變 |
| 人否決 | 任何 | 刪除該項目，並依[否決規則](rejection.md)記錄。 |

表中沒列出的情況，依[狀態表](authority-state.md)的「情況」判斷。

Good Example：

人說「餐費每人上限 300 元」，AI 自行改成 400 元，標出規格已改。

```markdown
Authority：Hum>AI
```

Bad Example：

同樣改成 400 元，卻標成只調整文字。

```markdown
Authority：Hum+AI
```
