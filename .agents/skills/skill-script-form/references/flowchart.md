# skill-script-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 編寫腳本"]
        d1{"1-1 目標 Skill 已有腳本？"}:::decision
        s1["1-1 讀取與這次職責相關的腳本"]:::step
        s2["1-2 根據腳本要完成的工作，決定輸入與預期輸出"]:::step
        s3["1-3 依腳本檔格式，撰寫或修改腳本"]:::step
    end
    subgraph p2["Phase 2 -- 檢查腳本"]
        c1[["2-1 依腳本步驟格式，在目標 Skill 的資料夾傳入所需的測試參數執行腳本"]]:::tool
        s4["2-2 對照腳本檔格式與預期輸出，確認腳本格式與執行結果都符合"]:::step
        d2{"2-2 有不符？"}:::decision
    end
    finish(["結束"])

    start --> d1
    d1 -->|"是"| s1
    d1 -->|"否"| s2
    s1 --> s2
    s2 --> s3
    s3 --> c1
    c1 --> s4
    s4 --> d2
    d2 -->|"是"| s2
    d2 -->|"否"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
