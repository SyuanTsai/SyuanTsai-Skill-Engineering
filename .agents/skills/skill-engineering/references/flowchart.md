# skill-engineering 流程圖

由 `skill-flowchart-generate` 依 `SKILL.md` 產生。這是給人看的摘要，完整內容以 `SKILL.md` 為準。

```mermaid
flowchart TD
    start(["開始"])
    subgraph p1["Phase 1：確認需求與範圍"]
        d11{"1-1 使用者要做什麼？"}:::decision
        s11["1-1 向使用者釐清目標與預期結果"]:::step
        c12[["1-2 用 find_references.py 掃描引用關係"]]:::tool
        d13{"1-3 要優化既有 Skill 嗎？"}:::decision
        c13[["1-3 用 prepare_directories.py 比對目錄差異"]]:::tool
        s14["1-4 讀取 SKILL.md、雙向引用與未掃描的檔案"]:::step
    end
    subgraph p2["Phase 2：找出根因"]
        d21{"2-1 這次要優化 Skill 嗎？"}:::decision
        s21["2-1～2-2 分析根因並在對話中提交報告"]:::step
        d23{"2-3 使用者確認根因了嗎？"}:::decision
    end
    subgraph p3["Phase 3：提出方案"]
        d31{"3-1 目標 Skill 已存在嗎？"}:::decision
        s31["3-1 界定改動範圍"]:::step
        d32{"3-2 要新增或調整流程嗎？"}:::decision
        c32[["3-2 交給 skill-sop 在對話中擬訂並檢查 SOP 草稿"]]:::tool
        s33["3-3 逐步判斷展開或修訂需求，必要時更新草稿"]:::step
        s34["3-4～3-5 盤點既有內容與引用的變更，列出所需目錄"]:::step
        s36["3-6 在對話中提交方案"]:::step
        d37{"3-7 使用者確認方案了嗎？"}:::decision
    end
    subgraph p4["Phase 4：執行方案"]
        s41["4-1～4-2 依方案更新名稱與說明、搬移項目"]:::step
        d43{"4-3 方案列出要新增的目錄嗎？"}:::decision
        c43[["4-3 用 prepare_directories.py 建立目錄"]]:::tool
        d44{"4-4 如何處理 SOP？"}:::decision
        c44[["4-4 交給 skill-sop 照原文寫入已確認的 SOP"]]:::tool
        c45[["4-5 按需委派規則、範本或腳本的展開與修訂"]]:::tool
        d45{"4-5 還需要改動已確認的步驟嗎？"}:::decision
        s46["4-6～4-7 更新引用，依方案刪除多餘檔案或整個 Skill"]:::step
    end
    subgraph p5["Phase 5：檢查整體結果"]
        c51[["5-1 用 find_references.py 查失效連結與剩餘引用"]]:::tool
        d52{"5-2 目標 Skill 已刪除嗎？"}:::decision
        c52[["5-2 用 prepare_directories.py 複查目錄差異"]]:::tool
        s53["5-3 重讀所有改過的檔案與未掃描的檔案"]:::step
        d54{"5-4 重走流程並核對整體結果，有何問題？"}:::decision
    end
    finish(["結束"])

    start --> d11
    d11 -->|"目標或預期結果不明"| s11
    s11 --> d11
    d11 -->|"建立新 Skill"| d31
    d11 -->|"優化或刪除既有 Skill"| c12
    c12 --> d13
    d13 -->|"優化"| c13
    d13 -->|"刪除"| s14
    c13 --> s14
    s14 --> d21
    d21 -->|"優化"| s21
    d21 -->|"非優化"| d31
    s21 --> d23
    d23 -->|"不同意，重新分析"| s21
    d23 -->|"已確認"| d31
    d31 -->|"已存在"| s31
    d31 -->|"新建"| d32
    s31 --> d32
    d32 -->|"需要"| c32
    d32 -->|"沿用現有 SOP"| s33
    c32 --> s33
    s33 --> s34
    s34 --> s36
    s36 --> d37
    d37 -->|"要求調整"| d31
    d37 -->|"已確認，開始修改檔案"| s41
    s41 --> d43
    d43 -->|"有"| c43
    d43 -->|"沒有"| d44
    c43 --> d44
    d44 -->|"已變更且可照原文寫入"| c44
    d44 -->|"需增減內容，重新提案"| s36
    d44 -->|"無變動"| c45
    c44 --> c45
    c45 --> d45
    d45 -->|"需要，重新提案"| s36
    d45 -->|"不需要"| s46
    s46 --> c51
    c51 --> d52
    d52 -->|"已刪除"| s53
    d52 -->|"仍保留"| c52
    c52 --> s53
    s53 --> d54
    d54 -->|"執行有誤，回到對應步驟"| p4
    d54 -->|"方案有誤"| d31
    d54 -->|"符合預期與方案"| finish

    classDef step fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef decision fill:#FEF3C7,stroke:#B45309,color:#451A03
    classDef tool fill:#F3E8FF,stroke:#9333EA,color:#3B0764
```

## 原文沒寫清楚的地方

無
