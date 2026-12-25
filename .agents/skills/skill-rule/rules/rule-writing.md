# 撰寫規則

## Rule 1：一條 Rule 只講一個主題

Level：Must

同一主題的相關要求放在同一條，不同主題才拆開。

Good Example：

餐費上限與退回原因分成兩條 Rule。

```markdown
## Rule 1：餐費每人上限 300 元

Level：Must

## Rule 2：退回時必須寫出原因

Level：Must
```

Bad Example：

餐費上限與退回原因寫在同一條 Rule。

```markdown
## Rule 1：餐費每人上限 300 元，退回時必須寫出原因

Level：Must
```

## Rule 2：Good Example 與 Bad Example 使用同一個情境，只差在要示範的那一點

Level：Must

示範餐費超過上限時該怎麼判斷，兩個範例就只改審核結果。

Good Example：

申請金額相同，只改了審核結果。

````markdown
## Rule 1：餐費每人上限 300 元

Level：Must

Good Example：

```markdown
一人申請餐費 350 元，退回。
```

Bad Example：

```markdown
一人申請餐費 350 元，通過。
```
````

Bad Example：

除了審核結果，連申請金額也改了。

````markdown
## Rule 1：餐費每人上限 300 元

Level：Must

Good Example：

```markdown
一人申請餐費 350 元，退回。
```

Bad Example：

```markdown
一人申請餐費 400 元，通過。
```
````
