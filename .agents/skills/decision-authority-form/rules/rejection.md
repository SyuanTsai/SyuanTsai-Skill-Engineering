# 否決規則

## Rule DAut-F-5：否決的內容記到對應部位的檔案

Level：Must

每個否決寫一行 `- {不做什麼}｜{原因}`，原因不知道就寫「不明」。不記日期、誰或歷史。沒有否決過就不建檔。平常執行不讀否決紀錄，也不在被改的 `SKILL.md` 或文件裡引用。

| 被否決的內容 | 記到哪裡 |
|---|---|
| Skill 的 SOP 步驟 | 該 Skill 的 `rejected/sop.md` |
| Skill 的規則 | 該 Skill 的 `rejected/rule.md` |
| Skill 的範本 | 該 Skill 的 `rejected/template.md` |
| Skill 的腳本 | 該 Skill 的 `rejected/script.md` |
| 其他文件的項目 | 該文件同一層的 `rejected/{原檔名}` |

Good Example：

在報銷 Skill 的 `rejected/sop.md` 記下被否決的步驟和原因。

```markdown
- 寄送報銷通知｜系統已自動通知
```

Bad Example：

記了日期和人，卻漏了原因。

```markdown
- 5 月 1 日小王否決寄送報銷通知
```

## Rule DAut-F-6：曾被否決的內容，先問人才能加回

Level：Must

只讀要改的那個部位的紀錄。用意相同就算，換句話說或換個名稱也一樣。指出是哪一條和原因，問使用者是否仍要加入。回覆前不加入，其他不相關的改動照常進行。

使用者決定加回時，刪除那一行紀錄，再照[轉換表](authority-change.md)標 Authority。使用者在這次對話中已明確說要加回，就不必再問。

Good Example：

加回寄送報銷通知的步驟前，先問使用者。

```text
「寄送報銷通知」曾被否決，因為系統已自動通知。仍要加回這一步嗎？
```

Bad Example：

換個名稱就直接加回。

```markdown
- 1-3. `DELEGATE` 用郵件工具寄出報銷結果信。
```
