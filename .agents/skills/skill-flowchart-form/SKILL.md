---
name: skill-flowchart-form
description: 依 Skill 的 SOP 產生給人看的流程圖，放在該 Skill 的 references/。Skill 的 SOP 新增或修改完成後，或使用者想看某個 Skill 的流程圖時，使用此 Skill。
---

# SOP

## Phase 1 -- 產生流程圖

- 1-1. `DELEGATE` 在本 Skill 的資料夾用 `uv run --script scripts/draw_flowchart.py "<目標 Skill 資料夾的完整路徑>"` 產生目標 Skill 的 `references/flowchart.md`。若找不到 `uv`，停下並說明缺少 `uv`，取得使用者同意後才安裝。
- 1-2. `THINK` 若腳本回報 SOP 格式錯誤，或結果的 `unmapped` 含有漏畫的跳轉，向使用者說明要調整 SOP 的哪一步，不手動修改流程圖。
