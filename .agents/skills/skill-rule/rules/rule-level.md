# 強制程度規則

## Rule 1：每條 Rule 依實際的強制程度標示一個 Level

Level：Must

- `Must`：一定要遵守。
- `Should`：預設遵守，有明確理由才能不照做。
- `May`：可以選用。

Good Example：

退回原因一定要寫，收據預設依日期排列，項目編號可自行決定要不要註記。

```markdown
## Rule 1：退回時必須寫出原因

Level：Must

## Rule 2：收據預設依日期排列，為了逐項核對可改依報銷單的項目順序排列

Level：Should

## Rule 3：可在收據上註記報銷單的項目編號

Level：May
```

Bad Example：

必填的退回原因標成 May，預設的排列方式標成 Must，選填的項目編號標成 Should。

```markdown
## Rule 1：退回時必須寫出原因

Level：May

## Rule 2：收據預設依日期排列，為了逐項核對可改依報銷單的項目順序排列

Level：Must

## Rule 3：可在收據上註記報銷單的項目編號

Level：Should
```
