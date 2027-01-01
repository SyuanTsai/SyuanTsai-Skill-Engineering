# expense-review

協助財務人員批次審核報銷單，列出退回的項目與原因。

## 功能

- 檢查餐費是否超過上限。
- 檢查是否附上收據。

## 開始使用

安裝 Python 3.11 以上版本，無須安裝其他套件。
在專案根目錄執行 `python review.py expenses.csv` 審核報銷單。

### 報銷單格式

CSV 每列記錄一筆費用，欄位為「項目」、「金額」與「是否附上收據」。

## 專案結構

- `review.py`：讀取報銷單並列出審核結果。
- `expenses.csv`：範例報銷單。
- `tests/`：審核規則的測試。

## 開發與驗證

修改審核規則後，執行 `python -m unittest discover -s tests` 跑完所有測試。

## 相關文件

無

## 授權

本專案採用 MIT 授權。
