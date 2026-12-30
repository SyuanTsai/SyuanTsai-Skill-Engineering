# 案例規則

## Rule SEva-F-1：提示詞寫成使用者平常會說的話

Level：Must

Authority：AI

不點名目標 Skill，也不透露它的做法或預期結果，否則測不出 AI 會不會自己載入。

Good Example：

只說要審核哪筆報銷。

```markdown
兩人午餐共 700 元，收據已附，幫我審核這筆報銷。
```

Bad Example：

同一筆報銷，卻點名要用的 Skill。

```markdown
兩人午餐共 700 元，收據已附，幫我用 expense-review 審核這筆報銷。
```

## Rule SEva-F-2：該用與不該用的情況都要有案例

Level：Must

Authority：Web｜https://agentskills.io/skill-creation/optimizing-descriptions

不該用的案例要挑相近、但該用別的方式處理的需求。毫不相關的需求測不出誤用。

Good Example：

兩個案例都提到報銷，第二個只要算出分攤金額。

```markdown
該用：兩人午餐共 700 元，幫我審核這筆報銷。
不該用：兩人午餐共 700 元，填報銷單時每人要填多少？
```

Bad Example：

第二個案例也要算分攤金額，卻和報銷無關。

```markdown
該用：兩人午餐共 700 元，幫我審核這筆報銷。
不該用：兩人合買遊戲共 700 元，每人要付多少？
```

## Rule SEva-F-3：執行前先寫下可以觀察的預期結果

Level：Must

Authority：AI

預期結果要能從回覆或檔案直接看出有沒有做到。只檢驗載入的案例不必寫。

Good Example：

執行前寫明要看到的審核決定和原因。

```markdown
預期：退回餐費，指出每人 350 元超過 300 元上限。
```

Bad Example：

同一筆餐費，只寫「正確」就無從核對。

```markdown
預期：正確審核餐費。
```

## Rule SEva-F-4：比較版本時只換 Skill

Level：Must

Authority：Web｜https://agentskills.io/skill-creation/evaluating-skills

舊版與新版各跑一次，案例、fixture、AI 和次數都相同。也可以用沒有目標 Skill 的 skills 資料夾當基準組。

Good Example：

兩版都用同一張報銷單。

```markdown
舊版：審核餐費，報銷單甲，Claude 跑 3 次。
新版：審核餐費，報銷單甲，Claude 跑 3 次。
```

Bad Example：

新版換了另一張報銷單。

```markdown
舊版：審核餐費，報銷單甲，Claude 跑 3 次。
新版：審核餐費，報銷單乙，Claude 跑 3 次。
```
