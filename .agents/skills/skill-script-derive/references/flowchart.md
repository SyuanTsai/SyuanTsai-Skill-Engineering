# skill-script-derive 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：定位步驟與腳本"]
        s11["1-1 讀取 SKILL.md 與指定步驟已引用的腳本"]:::step
        s12["1-2 依委派邊界、步驟原文與需求區分腳本和 AI 的工作"]:::step
        d12{"1-2 腳本與 AI 的分工明確嗎？"}:::decision
        ask["1-2 向使用者釐清分工"]:::step
        d13{"1-3 有適合交給腳本的工作嗎？"}:::decision
        explain["1-3 向使用者說明原因"]:::step
        d14{"1-4 對照範例後，有職責與輸入輸出相符的腳本嗎？"}:::decision
        reuse["1-4 沿用相符的腳本"]:::step
        nameFile["1-4 在目標 Skill 的 scripts/ 下另選檔名"]:::step
    end
    subgraph p2["Phase 2：展開腳本"]
        c21[["2-1 交給 /skill-script-form 撰寫或修改腳本並實際執行"]]:::tool
        c22[["2-2 交給 /skill-sop 修改指定步驟來呼叫腳本，必要時將 AI 判斷拆成獨立步驟並重新編號"]]:::tool
    end
    subgraph p3["Phase 3：檢查展開結果"]
        s31["3-1 重讀指定步驟、它呼叫的腳本與共用該腳本的其他步驟"]:::step
        s32["3-2 核對腳本是否只做分派的工作、輸入與結果是否符合需求，以及 AI 判斷是否獨立成步"]:::step
        d32{"3-2 檢查都通過，且其他步驟的行為不變嗎？"}:::decision
    end
    finish(["結束"])

    start --> s11
    s11 --> s12
    s12 --> d12
    d12 -->|"明確"| d13
    d12 -->|"不明確"| ask
    ask -->|"釐清後"| d13
    d13 -->|"有"| d14
    d13 -->|"沒有"| explain
    explain --> finish
    d14 -->|"有"| reuse
    d14 -->|"沒有"| nameFile
    reuse --> c21
    nameFile --> c21
    c21 --> c22
    c22 --> s31
    s31 --> s32
    s32 --> d32
    d32 -->|"全部符合"| finish
    d32 -->|"有不符"| s12

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
