# skill-sop 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 編寫 SOP"]
        d1{"1-1 目標 Skill 已存在？"}:::decision
        s1["1-1 讀取其 SKILL.md 與連結的規則檔"]:::step
        s2["1-2 依階段規則與動詞規則，將目標 Skill 的流程整理成 Phase 與步驟"]:::step
        s3["1-3 依流程範本與流程範例，撰寫或修改目標 Skill 的 SOP"]:::step
    end
    subgraph p2["Phase 2 -- 檢查格式"]
        s4["2-1 重讀寫好的 SOP"]:::step
        s5["2-2 逐條對照範本與規則"]:::step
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
