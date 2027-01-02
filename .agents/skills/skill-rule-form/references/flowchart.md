# skill-rule-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：編寫規則"]
        d11{"1-1 目標 Skill 已有規則檔嗎？"}:::decision
        s11["1-1 讀取全部既有規則檔"]:::step
        s12["1-2 將內容整理成一條或多條規則，依強制程度決定各條的 Level"]:::step
        s13["1-3 依規定格式撰寫或修改規則檔"]:::step
    end
    subgraph p2["Phase 2：檢查格式"]
        s21["2-1 重讀寫好的規則檔"]:::step
        d22{"2-2 每條規則的格式與強制程度都符合要求嗎？"}:::decision
    end
    finish(["結束"])

    start --> d11
    d11 -->|"有"| s11
    d11 -->|"沒有"| s12
    s11 --> s12
    s12 --> s13
    s13 --> s21
    s21 --> d22
    d22 -->|"全部符合"| finish
    d22 -->|"有不符"| s12

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
