# 腳本檔格式

## Rule SScr-F-1：套件與 Python 版本宣告在腳本開頭

Level：Must

在腳本開頭用 PEP 723 的 `# /// script` 區塊寫明 `requires-python` 與 `dependencies`。每個套件用 `==` 指定版本。內建功能夠用時，寫成 `dependencies = []`。

Good Example：

讀取報銷單的腳本，在開頭宣告 Python 版本與套件。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl==3.1.5"]
# ///

import openpyxl
```

Bad Example：

同一支腳本直接使用套件，開頭沒有宣告。

```python
import openpyxl
```

## Rule SScr-F-2：腳本的輸出固定使用 UTF-8

Level：Must

Windows 的輸出編碼可能不是 UTF-8，遇到無法編碼的字元會中斷。輸出前先將編碼設為 UTF-8。

Good Example：

印出報銷類別前，先將標準輸出設為 UTF-8。

```python
import sys

sys.stdout.reconfigure(encoding="utf-8")
print("交通費")
```

Bad Example：

直接用預設編碼印出報銷類別。

```python
import sys

print("交通費")
```
