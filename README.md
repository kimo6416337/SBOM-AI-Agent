# SBOM Optimization Assistant

> **📖 For Traditional Chinese documentation, please see [README_cht.md](README_cht.md)**

An intelligent assistant built with Google Gemini AI that specializes in optimizing SBOM (Software Bill of Materials) JSON files by enriching them with supplier details, hashes, and license information.

## Features

- 🤖 **Gemini 2.5 Flash** model integration with Function Calling
- 📋 **SBOM Validation** using sbomify.exe (CycloneDX v1.6 compliance)
- 📦 **Package Information Search** - query supplier and license info from:
  - npm (JavaScript)
  - Maven Central (Java)
  - NuGet (C#/.NET)
  - PyPI (Python)
  - pkg.go.dev (Go)
  - GitHub (Global)
- 🔐 **SHA-256 Checksum** calculation for file hashes
- 📁 **File Operations** - read, create, write files
- 🇹🇼 **Traditional Chinese** responses
- 💬 **Chat History** with configurable message limit (default: 50)
- ⚡ **Slash Commands** for quick actions (`/clear`, `/help`, `/history`)
- 🔄 **Iterative Optimization** - validates and fixes until no errors remain

## SBOM Optimization Workflow

The assistant automatically enhances SBOM files through:

1. **Validate** - Checks SBOM compliance with CycloneDX v1.6 using `check_sbom`
2. **Analyze** - Reads and parses the SBOM JSON structure
3. **Enrich** - Adds missing supplier info, SHA-256 hashes, and licenses
4. **Dependencies** - Ensures proper dependency structure
5. **Write** - Saves the optimized SBOM file
6. **Re-validate** - Iterates until no error-level issues remain

## Installation (Using uv - Recommended)

### Method: Using uv sync (Modern Recommended Approach)

> `uv` is a next-generation Python package manager, 10-100x faster than pip

#### 1. Install uv

**Note: This project currently only supports running on Windows operating systems.**


**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Linux/macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### 2. Clone or download the project

```bash
# If it's a git project
git clone <repository-url>
cd sbom-ai-agent

# Or navigate to the project directory
cd /path/to/sbom-ai-agent
```

#### 3. Create virtual environment

```bash
uv venv gemini --python 3.13
```

> **Note:** This will create a virtual environment using Python 3.13. If Python 3.13 is not installed, uv will automatically download and install it for you.

#### 4. Activate virtual environment

**Windows:**
```powershell
.\gemini\Scripts\activate
```

**Linux/macOS:**
```bash
source gemini/bin/activate
```

#### 5. Sync and install all dependencies

```bash
uv pip sync requirements.txt
```

> **Note:** `uv pip sync` ensures the virtual environment exactly matches `requirements.txt` and automatically removes unnecessary packages, keeping the environment clean.

#### 6. Configure environment variables

Create a `.env` file and add your API keys:

```bash
# .env
GEMINI_API_KEY=your_gemini_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

> **Get API Keys:**
> - Gemini API: https://ai.google.dev/
> - Tavily API: https://tavily.com/

#### 7. Obtain sbomify.exe

**Important:** Download `sbomify.exe` (version 1.04 or later) from the **軟體架構部's SharePoint** and place it in the project root directory.

This tool is required for SBOM validation (`check_sbom` function) to work properly. Without it, the assistant cannot validate CycloneDX v1.6 compliance.

**Download Instructions:**
- Visit: [軟體架構部 SharePoint](https://ieinet.sharepoint.com/sites/msteams_7625dd/Shared%20Documents/Forms/AllItems.aspx?id=%2Fsites%2Fmsteams%5F7625dd%2FShared%20Documents%2FGeneral%2FUtilities&viewid=ecf344a8%2D7630%2D4a0e%2Db2ba%2Dbb3a2ab67d1c&csf=1&web=1&e=IVxP6q&ovuser=6eba8807%2D6ef0%2D4e31%2D890c%2Da6ecfbb98568%2Cjoehuang%40qnap%2Ecom&OR=Teams%2DHL&CT=1758877012559&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yNTA4MjgxNzkxMiIsIkhhc0ZlZGVyYXRlZFVzZXIiOmZhbHNlfQ%3D%3D&CID=a476c9a1%2Df023%2D6000%2D0ab5%2Ddadc07127003&cidOR=SPO&FolderCTID=0x01200017E61691EBF29D4192C4AC5F2CF3AA74)
- Or contact: **Abula Hsu** (abulahsu@qnap.com) for access and download link

```bash
# After downloading, place sbomify.exe in the project root:
# sbom-ai-agent/
# ├── sbomify.exe          # <-- Place it here
# ├── app.py
# ├── tools.py
# └── ...
```

#### 8. Run the application

```bash
python app.py
```

## Usage

### Running the Assistant

```bash
python app.py
```

### Basic Workflow

1. **(Optional) Generate initial SBOM** using Syft:
    - In Windows PowerShell:
    ```powershell
    $env:SYFT_FORMAT_PRETTY="true"; $env:SYFT_FILE_METADATA_DIGESTS = "sha256"; .\syft.exe "/path/to/project" -o cyclonedx-json@1.6=./sbom/project.sbom.json
    ```
2. Start the assistant: `python app.py`
3. Provide the required information:
   - SBOM JSON file path
   - Project directory absolute path
   - Output file path
4. The assistant will automatically optimize the SBOM

### Example Prompt

```
使用專案路徑在 ./example，幫我優化 ./example/dummy.sbom.json 並且最後新建並更新在 ./example/enhanced.dummy.sbom.json。
```

### Slash Commands

| Command | Description |
|---------|-------------|
| `/clear` | Clear chat history |
| `/help` | Show available commands |
| `/history` | Show current chat history count |

## Project Structure

Updated structure (includes system instruction and tests):

```
Gemini/
├── app.py                      # Main application (imports system_instruction)
├── system_instruction.py       # External system instruction used by the assistant
├── tools.py                    # Tool definitions and implementations
├── sbomify.exe                 # SBOM validation tool (CycloneDX validator)
├── requirements.txt            # Python dependencies list
├── .env                        # Environment variables (API keys)
├── README.md                   # Project documentation (English)
└── README_cht.md               # Project documentation (Traditional Chinese)
```

## Available Tools (Function Calling)

| Tool | Description |
|------|-------------|
| `check_sbom` | Validate SBOM files using sbomify.exe (CycloneDX v1.6) |
| `read_file_content` | Read file content from a directory |
| `create_file` | Create a new file in a directory |
| `write_file` | Write content to a file |
| `search_package_info` | Search for package supplier and license info (npm, Maven, NuGet, PyPI, Go, GitHub) |
| `calculate_sha256` | Calculate SHA-256 checksum of a file |

## Main Dependencies

- `google-genai` - Google Gemini API
- `tavily-python` - Tavily Search API (web search and content extraction)
- `python-dotenv` - Environment variable management

See [requirements.txt](requirements.txt) for the complete list.

## Note about system instructions

The long system instruction used by the assistant has been moved to a separate file `system_instruction.py`.
`app.py` imports the instruction using `from system_instruction import gemini_system_instruction` so it is easier to manage and edit.

## Functionality

### 1. SBOM Validation

Validate SBOM files for CycloneDX v1.6 compliance:

```python
Prompt: "請使用 check_sbom 檢查檔案路徑：C:\path\to\sbom.json"
→ Function Called: check_sbom({'path': 'C:\\path\\to\\sbom.json'})
→ Response: SBOM 驗證結果：發現 3 個 error-level 問題...
```

### 2. Package Information Search

Search for supplier and license information from package registries:

```python
Prompt: "請使用 search_package_info 查詢 lodash，program_type 設為 javascript"
→ Function Called: search_package_info({'program_type': 'javascript', 'query_string': 'lodash'})
→ Response: lodash 的授權是 MIT License，供應商是 John-David Dalton...
```

**Supported Package Registries:**
| Program Type | Registry |
|-------------|----------|
| `javascript` | npm (npmjs.com) |
| `java` | Maven Central, MVN Repository |
| `csharp` / `dotnet` | NuGet |
| `python` | PyPI |
| `golang` / `go` | pkg.go.dev |
| `global` | GitHub Repositories |

### 3. SHA-256 Checksum Calculation

Calculate file hashes for SBOM components:

```python
Prompt: "請使用 calculate_sha256 計算檔案 README.md 的 SHA-256"
→ Function Called: calculate_sha256({'file_path': 'README.md'})
→ Response: SHA-256: a1b2c3d4e5f6...
```

### 4. File Operations

Read, create, and write files:

```python
Prompt: "請使用 read_file_content 讀取 sbom.json"
→ Function Called: read_file_content({'file_name': 'sbom.json'})

Prompt: "請使用 write_file 將內容寫入 ./output.json"
→ Function Called: write_file({'file_path': './output.json', 'content': '...'})
```

### 5. Complete SBOM Optimization

Full optimization workflow:

```python
Prompt: "請使用以下參數開始 SBOM 優化流程：
- SBOM 路徑：C:\path\to\sbom.json
- 專案目錄：C:\path\to\project
- 輸出路徑：./optimized_sbom.json"

→ Step 1: check_sbom (validate)
→ Step 2: read_file_content (analyze)
→ Step 3: search_package_info, calculate_sha256 (enrich)
→ Step 4: write_file (save)
→ Step 5: check_sbom (re-validate)
→ Iterate until no errors
```

## Scope Restrictions

This assistant is **exclusively** for SBOM optimization tasks.

| ✅ Acceptable | ❌ Not Acceptable |
|--------------|------------------|
| SBOM file optimization | General programming questions |
| Adding supplier/hashes/licenses | Weather, time queries |
| CycloneDX compliance | Web searching |
| Package info lookup | AI/ML discussions |
| SBOM structure questions | Any non-SBOM topics |

## Troubleshooting

### Q: Getting `ImportError: cannot import name 'genai'`

**A:** Make sure to use Python from the virtual environment:

```bash
# Windows
.\gemini\Scripts\python.exe app.py

# Linux/macOS
./gemini/bin/python app.py
```

### Q: Chinese characters displaying as garbled text

**A:** Windows terminal encoding issue, run with UTF-8 encoding:

```bash
.\gemini\Scripts\python.exe -c "import sys; sys.stdout.reconfigure(encoding='utf-8'); exec(open('app.py', encoding='utf-8').read())"
```

### Q: API Key error

**A:** Check if the `.env` file is configured correctly:

```bash
# Verify .env file exists
cat .env

# Should contain:
GEMINI_API_KEY=your_actual_api_key
TAVILY_API_KEY=your_actual_api_key
```

## Updating Dependencies

To update all packages to the latest version:

```bash
uv pip install -r requirements.txt --upgrade
```

Re-export dependencies list:

```bash
.\gemini\Scripts\pip.exe freeze > requirements.txt
```

## License

This project is for learning and demonstration purposes only.

## References

- [Google Gemini API Documentation](https://ai.google.dev/gemini-api/docs)
- [uv Official Documentation](https://docs.astral.sh/uv/)
- [Function Calling Guide](https://ai.google.dev/gemini-api/docs/function-calling)
- [Tavily API Documentation](https://docs.tavily.com/)
