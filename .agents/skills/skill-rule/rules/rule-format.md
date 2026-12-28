# 規則檔格式

## Rule S-RUL-1：每條規則依固定順序撰寫

Level：Must

每條規則都必須包含下列五個部分，並依序撰寫，不可缺少或調換：

1. 規則名稱，寫成 `## Rule {縮寫}-{編號}：{規則名稱}`
2. `Level`
3. 規則說明
4. `Good Example：`
5. `Bad Example：`

兩個範例的標籤都必須獨立一行，下面先寫一句範例說明，再放範例。

Good Example：

退回報銷單的規則依序寫齊五個部分。

````markdown
## Rule E-REV-1：退回時必須寫出原因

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
## Rule E-REV-1：退回時必須寫出原因

Level：Must

退回報銷單時，寫明哪個項目不符合哪項規定。

Good Example：

寫明餐費超過上限。

```markdown
餐費：退回，因為每人申請 350 元，超過 300 元的上限。
```
````

## Rule S-RUL-2：範例本體放進程式碼區塊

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

## Rule S-RUL-3：Level 只填值，不重複解釋意思

Level：Must

三個值的意思只定義在[強制程度](rule-level.md)。

Good Example：

節錄退回報銷單的規則，Level 只填 Must。

```markdown
## Rule E-REV-1：退回時必須寫出原因

Level：Must
```

Bad Example：

節錄退回報銷單的規則，Level 又解釋了 Must 的意思。

```markdown
## Rule E-REV-1：退回時必須寫出原因

Level：Must（一定要遵守）
```

## Rule S-RUL-4：規則編號由縮寫與編號組成

Level：Must

縮寫由 Skill 名稱第一個單字的字首，加上其餘各單字的前三碼組成；每段首字母大寫、其餘小寫，直接相連，例如 `skill-rule` 是 `SRul`。名稱有三個以上單字時，最後一個單字只取字首，前面加 `-`，例如 `skill-rule-derive` 是 `SRul-D`。不同 Skill 的縮寫不可重複。編號在整個 Skill 內從 1 開始，不同規則檔也不可重複。

Good Example：

每行依序是 Skill 名稱、縮寫與規則標題，兩個單字和三個單字的名稱各一例。

```text
expense-review    → ERev   → ## Rule ERev-1：退回時必須寫出原因
skill-rule-derive → SRul-D → ## Rule SRul-D-1：只展開指定的步驟
```

Bad Example：

第一行沒有縮寫，和其他 Skill 的 Rule 1 分不清楚；第二行的最後一個單字沒有只取字首。

```text
expense-review    → （無）  → ## Rule 1：退回時必須寫出原因
skill-rule-derive → SRulDer → ## Rule SRulDer-1：只展開指定的步驟
```
