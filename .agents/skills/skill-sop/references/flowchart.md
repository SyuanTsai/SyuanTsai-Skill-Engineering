# skill-sop 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start("開始")
    subgraph p1["Phase 1：編寫 SOP"]
        s1-1["1-1 READ<br/>若目標 Skill 已存在，讀取其 SKILL.md 與連結的規則檔"]:::READ
        s1-2["1-2 THINK<br/>依階段規則與動詞規則，將目標 Skill 的流程整理成 Phase 與步驟"]:::THINK
        s1-3["1-3 WRITE<br/>依流程範本與流程範例，撰寫或修改目標 Skill 的 SOP"]:::WRITE
    end
    subgraph p2["Phase 2：檢查格式"]
        s2-1["2-1 READ<br/>重讀寫好的 SOP"]:::READ
        s2-2["2-2 THINK<br/>逐條對照範本與規則"]:::THINK
    end
    finish("結束")
    start --> s1-1
    s1-1 --> s1-2
    s1-2 --> s1-3
    s1-3 --> s2-1
    s2-1 --> s2-2
    s2-2 -.->|"若有不符"| s1-2
    s2-2 --> finish
    classDef READ fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef THINK fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef WRITE fill:#D1FAE5,stroke:#059669,color:#022C22
    classDef DELEGATE fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```
