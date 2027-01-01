# skill-engineering 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生，請勿手動修改。每格只顯示步驟的第一句，虛線是有條件的跳轉或結束，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start("開始")
    subgraph p1["Phase 1：確認需求與範圍"]
        s1-1["1-1 THINK<br/>判斷使用者要建立、優化還是刪除 Skill；若無法確定目標 Skill 或想要的結果，先向使用者釐清"]:::THINK
        s1-2["1-2 DELEGATE<br/>若目標 Skill 已存在，用 find_references.py 找出它與其他 Skill 的引用關係"]:::DELEGATE
        s1-3["1-3 DELEGATE<br/>若要優化既有 Skill，用 prepare_directories.py 找出與目錄表的差異"]:::DELEGATE
        s1-4["1-4 READ<br/>若目標 Skill 已存在，讀取其 SKILL.md、它引用的檔案、其他 Skill 中引用它的檔案，以及引用掃描結果中 unscanned_files 列出的檔案"]:::READ
    end
    subgraph p2["Phase 2：找出根因"]
        s2-1["2-1 THINK<br/>若要優化既有 Skill，依根因規則與使用者遇到的情況或想改善的地方，找出根因"]:::THINK
        s2-2["2-2 WRITE<br/>複製根因報告範本的內容，並參考填好的範例填寫，在對話中交給使用者"]:::WRITE
        s2-3["2-3 READ<br/>取得使用者對根因的確認，確認前不進入 Phase 3"]:::READ
    end
    subgraph p3["Phase 3：提出方案"]
        s3-1["3-1 THINK<br/>若目標 Skill 已存在，依改動範圍規則，決定要改動的範圍"]:::THINK
        s3-2["3-2 DELEGATE<br/>若需要新增或調整流程，將需求、根因與改動範圍交給 /skill-sop，只在對話中擬出並檢查 SOP 草稿，不寫入檔案；若流程不變，沿用現有 SOP"]:::DELEGATE
        s3-3["3-3 THINK<br/>依展開規則，逐步判斷 SOP 的哪些步驟要展開或修訂"]:::THINK
        s3-4["3-4 THINK<br/>若目標 Skill 已存在，對照方案與既有檔案，找出不再需要的內容，以及要跟著更新的引用"]:::THINK
        s3-5["3-5 THINK<br/>依目錄規則，決定要新增的目錄：新 Skill 列出目錄表的全部目錄，既有 Skill 只列這次改動需要的目錄，其他差異列出並建議保留或搬移"]:::THINK
        s3-6["3-6 WRITE<br/>複製提案範本的內容，並參考填好的範例填寫，在對話中交給使用者"]:::WRITE
        s3-7["3-7 READ<br/>取得使用者對方案的確認，確認前不修改檔案"]:::READ
    end
    subgraph p4["Phase 4：執行方案"]
        s4-1["4-1 WRITE<br/>若是新 Skill，或名稱、使用時機有變，寫入 SKILL.md 的 name 與 description，並讓資料夾名稱與 name 一致"]:::WRITE
        s4-2["4-2 WRITE<br/>若方案要搬移與目錄表不符的項目，依方案搬移，不覆蓋既有檔案"]:::WRITE
        s4-3["4-3 DELEGATE<br/>若方案列出要新增的目錄，用 prepare_directories.py 建立這些目錄"]:::DELEGATE
        s4-4["4-4 DELEGATE<br/>若 SOP 有變，將確認過的 SOP 交給 /skill-sop，照原文寫入對應的 Skill"]:::DELEGATE
        s4-5["4-5 DELEGATE<br/>將要展開或修訂的步驟原文與確認過的內容，依類型交給 /skill-rule-derive、/skill-template-derive 或 /skill-script-derive"]:::DELEGATE
        s4-6["4-6 WRITE<br/>更新方案中列出的其他引用"]:::WRITE
        s4-7["4-7 WRITE<br/>刪除方案中列為不再需要的規則、範本、腳本或整個 Skill；若因此留下空目錄，放入空的 .gitkeep"]:::WRITE
    end
    subgraph p5["Phase 5：檢查整體結果"]
        s5-1["5-1 DELEGATE<br/>用 find_references.py 找出失效的連結與剩下的引用；若有改名，新舊名稱各執行一次"]:::DELEGATE
        s5-2["5-2 DELEGATE<br/>若目標 Skill 沒有被刪除，用 prepare_directories.py 檢查與目錄表的差異"]:::DELEGATE
        s5-3["5-3 READ<br/>重讀所有修改過的檔案，並讀取引用掃描結果中 unscanned_files 列出的檔案"]:::READ
        s5-4["5-4 THINK<br/>依使用者的需求或遇到的情況重走流程，確認能得到預期結果、符合方案、引用都有效，除了方案中保留的差異，目錄與檔案位置符合目錄規則，且沒有留下不再使用的檔案"]:::THINK
    end
    finish("結束")
    start --> s1-1
    s1-1 --> s1-2
    s1-2 --> s1-3
    s1-3 --> s1-4
    s1-4 --> s2-1
    s2-1 -.->|"若不是優化"| s3-1
    s2-1 --> s2-2
    s2-2 --> s2-3
    s2-3 -.->|"若使用者不同意"| s2-1
    s2-3 --> s3-1
    s3-1 --> s3-2
    s3-2 --> s3-3
    s3-3 --> s3-4
    s3-4 --> s3-5
    s3-5 --> s3-6
    s3-6 --> s3-7
    s3-7 -.->|"若使用者要調整"| s3-1
    s3-7 --> s4-1
    s4-1 --> s4-2
    s4-2 --> s4-3
    s4-3 --> s4-4
    s4-4 -.->|"若需要增減內容"| s3-6
    s4-4 --> s4-5
    s4-5 -.->|"若還需要改動確認過的步驟"| s3-6
    s4-5 --> s4-6
    s4-6 --> s4-7
    s4-7 --> s5-1
    s5-1 --> s5-2
    s5-2 --> s5-3
    s5-3 --> s5-4
    s5-4 -.->|"若執行有誤"| p4
    s5-4 -.->|"若方案有誤"| s3-1
    s5-4 --> finish
    classDef READ fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef THINK fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef WRITE fill:#D1FAE5,stroke:#059669,color:#022C22
    classDef DELEGATE fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```
