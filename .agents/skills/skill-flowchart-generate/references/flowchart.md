# skill-flowchart-generate 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：讀懂流程"]
        s1["1-1 讀取目標 Skill 的 SKILL.md"]:::step
        d1{"1-1 是否由引用檔案說明整段流程？"}:::decision
        s2["1-1 讀取該引用檔案"]:::step
        s3["1-2 依解析規則找出步驟、判斷、跳轉與結束點"]:::step
    end
    subgraph p2["Phase 2：畫出流程圖"]
        d2{"2-1 references/flowchart.md 是否已存在？"}:::decision
        s4["2-1 讀取既有流程圖"]:::step
        d3{"2-1 既有圖是否由本 Skill 產生？"}:::decision
        d6{"2-1 使用者是否同意覆寫？"}:::decision
        s6["2-2 複製範本並參照範例填寫，存到預設或指定位置"]:::step
        c1[["2-3 用 uv 執行 check_flowchart.py 檢查流程圖"]]:::tool
        d4{"2-4 腳本是否回報錯誤？"}:::decision
    end
    subgraph p3["Phase 3：對照原文"]
        s7["3-1 重讀流程圖與目標 Skill 的流程原文"]:::step
        s8["3-2 從原文逐步核對圖，再逐格對回原文"]:::step
        d5{"3-2 是否有漏畫、多畫或接錯？"}:::decision
    end
    finish(["結束"])

    start --> s1
    s1 --> d1
    d1 -->|"是"| s2
    d1 -->|"否"| s3
    s2 --> s3
    s3 --> d2
    d2 -->|"已存在"| s4
    d2 -->|"不存在"| s6
    s4 --> d3
    d3 -->|"是"| s6
    d3 -->|"否"| d6
    d6 -->|"同意"| s6
    d6 -->|"不同意"| finish
    s6 --> c1
    c1 --> d4
    d4 -->|"有，依錯誤訊息修正"| s6
    d4 -->|"沒有"| s7
    s7 --> s8
    s8 --> d5
    d5 -->|"有，回去修圖"| s6
    d5 -->|"沒有"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
