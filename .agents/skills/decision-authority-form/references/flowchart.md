# decision-authority-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start("開始")
    subgraph p1["Phase 1：標記決策來源"]
        s1-1["1-1 THINK<br/>依變更規則，判斷這次誰對該項目做了什麼"]:::THINK
        s1-2["1-2 THINK<br/>對照轉換表與狀態表，決定該項目的代碼或處理方式"]:::THINK
        s1-3["1-3 WRITE<br/>依轉換結果更新該項目"]:::WRITE
    end
    finish("結束")
    start --> s1-1
    s1-1 --> s1-2
    s1-2 --> s1-3
    s1-3 --> finish
    classDef READ fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef THINK fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef WRITE fill:#D1FAE5,stroke:#059669,color:#022C22
    classDef DELEGATE fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```
