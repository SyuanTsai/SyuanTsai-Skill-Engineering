# skill-engineering 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1 -- 確認需求與範圍"]
        s1["1-1 判斷使用者要建立、優化還是刪除 Skill"]:::step
        d1{"1-1 無法確定目標 Skill 或想要的結果？"}:::decision
        s2["1-1 先向使用者釐清"]:::step
        d2{"1-2 目標 Skill 已存在？"}:::decision
        c1[["1-2～1-3 在本 Skill 的資料夾用 scripts/find_references.py 找出它與其他 Skill 的引用關係；若要優化既有 Skill，在本 Skill 的資料夾用 scripts/prepare_directories.py 找出與目錄表的差異"]]:::tool
        s3["1-4 讀取其 SKILL.md、它引用的檔案、其他 Skill 中引用它的檔案，以及引用掃描結果中 unscanned_files 列出的檔案"]:::step
    end
    subgraph p2["Phase 2 -- 找出根因"]
        d3{"2-1 要優化既有 Skill？"}:::decision
        s4["2-1～2-3 依根因規則與使用者遇到的情況或想改善的地方，找出根因；複製根因報告範本的內容，並參考填好的範例填寫，在對話中交給使用者；取得使用者對根因的確認，確認前不進入 Phase 3"]:::step
        d4{"2-3 使用者不同意？"}:::decision
    end
    subgraph p3["Phase 3 -- 提出方案"]
        d5{"3-1 目標 Skill 已存在？"}:::decision
        s5["3-1 依改動範圍規則，決定要改動的範圍"]:::step
        d6{"3-2 需要新增或調整流程？"}:::decision
        c2[["3-2 將需求、根因與改動範圍交給 /skill-sop，只在對話中擬出並檢查 SOP 草稿，不寫入檔案"]]:::tool
        s6["3-2 沿用現有 SOP"]:::step
        s7["3-3～3-5 依展開規則，逐步判斷 SOP 的哪些步驟要展開或修訂；若目標 Skill 已存在，對照方案與既有檔案，找出不再需要的內容，以及要跟著更新的引用；依目錄規則，決定要新增的目錄"]:::step
        s8["3-6～3-7 複製提案範本的內容，並參考填好的範例填寫，在對話中交給使用者；取得使用者對方案的確認，確認前不修改檔案"]:::step
        d7{"3-7 使用者要調整？"}:::decision
    end
    subgraph p4["Phase 4 -- 執行方案"]
        s9["4-1～4-2 若是新 Skill，或名稱、使用時機有變，寫入 SKILL.md 的 name 與 description，並讓資料夾名稱與 name 一致；若方案要搬移與目錄表不符的項目，依方案搬移，不覆蓋既有檔案"]:::step
        c3[["4-3～4-4 若方案列出要新增的目錄，在本 Skill 的資料夾用 scripts/prepare_directories.py 建立這些目錄；若 SOP 有變，將確認過的 SOP 交給 /skill-sop，照原文寫入對應的 Skill"]]:::tool
        d8{"4-4 需要增減內容？"}:::decision
        c4[["4-5 將要展開或修訂的步驟原文與確認過的內容，依類型交給 /skill-rule-derive、/skill-template-derive 或 /skill-script-derive"]]:::tool
        d9{"4-5 還需要改動確認過的步驟？"}:::decision
        s10["4-6 更新方案中列出的其他引用"]:::step
        s11["4-7 刪除方案中列為不再需要的規則、範本、腳本或整個 Skill"]:::step
    end
    subgraph p5["Phase 5 -- 檢查整體結果"]
        c5[["5-1 在本 Skill 的資料夾用 scripts/find_references.py 找出失效的連結與剩下的引用"]]:::tool
        d10{"5-2 目標 Skill 沒有被刪除？"}:::decision
        c6[["5-2 在本 Skill 的資料夾用 scripts/prepare_directories.py 檢查與目錄表的差異"]]:::tool
        s12["5-3～5-4 重讀所有修改過的檔案，並讀取引用掃描結果中 unscanned_files 列出的檔案；依使用者的需求或遇到的情況重走流程，確認能得到預期結果、符合方案、引用都有效，除了方案中保留的差異，目錄與檔案位置符合目錄規則，且沒有留下不再使用的檔案"]:::step
        d11{"5-4 執行有誤？"}:::decision
        d12{"5-4 方案有誤？"}:::decision
    end
    finish(["結束"])

    start --> s1
    s1 --> d1
    d1 -->|"是"| s2
    d1 -->|"否"| d2
    s2 --> d2
    d2 -->|"是"| c1
    d2 -->|"否"| d3
    c1 --> s3
    s3 --> d3
    d3 -->|"是"| s4
    d3 -->|"否"| d5
    s4 --> d4
    d4 -->|"是"| d3
    d4 -->|"否"| d5
    d5 -->|"是"| s5
    d5 -->|"否"| d6
    s5 --> d6
    d6 -->|"是"| c2
    d6 -->|"否"| s6
    c2 --> s7
    s6 --> s7
    s7 --> s8
    s8 --> d7
    d7 -->|"是"| d5
    d7 -->|"否"| s9
    s9 --> c3
    c3 --> d8
    d8 -->|"是"| s8
    d8 -->|"否"| c4
    c4 --> d9
    d9 -->|"是"| s8
    d9 -->|"否"| s10
    s10 --> s11
    s11 --> c5
    c5 --> d10
    d10 -->|"是"| c6
    d10 -->|"否"| s12
    c6 --> s12
    s12 --> d11
    d11 -->|"是"| p4
    d11 -->|"否"| d12
    d12 -->|"是"| d5
    d12 -->|"否"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
