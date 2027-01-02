# {Skill 名稱} 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["{照抄原階段標題}"]
        s1["{照抄原編號與動作原文}"]:::step
        d1{"{照抄原編號與條件原文}？"}:::decision
        c1[["{照抄原編號與交辦動作原文}"]]:::tool
    end
    {依原文增減以上格子與分組}
    finish(["結束"])

    {依起點順序逐行連線，判斷先標「是」再標「否」}

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

{逐項列出，沒有時寫「無」}
