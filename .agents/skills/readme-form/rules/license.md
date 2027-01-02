# 授權規則

## Rule RFor-LI-1：「授權」寫出實際的授權方式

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

## Rule RFor-LI-2：授權方式只依查證結果

Level：Must

Authority：AI

使用者已說明授權方式時，以使用者說的為準。否則查授權條款檔、套件設定與原始碼標頭；都查不到或彼此不一致時，列出查到的內容並詢問使用者，取得答案後才寫入，不自行選一個。第三方內容的聲明也要有檔案或使用者的說明才寫。

Good Example：

列出兩個檔案的差異，詢問使用者要採用哪種授權。

```text
expense-review 的 LICENSE 是 MIT，pyproject.toml 卻標示 Apache-2.0。
請問 README 應寫哪種授權？
```

Bad Example：

列出兩個檔案的差異，卻自行採用 MIT。

```text
expense-review 的 LICENSE 是 MIT，pyproject.toml 卻標示 Apache-2.0。
我會在 README 寫入 MIT 授權。
```
