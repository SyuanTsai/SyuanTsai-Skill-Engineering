# skill-template-derive 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 定位步驟與範本"]
        s1["1-1 讀取目標 Skill 的 SKILL.md 與指定步驟已引用的範本"]:::step
        s2["1-2 根據步驟原文與使用者需求，分辨要固定的是檔案格式還是判斷標準"]:::step
        d1{"1-2 無法確定是哪一步或要固定什麼？"}:::decision
        s3["1-2 先向使用者釐清"]:::step
        d2{"1-3 需求包含判斷標準？"}:::decision
        c1[["1-3 交給 /skill-rule-derive 處理"]]:::tool
        d3{"1-3 只有判斷標準？"}:::decision
        s4["1-4 對照展開前後範例，優先沿用符合產出格式的範本，沒有合適的範本才在目標 Skill 的 templates/ 下另選檔名"]:::step
    end
    subgraph p2["Phase 2 -- 展開範本"]
        c2[["2-1 將指定步驟、產出檔案的格式與範本路徑交給 /skill-template-form，新增或修訂範本與填好的範例"]]:::tool
        d4{"2-2 步驟未引用範本與範例、未寫明複製後填寫，或仍重複格式細節？"}:::decision
        c3[["2-2 交給 /skill-sop 只修改指定步驟，保留原動作、對象與執行條件，改成在該步驟複製範本，並參考範例填寫"]]:::tool
    end
    subgraph p3["Phase 3 -- 檢查展開結果"]
        s5["3-1 從指定步驟循相對連結讀取範本與範例"]:::step
        s6["3-2 確認範本涵蓋要固定的格式、只在用到時載入，且未改變其他步驟的行為"]:::step
        d5{"3-2 有不符？"}:::decision
    end
    finish(["結束"])

    start --> s1
    s1 --> s2
    s2 --> d1
    d1 -->|"是"| s3
    d1 -->|"否"| d2
    s3 --> d2
    d2 -->|"是"| c1
    d2 -->|"否"| s4
    c1 --> d3
    d3 -->|"是"| finish
    d3 -->|"否"| s4
    s4 --> c2
    c2 --> d4
    d4 -->|"是"| c3
    d4 -->|"否"| s5
    c3 --> s5
    s5 --> s6
    s6 --> d5
    d5 -->|"是"| s2
    d5 -->|"否"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
