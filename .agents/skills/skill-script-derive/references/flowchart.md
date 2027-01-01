# skill-script-derive 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start("開始")
    subgraph p1["Phase 1：定位步驟與腳本"]
        s1-1["1-1 READ<br/>讀取目標 Skill 的 SKILL.md 與指定步驟已引用的腳本"]:::READ
        s1-2["1-2 THINK<br/>依腳本委派邊界、步驟原文與使用者需求，分辨哪些工作交給腳本，哪些留給 AI"]:::THINK
        s1-3["1-3 THINK<br/>確認是否有適合交給腳本的工作"]:::THINK
        s1-4["1-4 THINK<br/>對照展開前後範例，優先沿用職責與輸入輸出相符的腳本，沒有合適的腳本才在目標 Skill 的 scripts/ 下另選檔名"]:::THINK
    end
    subgraph p2["Phase 2：展開腳本"]
        s2-1["2-1 DELEGATE<br/>將腳本的職責、輸入、預期輸出與檔案路徑交給 /skill-script-form，撰寫或修改腳本並實際執行"]:::DELEGATE
        s2-2["2-2 DELEGATE<br/>交給 /skill-sop 依腳本委派邊界與腳本步驟格式，只修改指定步驟來呼叫腳本"]:::DELEGATE
    end
    subgraph p3["Phase 3：檢查展開結果"]
        s3-1["3-1 READ<br/>重讀修改後的指定步驟、該步驟呼叫的腳本，以及呼叫同一腳本的其他步驟"]:::READ
        s3-2["3-2 THINK<br/>確認腳本只執行分派的工作、步驟傳入的資料與執行結果符合需求，腳本與 AI 判斷沒有擠在同一步，且未改變其他步驟的行為"]:::THINK
    end
    finish("結束")
    start --> s1-1
    s1-1 --> s1-2
    s1-2 --> s1-3
    s1-3 -.->|"若沒有，向使用者說明原因"| finish
    s1-3 --> s1-4
    s1-4 --> s2-1
    s2-1 --> s2-2
    s2-2 --> s3-1
    s3-1 --> s3-2
    s3-2 -.->|"若有不符"| s1-2
    s3-2 --> finish
    classDef READ fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef THINK fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef WRITE fill:#D1FAE5,stroke:#059669,color:#022C22
    classDef DELEGATE fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```
