# Authority 狀態與權重

## Rule DAut-F-1：每個項目只記目前的 Authority

Level：Must

Authority 只做紀錄，不得擋住開發。每項只加一行 `Authority：{代碼}`，有外部依據時寫成 `Authority：{代碼}｜{依據}`。不留歷史。

| 權重 | 代碼 | 情況 |
|---|---|---|
| 1 | Hum | 人自己說出內容 |
| 1 | Hum+AI | 人決定，AI 只調整文字 |
| 2 | AI+Edit | AI 提出，人改過內容後採用 |
| 3 | Doc、Jira、Notion、Web… | AI 依外部來源撰寫，按來源填代碼。縮寫可擴充，權重相同，統稱「Doc 類」 |
| 4 | AI+One | AI 提出，人單獨同意這一條 |
| 5 | AI+All | AI 提出，人整批同意 |
| 6 | Hum>AI | 人決定後，AI 改了規格 |
| 7 | AI | AI 自己加的，沒有依據 |

Good Example：

AI 依報銷需求單寫出餐費上限，標明來源和單號。

```markdown
Authority：Jira｜PROJ-123
```

Bad Example：

同一條餐費規則保留了舊標記。

```markdown
Authority：AI
Authority：Jira｜PROJ-123
```

## Rule DAut-F-2：衝突時採用權重較高的項目

Level：Must

權重 1 最高。項目衝突時，直接採用權重較高的，只有同權重又衝突才問人。

Good Example：

餐費上限有兩種說法，直接採用權重較高的那條。

```text
Hum 定為 300 元，Jira 定為 400 元。採用 300 元。
```

Bad Example：

兩個來源權重相同，AI 卻自行選了一條。

```text
Doc 定為 300 元，Jira 定為 400 元。採用 400 元。
```

## Rule DAut-F-3：待看清單按權重由低到高排列

Level：Must

待看清單只在對話中顯示，不存檔。排除 Hum 和 Hum+AI，其餘從權重最低的 AI 開始列。

Good Example：

先列 AI 自行補的收據要求，再列有依據的餐費上限。

```text
收據要求（AI）→ 餐費上限（Jira）
```

Bad Example：

清單混入人決定的交通費規則。

```text
收據要求（AI）→ 交通費規則（Hum）
```
