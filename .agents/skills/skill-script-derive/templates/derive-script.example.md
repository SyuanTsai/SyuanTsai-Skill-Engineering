# 展開前後範例：報銷審核

## 在指定步驟呼叫腳本

使用者要求：「把 `expense-review` 第 1-3 步加總各類別報銷金額的工作交給腳本。」

### Before

```markdown
- 1-2. `THINK` 依[報銷規則](rules/expense.md)，判斷每個項目通過或退回。
- 1-3. `THINK` 若所有項目都通過，按報銷單 CSV 的 `category` 欄分組，加總各類別的 `amount` 欄金額。
```

### After

```markdown
- 1-2. `THINK` 依[報銷規則](rules/expense.md)，判斷每個項目通過或退回。
- 1-3. `DELEGATE` 若所有項目都通過，在本 Skill 的資料夾用 `uv run --script scripts/sum_expenses.py "<報銷單 CSV 的完整路徑>"` 加總報銷單各類別的金額。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
```

[/skill-script-form](../../skill-script-form/SKILL.md) 將加總各類別金額的腳本寫入 `scripts/sum_expenses.py`。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///

import csv
import sys
from collections import defaultdict
from decimal import Decimal

sys.stdout.reconfigure(encoding="utf-8")
totals = defaultdict(Decimal)
with open(sys.argv[1], encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        totals[row["category"]] += Decimal(row["amount"])

for category, total in totals.items():
    print(f"{category}：{total}")
```

[/skill-sop](../../skill-sop/SKILL.md) 只修改 1-3。1-2 仍依報銷規則逐項判斷，所有項目都通過才執行腳本。
