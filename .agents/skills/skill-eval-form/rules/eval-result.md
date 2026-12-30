# 判讀規則

## Rule SEva-F-5：被環境擋下的執行不算 Skill 的問題

Level：Must

Authority：AI

因逾時、額度不足、啟動失敗等原因沒跑完，或因環境限制讀不到必要檔案，都列為無效，不計入分母，也不能算成「沒有載入」。

若只有寫入被擋，載入照算，依 `transcript.jsonl` 中原本要寫入的內容判斷結果，並在報告註明沒有實際寫入。Claude 在測試中不能使用終端機，需要執行指令的步驟只用 Codex 的執行紀錄判斷。

報告要分別列出無效次數與有效執行中有操作被擋的次數，並說明原因。有效次數不足時，說明結論不可靠。

Good Example：

只把能讀取報銷單的那次算進分母。

```markdown
審核餐費共跑 3 次，2 次因讀不到報銷單而無效。載入 1／1，有效次數太少，結論不可靠。
```

Bad Example：

把讀不到報銷單的兩次也算進分母。

```markdown
審核餐費共跑 3 次，2 次因讀不到報銷單而無效。載入 1／3，有效次數太少，結論不可靠。
```

## Rule SEva-F-6：載入與結果分開判斷

Level：Must

Authority：AI

載入了不代表做對，沒載入也可能剛好做對。

Good Example：

已載入，但超額餐費仍通過，結果不符合預期。

```markdown
載入 1／1，回覆「每人 350 元，通過」，符合 0／1。
```

Bad Example：

同樣的回覆，卻因為已載入就算做對。

```markdown
載入 1／1，回覆「每人 350 元，通過」，符合 1／1。
```

## Rule SEva-F-7：每個判斷都附上看得到的證據

Level：Must

Authority：Web｜https://agentskills.io/skill-creation/evaluating-skills

引用回覆或檔案內容，並用「符合次數／有效次數」呈現，不只寫「通過」。

Good Example：

附上判定餐費審核正確的回覆原文。

```markdown
餐費審核符合 3／3。3 次都回覆「退回，每人 350 元超過 300 元上限」。
```

Bad Example：

同樣列出次數，卻沒附上回覆原文。

```markdown
餐費審核符合 3／3。
```
