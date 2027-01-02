# skill-rule-derive 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：定位步驟與規則檔"]
        s11["1-1 讀取 SKILL.md 與指定步驟已引用的規則檔"]:::step
        s12["1-2 依步驟原文與需求找出判斷標準"]:::step
        d12{"1-2 指定步驟與判斷標準都明確嗎？"}:::decision
        ask["1-2 向使用者釐清步驟或判斷標準"]:::step
        d13{"1-3 對照範例後，有主題與適用範圍相符的規則檔嗎？"}:::decision
        reuse["1-3 沿用相符的規則檔"]:::step
        nameFile["1-3 在目標 Skill 的 rules/ 下另選檔名"]:::step
    end
    subgraph p2["Phase 2：展開規則"]
        c21[["2-1 交給 /skill-rule-form 新增或修訂規則，避免重複新增"]]:::tool
        d22{"2-2 指定步驟缺少引用或仍重複規則細節嗎？"}:::decision
        c22[["2-2 交給 /skill-sop 只修改指定步驟，直接引用規則檔"]]:::tool
    end
    subgraph p3["Phase 3：檢查展開結果"]
        s31["3-1 從指定步驟循相對連結讀取規則檔"]:::step
        d32{"3-2 規則涵蓋需求、只在用到時載入，且其他步驟行為不變嗎？"}:::decision
    end
    finish(["結束"])

    start --> s11
    s11 --> s12
    s12 --> d12
    d12 -->|"都明確"| d13
    d12 -->|"有疑問"| ask
    ask -->|"釐清後"| d13
    d13 -->|"有"| reuse
    d13 -->|"沒有"| nameFile
    reuse --> c21
    nameFile --> c21
    c21 --> d22
    d22 -->|"是"| c22
    d22 -->|"否"| s31
    c22 --> s31
    s31 --> d32
    d32 -->|"全部符合"| finish
    d32 -->|"有不符"| s12

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
