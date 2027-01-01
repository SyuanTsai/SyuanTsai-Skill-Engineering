# 命名規則

## Rule SEng-8：用來做 Skill 的 Skill 預設先寫對象，再寫動作

Level：Should

Authority：AI

用來做 Skill 的 Skill，名稱預設寫成 `skill-<對象>-<動作>`，`skill-sop` 除外。

- `form`：管格式怎麼寫
- `derive`：管從 SOP 的某一步拆出來
- `generate`：管從來源產生檔案

Good Example：

規範規則檔格式的 Skill，先寫對象 `rule`，再寫動作 `form`。

```markdown
name: skill-rule-form
```

Bad Example：

同樣是規範規則檔格式的 Skill，卻先寫動作 `form`，再寫對象 `rule`。

```markdown
name: skill-form-rule
```
