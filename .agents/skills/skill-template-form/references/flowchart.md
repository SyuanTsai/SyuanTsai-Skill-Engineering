# skill-template-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start("開始")
    subgraph p1["Phase 1：編寫範本"]
        s1-1["1-1 READ<br/>若目標 Skill 已有範本，讀取與這次產出檔案相關的範本"]:::READ
        s1-2["1-2 THINK<br/>根據產出檔案的格式，分出哪些內容固定、哪些會隨每次執行而變動"]:::THINK
        s1-3["1-3 WRITE<br/>依範本檔格式，撰寫或修改範本檔與填好的範例"]:::WRITE
    end
    subgraph p2["Phase 2：檢查格式"]
        s2-1["2-1 READ<br/>重讀寫好的範本檔與填好的範例"]:::READ
        s2-2["2-2 THINK<br/>逐條對照範本檔格式，確認填入變動內容後就是要產出的檔案"]:::THINK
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
