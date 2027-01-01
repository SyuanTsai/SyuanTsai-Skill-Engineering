# 腳本檔格式

## Rule SScr-F-SF-1：套件與 Python 版本宣告在腳本開頭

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

## Rule SScr-F-SF-2：輸入與輸出都要明確

Level：Must

要處理的檔案與數值從命令列參數傳入。結果印到標準輸出，或寫入參數指定的檔案。

Good Example：

節錄讀取報銷單的腳本，路徑從參數傳入，每次都能處理不同的檔案。

```python
import sys

source = sys.argv[1]
```

Bad Example：

節錄讀取報銷單的腳本，路徑寫死，換一份檔案就讀不到。

```python
import sys

source = "expenses.csv"
```

## Rule SScr-F-SF-3：腳本不依賴特定作業系統的 shell

Level：Must

檔案與路徑的操作用 Python 內建功能完成，不呼叫只有部分系統才有的 shell 指令。

Good Example：

節錄複製報銷單的腳本，用 Python 內建功能，三個系統都能執行。

```python
import shutil
import sys

shutil.copy(sys.argv[1], sys.argv[2])
```

Bad Example：

節錄複製報銷單的腳本，使用 Windows 命令提示字元沒有的 `cp` 指令。

```python
import subprocess
import sys

subprocess.run(f'cp "{sys.argv[1]}" "{sys.argv[2]}"', shell=True, check=True)
```
