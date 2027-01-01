# skill-script-form 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start("開始")
    subgraph p1["Phase 1：編寫腳本"]
        s1-1["1-1 READ<br/>若目標 Skill 已有腳本，讀取與這次職責相關的腳本"]:::READ
        s1-2["1-2 THINK<br/>根據腳本要完成的工作，決定輸入與預期輸出"]:::THINK
        s1-3["1-3 WRITE<br/>依腳本檔格式，撰寫或修改腳本"]:::WRITE
    end
    subgraph p2["Phase 2：檢查腳本"]
        s2-1["2-1 DELEGATE<br/>依腳本步驟格式，在目標 Skill 的資料夾傳入所需的測試參數執行腳本，例如 uv run --script scripts/{檔名}.py #34;#60;測試資料的完整路徑#62;#34;"]:::DELEGATE
        s2-2["2-2 THINK<br/>對照腳本檔格式與預期輸出，確認腳本格式與執行結果都符合"]:::THINK
    end
    finish("結束")
    start --> s1-1
    s1-1 --> s1-2
    s1-2 --> s1-3
    s1-3 --> s2-1
    s2-1 --> s2-2
    s2-2 -.->|"若有不符"| s1-2
    s2-2 --> finish
    classDef READ fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef THINK fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef WRITE fill:#D1FAE5,stroke:#059669,color:#022C22
    classDef DELEGATE fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```
