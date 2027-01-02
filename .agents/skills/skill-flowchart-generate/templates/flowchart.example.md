# expense-review 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：審核"]
        s1["1-1 讀取報銷單"]:::step
        c1[["1-2 用 sum_expenses.py 加總"]]:::tool
        d1{"1-3 金額是否超過上限？"}:::decision
        s2["1-4 請申請人修正報銷單"]:::step
    end
    subgraph p2["Phase 2：通知"]
        s3["2-1 通知申請人審核通過"]:::step
    end
    finish(["結束"])

    start --> s1
    s1 --> c1
    c1 --> d1
    d1 -->|"超過"| s2
    s2 -->|"收到修正版"| s1
    d1 -->|"未超過"| s3
    s3 --> finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
