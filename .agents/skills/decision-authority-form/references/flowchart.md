# decision-authority-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 標記決策來源"]
        s1["1-1 依變更規則，判斷這次誰對該項目做了什麼"]:::step
        s2["1-2 對照轉換表與狀態表，決定該項目的代碼或處理方式"]:::step
        s3["1-3 依轉換結果更新該項目"]:::step
    end
    finish(["結束"])

    start --> s1
    s1 --> s2
    s2 --> s3
    s3 --> finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
