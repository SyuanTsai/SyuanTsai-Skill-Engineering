# 命名規則

## Rule SEng-SN-1：用來做 Skill 的 Skill 預設先寫對象，再寫動作

Level：Should

Authority：AI+One

用來做 Skill 的 Skill，名稱預設寫成 `skill-<對象>-<動作>`。

- `form`：管格式怎麼寫
- `derive`：管從 SOP 的某一步拆出來
- `generate`：管從來源產生檔案

若 Skill 處理的是 SOP 本身或整個 Skill，而不是依 SOP 做出來的檔案（例如規則、範本、腳本、流程圖），省略動作，寫成 `skill-<對象>`。例如 `skill-sop` 處理 SOP 本身，`skill-engineering` 處理整個 Skill。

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
