# skill-flowchart-generate 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 讀懂流程"]
        s1["1-1 讀取目標 Skill 的 SKILL.md"]:::step
        s2["1-2 依流程解析規則，找出主流程的步驟、判斷、跳轉與結束"]:::step
    end
    subgraph p2["Phase 2 -- 畫出流程圖"]
        d1{"2-1 目標 Skill 的 references/flowchart.md 已存在？"}:::decision
        s3["2-1 讀取它"]:::step
        d2{"2-1 不是由本 Skill 產生？"}:::decision
        s4["2-1 先取得使用者同意"]:::step
        d3{"2-1 使用者不同意？"}:::decision
        s5["2-2 複製流程圖範本，參考填好的範例，依用字與畫法規則填寫，存成目標 Skill 的 references/flowchart.md"]:::step
        c1[["2-3 在本 Skill 的資料夾用 scripts/check_flowchart.py 檢查流程圖"]]:::tool
        d4{"2-4 腳本回報錯誤？"}:::decision
    end
    subgraph p3["Phase 3 -- 對照原文"]
        s6["3-1 重讀流程圖與目標 Skill 的流程原文"]:::step
        s7["3-2 從原文的主流程逐步對到圖上，再從圖上逐格對回原文，確認沒有漏畫、多畫或接錯，並核對用字符合用字與畫法規則"]:::step
        d5{"3-2 有不符？"}:::decision
    end
    finish(["結束"])

    start --> s1
    s1 --> s2
    s2 --> d1
    d1 -->|"是"| s3
    d1 -->|"否"| s5
    s3 --> d2
    d2 -->|"是"| s4
    d2 -->|"否"| s5
    s4 --> d3
    d3 -->|"是"| finish
    d3 -->|"否"| s5
    s5 --> c1
    c1 --> d4
    d4 -->|"是"| s5
    d4 -->|"否"| s6
    s6 --> s7
    s7 --> d5
    d5 -->|"是"| s5
    d5 -->|"否"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
