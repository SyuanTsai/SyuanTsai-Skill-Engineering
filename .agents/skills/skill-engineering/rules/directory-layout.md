# 目錄規則

## Rule SEng-DL-1：檔案只放在目錄表列出的位置

Level：Must

Authority：AI

| 位置 | 放什麼 | 檔名範例 |
|---|---|---|
| `SKILL.md` | 名稱、使用時機與 SOP | 固定名稱 |
| `rules/` | 執行步驟時要遵守的規則 | `meal-limit.md` |
| `templates/` | 範本與範例 | `review-result.md` |
| `scripts/` | 步驟要執行的腳本 | `sum_expenses.py` |
| `references/` | 給人看的參考資料 | `review-guide.md` |

檔名用英文小寫，單字之間用 `-` 連接，Python 腳本用 `_`。檔案直接放在目錄下，不另開子目錄。`references/` 的檔案與空目錄裡的 `.gitkeep` 不需要被 SOP 引用。要增加目錄種類，先修改這張表，腳本只會建立指定且在表上的目錄。

Good Example：

報銷審核的說明文件放在表上的目錄。

```text
expense-review/references/review-guide.md
```

Bad Example：

同一份說明文件放進自行新增的目錄。

```text
expense-review/docs/review-guide.md
```
