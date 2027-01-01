# 腳本委派邊界

## Rule SScr-D-SB-1：只把可重複、輸入與輸出明確的工作交給腳本

Level：Must

相同的輸入每次都要得到相同的結果，例如加總、格式轉換與固定條件的檢查。需要理解內容或權衡情況的工作留給 AI。

Good Example：

加總的輸入與輸出明確，交給腳本；收據是否合理要看內容，留給 AI。

```markdown
- 腳本：加總報銷單各類別的金額。
- AI：判斷每張收據的內容是否合理。
```

Bad Example：

收據是否合理要看內容判斷，卻交給腳本。

```markdown
- 腳本：加總報銷單各類別的金額，並判斷每張收據的內容是否合理。
```

## Rule SScr-D-SB-2：改用腳本後，步驟仍寫明動作與目的

Level：Must

步驟保留原本的對象與執行條件，並寫明腳本要完成什麼。

Good Example：

從步驟就看得出何時執行、要完成什麼。

```markdown
- 1-3. `DELEGATE` 若所有項目都通過，在本 Skill 的資料夾用 `uv run --script scripts/sum_expenses.py "<報銷單 CSV 的完整路徑>"` 加總報銷單各類別的金額。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
```

Bad Example：

步驟只剩執行腳本，看不出何時執行、要完成什麼。

```markdown
- 1-3. `DELEGATE` 在本 Skill 的資料夾執行 `uv run --script scripts/sum_expenses.py "<報銷單 CSV 的完整路徑>"`。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
```
