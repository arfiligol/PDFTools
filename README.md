# PDFTools

這是一個簡單的 Python 工具，可以將 PDF 文件轉換為圖片。

## 安裝 (Installation)

本專案使用 `uv` 進行依賴管理。

1.  確保已安裝 `uv`。
2.  安裝依賴：
    ```bash
    uv sync
    ```
    或者直接執行：
    ```bash
    uv run main.py --help
    ```

    注意：此工具依賴 `poppler`。
    - Mac: `brew install poppler`
    - Ubuntu: `sudo apt-get install poppler-utils`
    - Windows: 下載 poppler binary 並加入 PATH。

## 使用範例 (Usage Examples)

這個腳本會掃描指定目錄下的所有 PDF 檔案，並將每一頁轉換為 PNG 圖片，儲存在以 PDF 檔名命名的資料夾中。

### 1. 轉換當前目錄下的 PDF
如果不指定目錄，預設會掃描當前目錄 (`.`)。

```bash
uv run main.py
```
或者
```bash
python main.py
```

### 2. 轉換指定目錄下的 PDF
你可以指定一個包含 PDF 檔案的路徑。

```bash
uv run main.py /Users/username/Documents/MyPDFs
```

### 3. 查看說明
查看完整的指令說明。

```bash
python main.py --help
```
