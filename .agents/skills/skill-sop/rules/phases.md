# 階段規則

## Rule SSop-PH-1：SOP 只由 Phase 組成，Phase 底下只放步驟

Level：Must

Phase 是流程的大步驟，拆成一個或多個子步驟。編號寫成 `{Phase}-{步驟}`；增刪步驟後重新編號，保持連續，並更新引用到的編號。

Good Example：

Phase 底下只有步驟，從編號就看得出屬於哪個 Phase。

```markdown
## Phase 1 -- 審核申請

- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `THINK` 判斷每個項目通過或退回。
```

Bad Example：

Phase 底下夾帶補充說明，步驟編號也沒有標出 Phase。

```markdown
## Phase 1 -- 審核申請

審核時要公平，並留意金額是否合理。

1. `READ` 讀取報銷單與收據。
2. `THINK` 判斷每個項目通過或退回。
```

## Rule SSop-PH-2：流程只保留完成目標必要的步驟

Level：Must

拿掉後仍能完成目標的步驟就不寫，但不能為了精簡而漏掉必要的步驟。

Good Example：

三步就能完成審核。

```markdown
## Phase 1 -- 審核申請

- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `THINK` 判斷每個項目通過或退回。
- 1-3. `WRITE` 撰寫審核結果。
```

Bad Example：

多了備份與統計，沒有它們也能完成審核。

```markdown
## Phase 1 -- 審核申請

- 1-1. `READ` 讀取報銷單與收據。
- 1-2. `WRITE` 備份報銷單。
- 1-3. `THINK` 判斷每個項目通過或退回。
- 1-4. `THINK` 統計各類費用的比例。
- 1-5. `WRITE` 撰寫審核結果。
```
