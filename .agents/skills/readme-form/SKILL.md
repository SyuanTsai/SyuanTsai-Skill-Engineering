---
name: readme-form
description: 規範專案 README.md 的固定結構。新增、改寫或整理 README 時，使用此 Skill。
---

# SOP

## Phase 1 -- 判斷修改範圍

- 1-1. `READ` 若專案已有 `README.md`，讀取它。
- 1-2. `THINK` 依[修改範圍規則](rules/edit-scope.md)，判斷這次是小修改還是整理結構；若是整理結構，跳到 2-1。
- 1-3. `WRITE` 修改 `README.md` 中指定的內容，完成後跳到 3-1。

## Phase 2 -- 整理結構

- 2-1. `READ` 讀取能確認專案用途、用法、結構、驗證方式與授權的檔案。
- 2-2. `READ` 若使用者沒有說明授權方式，授權條款檔、套件設定與原始碼標頭也查不到，向使用者詢問，取得答案後才繼續。
- 2-3. `THINK` 依[內容規則](rules/readme-content.md)，將內容分配到 [README 範本](templates/readme.md)的各節。
- 2-4. `WRITE` 複製 [README 範本](templates/readme.md)的內容到專案的 `README.md`，並參考[填好的範例](templates/readme.example.md)填寫。
- 2-5. `READ` 重讀寫好的 `README.md`。
- 2-6. `THINK` 逐條對照範本與內容規則，若是改寫，再與原本的內容比對；若有不符，回到 2-3。

## Phase 3 -- 更新連結並回報

- 3-1. `READ` 若有標題改名或刪除，搜尋整個專案中指向舊標題的連結，包含 `README.md` 裡的連結。
- 3-2. `WRITE` 將找到的連結改為指向內容現在所在的標題，不改寫其他文字；若內容已刪除，或這次不能修改該檔案，留到 3-3 列出。
- 3-3. `WRITE` 在對話中列出這次的修改、更正或刪除的舊內容、更新或尚未更新的連結，以及填「無」的章節。
