# skill-script-derive 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 定位步驟與腳本"]
        s1["1-1 讀取目標 Skill 的 SKILL.md 與指定步驟已引用的腳本"]:::step
        s2["1-2 依腳本委派邊界、步驟原文與使用者需求，分辨哪些工作交給腳本，哪些留給 AI"]:::step
        d1{"1-2 無法確定？"}:::decision
        s3["1-2 先向使用者釐清"]:::step
        s4["1-3 確認是否有適合交給腳本的工作"]:::step
        d2{"1-3 沒有？"}:::decision
        s5["1-3 向使用者說明原因"]:::step
        s6["1-4 對照展開前後範例，優先沿用職責與輸入輸出相符的腳本，沒有合適的腳本才在目標 Skill 的 scripts/ 下另選檔名"]:::step
    end
    subgraph p2["Phase 2 -- 展開腳本"]
        c1[["2-1 將腳本的職責、輸入、預期輸出與檔案路徑交給 /skill-script-form，撰寫或修改腳本並實際執行"]]:::tool
        c2[["2-2 交給 /skill-sop 依腳本委派邊界與腳本步驟格式，只修改指定步驟來呼叫腳本"]]:::tool
    end
    subgraph p3["Phase 3 -- 檢查展開結果"]
        s7["3-1 重讀修改後的指定步驟、該步驟呼叫的腳本，以及呼叫同一腳本的其他步驟"]:::step
        s8["3-2 確認腳本只執行分派的工作、步驟傳入的資料與執行結果符合需求，腳本與 AI 判斷沒有擠在同一步，且未改變其他步驟的行為"]:::step
        d3{"3-2 有不符？"}:::decision
    end
    finish(["結束"])

    start --> s1
    s1 --> s2
    s2 --> d1
    d1 -->|"是"| s3
    d1 -->|"否"| s4
    s3 --> s4
    s4 --> d2
    d2 -->|"是"| s5
    d2 -->|"否"| s6
    s5 --> finish
    s6 --> c1
    c1 --> c2
    c2 --> s7
    s7 --> s8
    s8 --> d3
    d3 -->|"是"| s2
    d3 -->|"否"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
