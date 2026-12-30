# skill-flowchart-form 流程圖

由 `skill-flowchart-form` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start("開始")
    subgraph p1["Phase 1：產生流程圖"]
        s1-1["1-1 DELEGATE<br/>用 draw_flowchart.py 產生目標 Skill 的 references/flowchart.md"]:::DELEGATE
        s1-2["1-2 THINK<br/>若腳本回報 SOP 格式錯誤，或結果的 unmapped 含有漏畫的跳轉，向使用者說明要調整 SOP 的哪一步，不手動修改流程圖"]:::THINK
    end
    finish("結束")
    start --> s1-1
    s1-1 --> s1-2
    s1-2 --> finish
    classDef READ fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef THINK fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef WRITE fill:#D1FAE5,stroke:#059669,color:#022C22
    classDef DELEGATE fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```
