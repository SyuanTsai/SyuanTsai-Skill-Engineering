# skill-rule-derive 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 定位步驟與規則檔"]
        s1["1-1 讀取目標 Skill 的 SKILL.md 與指定步驟已引用的規則檔"]:::step
        s2["1-2 根據步驟原文與使用者需求，找出要展開的判斷標準"]:::step
        d1{"1-2 無法確定是哪一步或要把關什麼？"}:::decision
        s3["1-2 先向使用者釐清"]:::step
        s4["1-3 對照展開前後範例，優先沿用主題與適用範圍相符的規則檔，沒有合適的檔案才在目標 Skill 的 rules/ 下另選檔名"]:::step
    end
    subgraph p2["Phase 2 -- 展開規則"]
        c1[["2-1 將指定步驟、判斷標準與規則檔路徑交給 /skill-rule-form，新增或修訂規則，已有相同規則則不重複新增"]]:::tool
        d2{"2-2 缺少引用或步驟仍重複規則細節？"}:::decision
        c2[["2-2 交給 /skill-sop 只修改指定步驟，保留原動作、對象與執行條件，改在該步驟直接引用規則檔"]]:::tool
    end
    subgraph p3["Phase 3 -- 檢查展開結果"]
        s5["3-1 從修改後的指定步驟循相對連結讀取規則檔"]:::step
        s6["3-2 確認新規則涵蓋需求、只在用到時載入，且未改變其他步驟的行為"]:::step
        d3{"3-2 有不符？"}:::decision
    end
    finish(["結束"])

    start --> s1
    s1 --> s2
    s2 --> d1
    d1 -->|"是"| s3
    d1 -->|"否"| s4
    s3 --> s4
    s4 --> c1
    c1 --> d2
    d2 -->|"是"| c2
    d2 -->|"否"| s5
    c2 --> s5
    s5 --> s6
    s6 --> d3
    d3 -->|"是"| s2
    d3 -->|"否"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
