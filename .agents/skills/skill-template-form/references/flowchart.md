# skill-template-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 編寫範本"]
        d1{"1-1 目標 Skill 已有範本？"}:::decision
        s1["1-1 讀取與這次產出檔案相關的範本"]:::step
        s2["1-2 根據產出檔案的格式，分出哪些內容固定、哪些會隨每次執行而變動"]:::step
        s3["1-3 依範本檔格式，撰寫或修改範本檔與填好的範例"]:::step
    end
    subgraph p2["Phase 2 -- 檢查格式"]
        s4["2-1 重讀寫好的範本檔與填好的範例"]:::step
        s5["2-2 逐條對照範本檔格式，確認填入變動內容後就是要產出的檔案"]:::step
        d2{"2-2 有不符？"}:::decision
    end
    finish(["結束"])

    start --> d1
    d1 -->|"是"| s1
    d1 -->|"否"| s2
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s4 --> s5
    s5 --> d2
    d2 -->|"是"| s2
    d2 -->|"否"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
