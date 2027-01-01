# skill-template-derive 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start("開始")
    subgraph p1["Phase 1：定位步驟與範本"]
        s1-1["1-1 READ<br/>讀取目標 Skill 的 SKILL.md 與指定步驟已引用的範本"]:::READ
        s1-2["1-2 THINK<br/>根據步驟原文與使用者需求，分辨要固定的是檔案格式還是判斷標準；若無法確定是哪一步或要固定什麼，先向使用者釐清"]:::THINK
        s1-3["1-3 DELEGATE<br/>若需求包含判斷標準，交給 /skill-rule-derive 處理"]:::DELEGATE
        s1-4["1-4 THINK<br/>對照展開前後範例，優先沿用符合產出格式的範本，沒有合適的範本才在目標 Skill 的 templates/ 下另選檔名"]:::THINK
    end
    subgraph p2["Phase 2：展開範本"]
        s2-1["2-1 DELEGATE<br/>將指定步驟、產出檔案的格式與範本路徑交給 /skill-template-form，新增或修訂範本與填好的範例"]:::DELEGATE
        s2-2["2-2 DELEGATE<br/>若步驟未引用範本與範例、未寫明複製後填寫，或仍重複格式細節，交給 /skill-sop 只修改指定步驟，保留原動作、對象與執行條件，改成在該步驟複製範本，並參考範例填寫"]:::DELEGATE
    end
    subgraph p3["Phase 3：檢查展開結果"]
        s3-1["3-1 READ<br/>從指定步驟循相對連結讀取範本與範例"]:::READ
        s3-2["3-2 THINK<br/>確認範本涵蓋要固定的格式、只在用到時載入，且未改變其他步驟的行為"]:::THINK
    end
    finish("結束")
    start --> s1-1
    s1-1 --> s1-2
    s1-2 --> s1-3
    s1-3 -.->|"若只有判斷標準"| finish
    s1-3 --> s1-4
    s1-4 --> s2-1
    s2-1 --> s2-2
    s2-2 --> s3-1
    s3-1 --> s3-2
    s3-2 -.->|"若有不符"| s1-2
    s3-2 --> finish
    classDef READ fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef THINK fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef WRITE fill:#D1FAE5,stroke:#059669,color:#022C22
    classDef DELEGATE fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```
