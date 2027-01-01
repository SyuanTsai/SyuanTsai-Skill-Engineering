# README 內容規則

## Rule RFor-1：二級標題的名稱與順序照範本

Level：Must

Authority：Hum+AI

二級標題不可增加、刪除、改名或調換順序。

Good Example：

`expense-review` 的用法放在「開始使用」。

```markdown
## 開始使用

執行 `python review.py expenses.csv` 審核報銷單。
```

Bad Example：

把「開始使用」改成「快速上手」。

```markdown
## 快速上手

執行 `python review.py expenses.csv` 審核報銷單。
```

## Rule RFor-2：範本沒有的主題放在最相關的章節

Level：Must

Authority：AI

範本沒有的主題，用三級標題放進最相關的章節。

Good Example：

「報銷單格式」是「開始使用」底下的三級標題。

```markdown
## 開始使用

### 報銷單格式
```

Bad Example：

把「報銷單格式」另列為二級標題。

```markdown
## 開始使用

## 報銷單格式
```

## Rule RFor-3：只寫有依據的內容

Level：Must

Authority：AI

只寫專案檔案或使用者提供的內容。兩者都沒提供時，該節填「無」，不推測。「授權」改依 RFor-6。

Good Example：

專案和使用者都沒提供相關文件，填「無」。

```markdown
## 相關文件

無
```

Bad Example：

自行猜了一份報銷審核手冊的路徑。

```markdown
## 相關文件

[報銷審核手冊](docs/review.md)
```

## Rule RFor-4：改寫 README 時保留仍然正確的內容

Level：Must

Authority：AI

仍然正確的內容照原文移到對應章節，不重新措辭，也不翻譯。標題前的註解與徽章留在原處。只有與專案檔案不符或重複的內容才更正或刪除。

Good Example：

原本列出的兩項檢查都還有效，兩項都保留。

```markdown
## 功能

- 檢查餐費是否超過上限。
- 檢查是否附上收據。
```

Bad Example：

刪掉仍然有效的收據檢查。

```markdown
## 功能

- 檢查餐費是否超過上限。
```

## Rule RFor-6：「授權」寫出實際的授權方式

Level：Must

Authority：Hum+AI

「授權」不寫「無」，也不寫「待確認」這類佔位字。

Good Example：

使用者說明採用 MIT 授權，寫出授權方式。

```markdown
## 授權

本專案採用 MIT 授權。
```

Bad Example：

使用者說明採用 MIT 授權，卻仍填「無」。

```markdown
## 授權

無
```
