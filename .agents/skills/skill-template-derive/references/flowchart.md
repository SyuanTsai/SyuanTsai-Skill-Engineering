# skill-template-derive 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：定位步驟與範本"]
        s1["1-1 讀取目標 Skill 的 SKILL.md 與指定步驟已引用的範本"]:::step
        d1{"1-2 指定步驟與要固定的內容都明確嗎？"}:::decision
        s2["1-2 請使用者釐清步驟或需求"]:::step
        d2{"1-2 對照步驟原文與需求，要固定什麼？"}:::decision
        c1[["1-3 將判斷標準交給 skill-rule-derive 處理"]]:::tool
        d3{"1-3 還要固定檔案格式嗎？"}:::decision
        d4{"1-4 對照展開前後範例，是否有符合產出格式的範本？"}:::decision
        s3["1-4 沿用合適的範本"]:::step
        s4["1-4 在目標 Skill 的 templates/ 下另選檔名"]:::step
    end
    subgraph p2["Phase 2：展開範本"]
        c2[["2-1 將步驟、檔案格式與範本路徑交給 skill-template-form<br/>新增或修訂範本與填好的範例"]]:::tool
        d5{"2-2 指定步驟是否已引用範本與範例、<br/>寫明複製後填寫，且未重複格式細節？"}:::decision
        c3[["2-2 交給 skill-sop 只修改指定步驟，<br/>寫明複製範本並參考範例填寫"]]:::tool
    end
    subgraph p3["Phase 3：檢查展開結果"]
        s5["3-1 從指定步驟循相對連結讀取範本與範例"]:::step
        d6{"3-2 範本是否涵蓋所需格式、只在用到時載入，<br/>且未改變其他步驟的行為？"}:::decision
    end
    finish(["結束"])

    start --> s1
    s1 --> d1
    d1 -->|"都明確"| d2
    d1 -->|"有疑問"| s2
    s2 -->|"釐清後"| d2
    d2 -->|"只有檔案格式"| d4
    d2 -->|"包含判斷標準"| c1
    c1 --> d3
    d3 -->|"只有判斷標準"| finish
    d3 -->|"也要固定檔案格式"| d4
    d4 -->|"有"| s3
    d4 -->|"沒有"| s4
    s3 --> c2
    s4 --> c2
    c2 --> d5
    d5 -->|"都符合"| s5
    d5 -->|"有不符"| c3
    c3 --> s5
    s5 --> d6
    d6 -->|"都符合"| finish
    d6 -->|"有不符"| d1

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
