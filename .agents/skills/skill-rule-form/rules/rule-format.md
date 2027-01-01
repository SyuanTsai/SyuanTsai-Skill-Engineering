# 規則檔格式

## Rule SRul-F-RF-1：每條規則依固定順序撰寫

Level：Must

每條規則都必須包含下列五個部分，並依序撰寫，不可缺少或調換：

1. 規則名稱，寫成 `## Rule {Skill 縮寫}-{檔案代號}-{數字}：{規則名稱}`
2. `Level`
3. 規則說明
4. `Good Example：`
5. `Bad Example：`

兩個範例的標籤都必須獨立一行，下面先寫一句範例說明，再放範例。

Good Example：

退回報銷單的規則依序寫齊五個部分。

````markdown
## Rule ERev-RR-1：退回時必須寫出原因

Level：Must

退回報銷單時，寫明哪個項目不符合哪項規定。

Good Example：

寫明餐費超過上限。

```markdown
餐費：退回，因為每人申請 350 元，超過 300 元的上限。
```

Bad Example：

只寫退回，沒寫原因。

```markdown
餐費：退回。
```
````

Bad Example：

退回報銷單的規則少了 Bad Example 區塊。

````markdown
## Rule ERev-RR-1：退回時必須寫出原因

Level：Must

退回報銷單時，寫明哪個項目不符合哪項規定。

Good Example：

寫明餐費超過上限。

```markdown
餐費：退回，因為每人申請 350 元，超過 300 元的上限。
```
````

## Rule SRul-F-RF-2：範例本體放進程式碼區塊

Level：Must

範例裡還有程式碼區塊時，外層用四個反引號。

Good Example：

節錄退回報銷單的規則，審核結果放在程式碼區塊裡。

````markdown
Good Example：

寫明餐費超過上限。

```markdown
餐費：退回，因為每人申請 350 元，超過 300 元的上限。
```
````

Bad Example：

節錄退回報銷單的規則，審核結果沒放在程式碼區塊裡。

````markdown
Good Example：

寫明餐費超過上限。

餐費：退回，因為每人申請 350 元，超過 300 元的上限。
````

## Rule SRul-F-RF-3：Level 只填值，不重複解釋意思

Level：Must

三個值的意思只定義在[強制程度](rule-level.md)。

Good Example：

節錄退回報銷單的規則，Level 只填 Must。

```markdown
## Rule ERev-RR-1：退回時必須寫出原因

Level：Must
```

Bad Example：

節錄退回報銷單的規則，Level 又解釋了 Must 的意思。

```markdown
## Rule ERev-RR-1：退回時必須寫出原因

Level：Must（一定要遵守）
```

## Rule SRul-F-RF-4：規則編號由 Skill 縮寫、檔案代號與數字組成

Level：Must

編號寫成「Skill 縮寫-檔案代號-數字」。

Skill 縮寫取自 Skill 名稱，不同 Skill 不可重複：

- **兩個單字**：第一個取 1 個字母，第二個取 3 個字母。`expense-review` 是 `ERev`。
- **三個單字以上**：第一個取 1 個字母，中間各取 3 個字母，最後一個取 1 個字母並在前面加 `-`。`skill-rule-derive` 是 `SRul-D`。

檔案代號取自規則檔名稱，一律大寫，只有一個規則檔時也要寫：

- **一個單字**：取前 2 個字母。`phases.md` 是 `PH`。
- **兩個單字以上**：每個單字取 1 個字母。`authority-state.md` 是 `AS`。
- **同一個 Skill 內代號重複**：新檔案的最後一個單字多取 1 個字母，直到不重複。已有 `AS` 時，`authority-scope.md` 是 `ASC`。

數字在每個規則檔內從 1 開始並保持連續。增刪或搬移規則、更改規則檔名稱後，更新受影響的編號與引用。

Good Example：

`expense-review` 的 `rules/meal-limit.md` 第 1 條規則，從編號就看得出在哪個檔案。

```markdown
## Rule ERev-ML-1：餐費每人上限 300 元
```

Bad Example：

同一條規則，編號沒有檔案代號，看不出在哪個檔案。

```markdown
## Rule ERev-1：餐費每人上限 300 元
```
