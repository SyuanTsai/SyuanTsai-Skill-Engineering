# 強制程度

## Rule SRul-F-RL-1：`Must` 用於一定要遵守的規則

Level：Must

不照做就是違反規則。

Good Example：

節錄退回原因規則，必填的原因標成 Must。

```markdown
## Rule ERev-RR-1：退回時必須寫出原因

Level：Must
```

Bad Example：

節錄退回原因規則，必填的原因卻標成 May。

```markdown
## Rule ERev-RR-1：退回時必須寫出原因

Level：May
```

## Rule SRul-F-RL-2：`Should` 用於預設遵守，有明確理由才能不照做的規則

Level：Must

不照做時，要說明理由。

Good Example：

節錄收據排列規則，預設的排法標成 Should。

```markdown
## Rule ERev-RE-1：收據預設依日期排列

Level：Should

為了逐項核對，可改依報銷單的項目順序排列。
```

Bad Example：

節錄收據排列規則，預設的排法卻標成 Must。

```markdown
## Rule ERev-RE-1：收據預設依日期排列

Level：Must

為了逐項核對，可改依報銷單的項目順序排列。
```

## Rule SRul-F-RL-3：`May` 用於可以選用的規則

Level：Must

沒有採用也不算違反規則。

Good Example：

節錄收據註記規則，選填的項目編號標成 May。

```markdown
## Rule ERev-RE-2：可在收據上註記報銷單的項目編號

Level：May
```

Bad Example：

節錄收據註記規則，選填的項目編號卻標成 Should。

```markdown
## Rule ERev-RE-2：可在收據上註記報銷單的項目編號

Level：Should
```
