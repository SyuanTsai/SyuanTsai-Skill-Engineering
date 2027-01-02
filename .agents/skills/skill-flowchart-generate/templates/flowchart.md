# {Skill 名稱} 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    {原編號與動作原文、條件原文加「？」；一般框 s1、雙框 c1、判斷 d1、原階段標題 subgraph p1 各自依序編號}
    finish(["結束"])

    {依起點順序逐行連線，判斷先標「是」再標「否」，具名分支照抄情況名稱}

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

{逐項列出，沒有時寫「無」}
