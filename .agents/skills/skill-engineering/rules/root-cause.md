# 根因規則

## Rule SEng-RC-1：先重演使用者遇到的情況，再判斷根因

Level：Must

依使用者當時的資料和條件重走 SOP，逐步追查引用的規則、範本、腳本與下游 Skill。找出結果第一次偏離預期的地方後，才能判斷原因。

Good Example：

用原報銷單重走到 1-2，確認是哪條規則讓餐費通過。

```markdown
重演：1-1 從原報銷單讀到每人 350 元，1-2 依 `rules/expense.md` 的 500 元上限判為通過，從這一步開始偏離預期。
根因：`expense-review` 的 ERev-EX-1 把每人上限誤寫成 500 元，讓超過 300 元的餐費通過。
```

Bad Example：

只看通過的結果，沒重演就認定是上限寫錯。

```markdown
重演：未重演，只知道每人 350 元的餐費通過了。
根因：`expense-review` 的 ERev-EX-1 把每人上限誤寫成 500 元，讓超過 300 元的餐費通過。
```

## Rule SEng-RC-2：指出哪個 Skill 的哪個部位造成落差，並說明原因

Level：Must

寫出 Skill 名稱，定位到出錯的步驟、規則、範本或腳本，說明該處的做法如何導致實際結果偏離預期。

Good Example：

指出餐費上限規則，並說明錯誤的上限如何影響判斷。

```markdown
根因：`expense-review` 的 `rules/expense.md` 中，ERev-EX-1 把每人上限從 300 元誤寫成 500 元，讓每人 350 元的餐費通過。
```

Bad Example：

只指出餐費上限規則，沒說明它如何影響判斷。

```markdown
根因：`expense-review` 的 `rules/expense.md` 中，ERev-EX-1 有誤。
```
