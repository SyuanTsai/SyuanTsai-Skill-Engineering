# {Skill 名稱} 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    {依原文列出步驟、判斷與呼叫，有分階段時用 subgraph 分組}
    finish(["結束"])

    {逐行連線，判斷的每條出線都標明條件}

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

{逐項列出，沒有時寫「無」}
