# decision-authority-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：標記決策來源"]
        s1["1-1 判斷誰對項目做了什麼"]:::step
        s2["1-2 對照轉換表與狀態表，決定代碼或處理方式"]:::step
        d1{"1-3 依轉換結果如何處理項目？"}:::decision
        s3["1-3 複製對應的規則或通用項目範本，參照範例填寫"]:::step
        s4["1-3 只在範本指定位置更新 Authority"]:::step
        s5["1-3 刪除遭否決的項目"]:::step
        s6["1-3 保留原 Authority，列出查證差異"]:::step
    end
    finish(["結束"])

    start --> s1
    s1 --> s2
    s2 --> d1
    d1 -->|"新增項目"| s3
    d1 -->|"既有項目需更新代碼"| s4
    d1 -->|"使用者否決"| s5
    d1 -->|"只要求查證且文件與說法不同"| s6
    d1 -->|"其餘維持不變的情況"| finish
    s3 --> finish
    s4 --> finish
    s5 --> finish
    s6 --> finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
