# 腳本步驟格式

## Rule SScr-F-SS-1：步驟用 `uv run --script` 執行腳本

Level：Must

在呼叫腳本的步驟中，用 `uv run --script` 加上腳本路徑與所需參數，讓 `uv` 依腳本開頭的宣告執行。步驟要寫明在本 Skill 的資料夾執行，腳本路徑從 `scripts/` 開始寫，要讀取或產出的檔案則傳入完整路徑，並用雙引號包住。指令不加管線、變數等特定 shell 才有的語法。

Good Example：

用 `uv run --script` 執行加總腳本。

```markdown
- 1-3. `DELEGATE` 在本 Skill 的資料夾用 `uv run --script scripts/sum_expenses.py "<報銷單 CSV 的完整路徑>"` 加總各類別的報銷金額。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
```

Bad Example：

用 `python3` 直接執行加總腳本。

```markdown
- 1-3. `DELEGATE` 在本 Skill 的資料夾用 `python3 scripts/sum_expenses.py "<報銷單 CSV 的完整路徑>"` 加總各類別的報銷金額。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
```

## Rule SScr-F-SS-2：步驟寫明找不到 `uv` 時的處理方式

Level：Must

在呼叫腳本的步驟中寫明，若找不到 `uv`，先停下並向使用者說明缺少 `uv`，取得使用者同意後才安裝。

Good Example：

寫明找不到 `uv` 時要停下說明，取得同意後才安裝。

```markdown
- 1-3. `DELEGATE` 在本 Skill 的資料夾用 `uv run --script scripts/sum_expenses.py "<報銷單 CSV 的完整路徑>"` 加總各類別的報銷金額。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
```

Bad Example：

沒寫找不到 `uv` 時該怎麼做。

```markdown
- 1-3. `DELEGATE` 在本 Skill 的資料夾用 `uv run --script scripts/sum_expenses.py "<報銷單 CSV 的完整路徑>"` 加總各類別的報銷金額。
```
