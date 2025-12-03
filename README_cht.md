# SBOM 優化助理

> **📖 如要查看英文版文件，請參考 [README.md](README.md)**

一個使用 Google Gemini AI 建立的智能助理，專門用於優化 SBOM（軟體物料清單）JSON 檔案，自動補充供應商資訊、雜湊值和授權資訊。

## 專案特色

- 🤖 **Gemini 2.5 Flash** 模型整合，支援 Function Calling
- 📋 **SBOM 驗證** 使用 sbomify.exe（符合 CycloneDX v1.6 規範）
- 📦 **套件資訊搜尋** - 從以下來源查詢供應商和授權資訊：
  - npm（JavaScript）
  - Maven Central（Java）
  - NuGet（C#/.NET）
  - PyPI（Python）
  - pkg.go.dev（Go）
  - GitHub（全域）
- 🔐 **SHA-256 校驗碼** 計算檔案雜湊值
- 📁 **檔案操作** 讀取、建立、寫入檔案
- 🇹🇼 **繁體中文** 回應
- 💬 **聊天歷史** 可配置訊息數量限制（預設：50 則）
- ⚡ **斜線指令** 快速操作（`/clear`、`/help`、`/history`）
- 🔄 **迭代優化** 持續驗證並修正直到沒有錯誤為止

## SBOM 優化工作流程

助理會自動透過以下步驟強化 SBOM 檔案：

1. **驗證** - 使用 `check_sbom` 檢查 SBOM 是否符合 CycloneDX v1.6 規範
2. **分析** - 讀取並解析 SBOM JSON 結構
3. **補充** - 新增缺少的供應商資訊、SHA-256 雜湊值和授權資訊
4. **依賴關係** - 確保正確的依賴結構
5. **寫入** - 儲存優化後的 SBOM 檔案
6. **重新驗證** - 迭代直到沒有 error-level 問題

## 安裝步驟（使用 uv - 推薦）

### 方法：使用 uv sync（現代推薦方式）

> `uv` 是新一代 Python 套件管理工具，速度比 pip 快 10-100 倍

#### 1. 安裝 uv

**注意：目前只支援 Windows 作業系統執行。**


**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Linux/macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### 2. 克隆或下載專案

```bash
# 如果是 git 專案
git clone <repository-url>
cd sbom-ai-agent

# 或直接進入專案目錄
cd /path/to/sbom-ai-agent
```

#### 3. 建立虛擬環境

```bash
uv venv gemini --python 3.13
```

> **說明：** 這會使用 Python 3.13 建立虛擬環境。如果系統沒有安裝 Python 3.13，uv 會自動下載並安裝。

#### 4. 啟動虛擬環境

**Windows:**
```powershell
.\gemini\Scripts\activate
```

**Linux/macOS:**
```bash
source gemini/bin/activate
```

#### 5. 同步安裝所有依賴套件

```bash
uv pip sync requirements.txt
```

> **說明：** `uv pip sync` 會確保虛擬環境完全匹配 `requirements.txt`，並自動移除不需要的套件，保持環境乾淨。

#### 6. 設定環境變數

建立 `.env` 檔案並填入你的 API Key：

```bash
# .env
GEMINI_API_KEY=your_gemini_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

> **取得 API Key：**
> - Gemini API: https://ai.google.dev/
> - Tavily API: https://tavily.com/

#### 7. 取得 sbomify.exe

**重要：** 從「軟體架構部」的 SharePoint 下載 `sbomify.exe`（版本 1.04 以上），並放在專案根目錄。

此工具是 SBOM 驗證（`check_sbom` 功能）正常運作的必要條件。沒有它，助理無法驗證 CycloneDX v1.6 規範。

**下載方式：**
- 前往：[軟體架構部 SharePoint](https://ieinet.sharepoint.com/sites/msteams_7625dd/Shared%20Documents/Forms/AllItems.aspx?id=%2Fsites%2Fmsteams%5F7625dd%2FShared%20Documents%2FGeneral%2FUtilities&viewid=ecf344a8%2D7630%2D4a0e%2Db2ba%2Dbb3a2ab67d1c&csf=1&web=1&e=IVxP6q&ovuser=6eba8807%2D6ef0%2D4e31%2D890c%2Da6ecfbb98568%2Cjoehuang%40qnap%2Ecom&OR=Teams%2DHL&CT=1758877012559&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yNTA4MjgxNzkxMiIsIkhhc0ZlZGVyYXRlZFVzZXIiOmZhbHNlfQ%3D%3D&CID=a476c9a1%2Df023%2D6000%2D0ab5%2Ddadc07127003&cidOR=SPO&FolderCTID=0x01200017E61691EBF29D4192C4AC5F2CF3AA74)
- 或聯絡：**Abula Hsu** (abulahsu@qnap.com) 取得存取權限與下載連結

```bash
# 下載後，將 sbomify.exe 放在專案根目錄：
# sbom-ai-agent/
# ├── sbomify.exe          # <-- 放在這裡
# ├── app.py
# ├── tools.py
# └── ...
```

#### 8. 執行應用程式

```bash
python app.py
```

## 使用方式

### 執行助理

```bash
python app.py
```

### 基本工作流程

1. **（可選）使用 Syft 生成初始 SBOM**：
    - 在 PowerShell 中執行：
    ```powershell
    $env:SYFT_FORMAT_PRETTY="true"; $env:SYFT_FILE_METADATA_DIGESTS = "sha256"; .\syft.exe "/path/to/project" -o cyclonedx-json@1.6=./sbom/project.sbom.json
    ```
2. 啟動助理：`python app.py`
3. 提供必要資訊：
   - SBOM JSON 檔案路徑
   - 專案目錄絕對路徑
   - 輸出檔案路徑
4. 助理會自動進行 SBOM 優化

### 範例提示詞

```
使用專案路徑在 ./example，幫我優化 ./example/dummy.sbom.json 並且最後新建並更新在 ./example/enhanced.dummy.sbom.json。
```

### 斜線指令

| 指令 | 說明 |
|------|------|
| `/clear` | 清除聊天歷史 |
| `/help` | 顯示可用指令 |
| `/history` | 顯示目前聊天歷史數量 |

## 專案結構

```
Gemini/
├── app.py              # 主程式，整合 Gemini AI
├── tools.py            # 工具定義與實作
├── sbomify.exe         # SBOM 驗證工具
├── requirements.txt    # Python 依賴套件清單
├── .env               # 環境變數（API keys）
├── README.md          # 專案說明文件（英文版）
└── README_cht.md      # 專案說明文件（繁體中文版）
```

## 可用工具（Function Calling）

| 工具 | 說明 |
|------|------|
| `check_sbom` | 使用 sbomify.exe 驗證 SBOM 檔案（CycloneDX v1.6）|
| `read_file_content` | 讀取目錄中的檔案內容 |
| `create_file` | 在目錄中建立新檔案 |
| `write_file` | 寫入檔案內容 |
| `search_package_info` | 搜尋套件的供應商和授權資訊（npm、Maven、NuGet、PyPI、Go、GitHub）|
| `calculate_sha256` | 計算檔案的 SHA-256 校驗碼 |

## 主要依賴套件

- `google-genai` - Google Gemini API
- `tavily-python` - Tavily 搜尋 API（用於套件資訊搜尋）
- `python-dotenv` - 環境變數管理

完整清單請參考 [requirements.txt](requirements.txt)

## 關於系統指令檔（system_instruction.py）

助理的長系統指令已抽出成獨立檔案 `system_instruction.py`，
`app.py` 使用 `from system_instruction import gemini_system_instruction` 匯入，
便於維護與編輯。

## 功能說明

### 1. SBOM 驗證

驗證 SBOM 檔案是否符合 CycloneDX v1.6 規範：

```python
提示詞: "請使用 check_sbom 檢查檔案路徑：C:\path\to\sbom.json"
→ Function Called: check_sbom({'path': 'C:\\path\\to\\sbom.json'})
→ 回應: SBOM 驗證結果：發現 3 個 error-level 問題...
```

### 2. 套件資訊搜尋

從套件註冊表搜尋供應商和授權資訊：

```python
提示詞: "請使用 search_package_info 查詢 lodash，program_type 設為 javascript"
→ Function Called: search_package_info({'program_type': 'javascript', 'query_string': 'lodash'})
→ 回應: lodash 的授權是 MIT License，供應商是 John-David Dalton...
```

**支援的套件註冊表：**
| 程式類型 | 註冊表 |
|---------|--------|
| `javascript` | npm (npmjs.com) |
| `java` | Maven Central、MVN Repository |
| `csharp` / `dotnet` | NuGet |
| `python` | PyPI |
| `golang` / `go` | pkg.go.dev |
| `global` | GitHub Repositories |

### 3. SHA-256 校驗碼計算

為 SBOM 元件計算檔案雜湊值：

```python
提示詞: "請使用 calculate_sha256 計算檔案 README.md 的 SHA-256"
→ Function Called: calculate_sha256({'file_path': 'README.md'})
→ 回應: SHA-256: a1b2c3d4e5f6...
```

### 4. 檔案操作

讀取、建立和寫入檔案：

```python
提示詞: "請使用 read_file_content 讀取 sbom.json"
→ Function Called: read_file_content({'file_name': 'sbom.json'})

提示詞: "請使用 write_file 將內容寫入 ./output.json"
→ Function Called: write_file({'file_path': './output.json', 'content': '...'})
```

### 5. 完整 SBOM 優化流程

執行完整的優化工作流程：

```python
提示詞: "請使用以下參數開始 SBOM 優化流程：
- SBOM 路徑：C:\path\to\sbom.json
- 專案目錄：C:\path\to\project
- 輸出路徑：./optimized_sbom.json"

→ 步驟 1: check_sbom（驗證）
→ 步驟 2: read_file_content（分析）
→ 步驟 3: search_package_info, calculate_sha256（補充）
→ 步驟 4: write_file（儲存）
→ 步驟 5: check_sbom（重新驗證）
→ 迭代直到沒有錯誤
```

## 服務範圍限制

此助理**專門**用於 SBOM 優化任務。

| ✅ 可接受的主題 | ❌ 不接受的主題 |
|---------------|---------------|
| SBOM 檔案優化 | 一般程式設計問題 |
| 補充供應商/雜湊值/授權資訊 | 天氣、時間查詢 |
| CycloneDX 規範合規性 | 網頁搜尋 |
| 套件資訊查詢 | AI/ML 討論 |
| SBOM 結構問題 | 任何非 SBOM 相關主題 |

## 疑難排解

### Q: 遇到 `ImportError: cannot import name 'genai'`

**A:** 請確認使用虛擬環境中的 Python：

```bash
# Windows
.\gemini\Scripts\python.exe app.py

# Linux/macOS
./gemini/bin/python app.py
```

### Q: 中文顯示亂碼

**A:** Windows 終端機編碼問題，使用 UTF-8 編碼執行：

```bash
.\gemini\Scripts\python.exe -c "import sys; sys.stdout.reconfigure(encoding='utf-8'); exec(open('app.py', encoding='utf-8').read())"
```

### Q: API Key 錯誤

**A:** 檢查 `.env` 檔案是否正確設定：

```bash
# 確認 .env 檔案存在
cat .env

# 內容應包含：
GEMINI_API_KEY=your_actual_api_key
TAVILY_API_KEY=your_actual_api_key
```

## 更新依賴套件

如果需要更新所有套件到最新版本：

```bash
uv pip install -r requirements.txt --upgrade
```

重新匯出依賴清單：

```bash
.\gemini\Scripts\pip.exe freeze > requirements.txt
```

## uv 指令說明

### 建立虛擬環境

```bash
# 使用預設 Python 版本
uv venv

# 指定 Python 版本
uv venv --python 3.13

# 指定虛擬環境名稱
uv venv myenv --python 3.13
```

### 安裝套件

```bash
# 從 requirements.txt 安裝
uv pip install -r requirements.txt

# 同步環境（推薦）
uv pip sync requirements.txt

# 安裝單一套件
uv pip install package-name

# 升級所有套件
uv pip install -r requirements.txt --upgrade
```

### 管理套件

```bash
# 列出已安裝套件
uv pip list

# 匯出套件清單
uv pip freeze > requirements.txt

# 檢查依賴衝突
uv pip check
```

### uv 的優勢

- ⚡ **極速**：比 pip 快 10-100 倍
- 🔒 **可靠**：自動處理依賴衝突
- 🌍 **跨平台**：支援 Windows/Linux/macOS
- 🐍 **自動安裝**：自動下載並管理 Python 版本
- 🧹 **環境乾淨**：`uv pip sync` 確保環境完全匹配需求

## 授權

本專案僅供學習與示範用途。

## 參考資源

- [Google Gemini API 文件](https://ai.google.dev/gemini-api/docs)
- [uv 官方文件](https://docs.astral.sh/uv/)
- [Function Calling 指南](https://ai.google.dev/gemini-api/docs/function-calling)
- [Tavily API 文件](https://docs.tavily.com/)

## 常見問題 FAQ

### 為什麼選擇 uv 而不是 pip？

`uv` 是用 Rust 編寫的新一代 Python 套件管理工具，具有以下優勢：
- 安裝速度極快（10-100x）
- 自動管理 Python 版本
- 更好的依賴解析
- 內建虛擬環境管理

### 如何在不同專案間切換？

每個專案都有獨立的虛擬環境，只需啟動對應的虛擬環境即可：

```bash
# 專案 A
cd /path/to/project-a
.\venv\Scripts\activate

# 專案 B
cd /path/to/project-b
.\venv\Scripts\activate
```

### 可以使用其他 Python 版本嗎？

可以！只需在建立虛擬環境時指定版本：

```bash
uv venv gemini --python 3.12  # Python 3.12
uv venv gemini --python 3.11  # Python 3.11
```

### 如何完全移除虛擬環境？

直接刪除虛擬環境資料夾：

```bash
# Windows
rd /s /q gemini

# Linux/macOS
rm -rf gemini
```

然後重新建立：

```bash
uv venv gemini --python 3.13
uv pip sync requirements.txt
```
