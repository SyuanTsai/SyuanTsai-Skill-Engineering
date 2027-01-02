# skill-script-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：編寫腳本"]
        d1{"1-1 目標 Skill 已有腳本嗎？"}:::decision
        s1["1-1 讀取與這次工作相關的腳本"]:::step
        s2["1-2 依腳本要完成的工作決定輸入與預期輸出"]:::step
        s3["1-3 依腳本檔格式撰寫或修改腳本"]:::step
    end
    subgraph p2["Phase 2：檢查腳本"]
        c1[["2-1 在目標 Skill 資料夾傳入測試參數執行腳本"]]:::tool
        d2{"2-2 腳本格式符合規範，且執行結果符合預期嗎？"}:::decision
    end
    finish(["結束"])

    start --> d1
    d1 -->|"有"| s1
    d1 -->|"沒有"| s2
    s1 --> s2
    s2 --> s3
    s3 --> c1
    c1 --> d2
    d2 -->|"都符合"| finish
    d2 -->|"有不符"| s2

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
