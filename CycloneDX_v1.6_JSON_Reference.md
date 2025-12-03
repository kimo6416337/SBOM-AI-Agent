# CycloneDX v1.6 JSON Reference

> 本文檔為 CycloneDX v1.6 JSON Schema 規範的完整參考手冊。

---

## 目錄

1. [BOM 根屬性](#bom-根屬性)
2. [Metadata（元數據）](#metadata元數據)
3. [Components（組件）](#components組件)
4. [Services（服務）](#services服務)
5. [Dependencies（依賴關係）](#dependencies依賴關係)
6. [Licenses（許可證）](#licenses許可證)
7. [External References（外部引用）](#external-references外部引用)
8. [Vulnerabilities（漏洞）](#vulnerabilities漏洞)
9. [Formulation（配方）](#formulation配方)
10. [Annotations（註釋）](#annotations註釋)
11. [Properties（屬性）](#properties屬性)
12. [Cryptographic Assets（加密資產）](#cryptographic-assets加密資產)
13. [Machine Learning（機器學習）](#machine-learning機器學習)
14. [Data（數據）](#data數據)

---

## BOM 根屬性

### bomFormat

- **類型**: `string`
- **必填**: 是
- **固定值**: `"CycloneDX"`
- **說明**: 指定 BOM 的格式。此值必須為 "CycloneDX"，用於識別文件為 CycloneDX 格式。

### specVersion

- **類型**: `string`
- **必填**: 是
- **固定值**: `"1.6"`
- **說明**: BOM 所遵循的 CycloneDX 規範版本。

### serialNumber

- **類型**: `string`
- **格式**: UUID (RFC 4122)
- **正則表達式**: `^urn:uuid:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$`
- **範例**: `"urn:uuid:3e671687-395b-41f5-a30f-a58921a69b79"`
- **說明**: 每個生成的 BOM 都應該有一個唯一的序列號，即使 BOM 的內容沒有隨時間改變。建議使用序列號。

### version

- **類型**: `integer`
- **預設值**: `1`
- **最小值**: `1`
- **說明**: 每當現有 BOM 被修改（無論是手動還是自動程序），BOM 的版本應增加 1。當系統遇到具有相同序列號的多個 BOM 時，應使用最新版本的 BOM。

---

## Metadata（元數據）

提供有關 BOM 的附加信息。

### timestamp

- **類型**: `string`
- **格式**: `date-time`
- **說明**: BOM 創建的日期和時間（時間戳）。

### lifecycles

生命週期傳達數據在 BOM 中被捕獲的階段。不同類型的數據可能在產品生命週期的各個階段可用。

#### lifecycle.phase（預定義階段）

| 值 | 說明 |
|---|---|
| `design` | 在開發生命週期早期生成的 BOM，包含計劃或提議使用的組件和服務清單。 |
| `pre-build` | 在構建過程之前獲得的信息組成的 BOM，可能包含源文件和開發工件。 |
| `build` | 在構建過程中獲得的信息組成的 BOM，此時組件清單可供使用。 |
| `post-build` | 構建過程完成後獲得的信息組成的 BOM，結果組件可供進一步分析。 |
| `operations` | 代表正在運行和操作的清單的 BOM。可能包括多個描述應用程序和操作系統的 SBOM。 |
| `discovery` | 通過網絡發現觀察到的信息組成的 BOM，提供即時列舉服務。 |
| `decommission` | 包含將要或已從操作中退役的清單的 BOM。 |

#### lifecycle.name

- **類型**: `string`
- **說明**: 生命週期階段的名稱（用於自定義階段）。

#### lifecycle.description

- **類型**: `string`
- **說明**: 生命週期階段的描述（用於自定義階段）。

### tools

用於創建、豐富和驗證 BOM 的工具。

#### tools.components

- **類型**: `array`
- **唯一性**: 是
- **說明**: 用作工具的軟件和硬件組件列表。

#### tools.services

- **類型**: `array`
- **唯一性**: 是
- **說明**: 用作工具的服務列表。

---

## Components（組件）

### component.type

指定組件的類型。

| 值 | 說明 |
|---|---|
| `application` | 軟件應用程序 |
| `framework` | 軟件框架 |
| `library` | 軟件庫 |
| `container` | 容器打包/運行時格式 |
| `platform` | 運行時環境（解釋或執行軟件） |
| `operating-system` | 操作系統 |
| `device` | 硬件設備（處理器或芯片組） |
| `device-driver` | 設備驅動程序 |
| `firmware` | 固件 |
| `file` | 電腦文件 |
| `machine-learning-model` | 機器學習模型 |
| `data` | 數據集合 |
| `cryptographic-asset` | 加密資產（算法、協議、證書、密鑰等） |

### component.mime-type

- **類型**: `string`
- **正則表達式**: `^[-+a-z0-9.]+/[-+a-z0-9.]+$`
- **範例**: `"image/jpeg"`
- **說明**: 組件的可選 MIME 類型。

### component.bom-ref

- **類型**: `string`
- **最小長度**: 1
- **說明**: 可選標識符，用於在 BOM 的其他地方引用該組件。每個 bom-ref 在 BOM 中必須是唯一的。值不應以 'urn:cdx:' 開頭以避免與 BOM-Links 衝突。

### component.supplier

提供組件的組織。供應商通常是製造商，但也可能是分銷商或重新包裝商。

```json
{
  "bom-ref": "supplier-001",
  "name": "Example Inc.",
  "url": ["https://example.com"],
  "contact": [
    {
      "name": "Contact name",
      "email": "contact@example.com",
      "phone": "800-555-1212"
    }
  ],
  "address": {
    "country": "US",
    "region": "Texas",
    "locality": "Austin",
    "postalCode": "78758",
    "streetAddress": "100 Main Street"
  }
}
```

### component.manufacturer

創建組件的組織。

- **說明**: 製造商在通過自動化過程創建的組件中很常見。通過手動方式創建的組件可能改用 `authors`。

### component.authors

- **類型**: `array`
- **說明**: 組件的作者列表。

### component.publisher

- **類型**: `string`
- **範例**: `"Acme Inc"`
- **說明**: 發布組件的個人或組織。

### component.group

- **類型**: `string`
- **範例**: `"com.acme"`, `"org.apache.commons"`
- **說明**: 分組名稱或標識符。通常是生產組件的公司或項目的簡稱。應避免空格和特殊字符。

### component.name

- **類型**: `string`
- **必填**: 是
- **範例**: `"tomcat-catalina"`, `"jquery"`
- **說明**: 組件的名稱。通常是組件的簡稱。

### component.version

- **類型**: `string`
- **最大長度**: 1024
- **範例**: `"9.0.14"`, `"v1.33.7"`, `"7.0.0-M1"`, `"2.0pre1"`, `"1.0.0-beta1"`, `"0.8.15"`
- **說明**: 組件版本。版本理想情況下應遵循語義版本控制，但不強制要求。

### component.description

- **類型**: `string`
- **說明**: 組件的描述。

### component.scope

指定組件的作用域。如果未指定，應假定為 'required' 作用域。

| 值 | 說明 |
|---|---|
| `required` | 組件在運行時是必需的 |
| `optional` | 組件在運行時是可選的 |
| `excluded` | 組件被排除，用於記錄測試和其他非運行時目的的組件使用 |

### component.hashes

組件的哈希值。

```json
{
  "hashes": [
    {
      "alg": "SHA-256",
      "content": "3942447fac867ae5cdb3229b658f4d48..."
    }
  ]
}
```

#### 支持的哈希算法

| 算法 | 說明 |
|---|---|
| `MD5` | MD5 哈希（32 位十六進制） |
| `SHA-1` | SHA-1 哈希（40 位十六進制） |
| `SHA-256` | SHA-256 哈希（64 位十六進制） |
| `SHA-384` | SHA-384 哈希（96 位十六進制） |
| `SHA-512` | SHA-512 哈希（128 位十六進制） |
| `SHA3-256` | SHA3-256 哈希 |
| `SHA3-384` | SHA3-384 哈希 |
| `SHA3-512` | SHA3-512 哈希 |
| `BLAKE2b-256` | BLAKE2b-256 哈希 |
| `BLAKE2b-384` | BLAKE2b-384 哈希 |
| `BLAKE2b-512` | BLAKE2b-512 哈希 |
| `BLAKE3` | BLAKE3 哈希 |

### component.cpe

- **類型**: `string`
- **格式**: CPE 2.2 或 2.3
- **範例**: `"cpe:2.3:a:acme:component_framework:-:*:*:*:*:*:*:*"`
- **說明**: 使用 CPE 斷言組件的身份。參見 https://nvd.nist.gov/products/cpe

### component.purl

- **類型**: `string`
- **格式**: Package URL
- **說明**: 使用 package-url (purl) 斷言組件的身份。必須符合 https://github.com/package-url/purl-spec 定義的規範。

### component.omniborId

- **類型**: `array`
- **格式**: OmniBOR Artifact ID
- **範例**: 
  - `"gitoid:blob:sha1:a94a8fe5ccb19ba61c4c0873d391e987982fbbd3"`
  - `"gitoid:blob:sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"`
- **說明**: 使用 OmniBOR Artifact ID 斷言組件的身份。

### component.swhid

- **類型**: `array`
- **格式**: Software Heritage persistent identifier
- **範例**: `"swh:1:cnt:94a9ed024d3859793618152ea559a168bbcbb5e2"`
- **說明**: 使用 Software Heritage 持久標識符 (SWHID) 斷言組件的身份。

### component.swid

ISO-IEC 19770-2 軟件識別 (SWID) 標籤。

```json
{
  "swid": {
    "tagId": "swidgen-242eb18a-503e-ca37-393b-cf156ef09691_9.1.1",
    "name": "Acme Application",
    "version": "9.1.1",
    "tagVersion": 1,
    "patch": false,
    "text": {
      "contentType": "text/xml",
      "encoding": "base64",
      "content": "..."
    },
    "url": "https://example.com/swid.xml"
  }
}
```

### component.modified

- **類型**: `boolean`
- **已棄用**: 將在未來版本中移除，請改用 pedigree 元素
- **說明**: 指示組件是否已從原始版本修改的布爾值。

### component.pedigree

記錄複雜供應鏈場景的方式，其中組件被創建、分發、修改、重新分發、與其他組件組合等。

#### pedigree.ancestors

- **類型**: `array`
- **說明**: 描述組件派生自的零個或多個組件。常用於描述從現有項目分叉的情況。

#### pedigree.descendants

- **類型**: `array`
- **說明**: 與 ancestors 相反。提供記錄原始或根組件的所有分叉（及其分叉）的方式。

#### pedigree.variants

- **類型**: `array`
- **說明**: 描述組件之間關係未知的情況。例如，組件 A 包含與組件 B 幾乎相同的代碼。

#### pedigree.commits

提交歷史記錄。

```json
{
  "commits": [
    {
      "uid": "7638417db6d59f3c431d3e1f261cc637155684cd",
      "url": "https://github.com/example/repo/commit/7638417",
      "author": {
        "timestamp": "2018-11-13T20:20:39+00:00",
        "name": "John Doe",
        "email": "john@example.com"
      },
      "committer": {
        "timestamp": "2018-11-13T20:20:39+00:00",
        "name": "Jane Doe",
        "email": "jane@example.com"
      },
      "message": "Initial commit"
    }
  ]
}
```

#### pedigree.patches

補丁記錄。

| 補丁類型 | 說明 |
|---|---|
| `unofficial` | 非由軟件創建者或維護者開發的補丁 |
| `monkey` | 動態修改運行時行為的補丁 |
| `backport` | 將較新版本的代碼應用到較舊版本的補丁 |
| `cherry-pick` | 通過選擇性應用來自其他版本或分支的提交創建的補丁 |

#### pedigree.notes

- **類型**: `string`
- **說明**: 描述組件血統的注釋、觀察和其他非結構化評論。

### component.externalReferences

外部引用提供記錄可能相關但未包含在 BOM 中的系統、網站和信息的方式。

### component.components

- **類型**: `array`
- **唯一性**: 是
- **說明**: 包含在父組件中的軟件和硬件組件列表。這不是依賴樹，而是提供類似於物理供應鏈中系統→子系統→部件組裝的層次表示。

### component.evidence

提供記錄通過各種形式的提取或分析收集的證據的能力。

#### evidence.identity

證明組件身份的證據。

```json
{
  "identity": {
    "field": "purl",
    "confidence": 0.95,
    "concludedValue": "pkg:npm/lodash@4.17.21",
    "methods": [
      {
        "technique": "manifest-analysis",
        "confidence": 0.95,
        "value": "pkg:npm/lodash@4.17.21"
      }
    ]
  }
}
```

##### identity.field

| 值 | 說明 |
|---|---|
| `group` | 組件的組 |
| `name` | 組件的名稱 |
| `version` | 組件的版本 |
| `purl` | Package URL |
| `cpe` | CPE |
| `omniborId` | OmniBOR ID |
| `swhid` | SWHID |
| `swid` | SWID |
| `hash` | 哈希值 |

##### methods.technique

| 值 | 說明 |
|---|---|
| `source-code-analysis` | 源代碼分析 |
| `binary-analysis` | 二進制分析 |
| `manifest-analysis` | 清單分析 |
| `ast-fingerprint` | AST 指紋 |
| `hash-comparison` | 哈希比較 |
| `instrumentation` | 儀器化 |
| `dynamic-analysis` | 動態分析 |
| `filename` | 文件名 |
| `attestation` | 證明 |
| `other` | 其他 |

#### evidence.occurrences

組件跨多個位置的單個實例證據。

```json
{
  "occurrences": [
    {
      "bom-ref": "occurrence-001",
      "location": "/app/node_modules/lodash/package.json",
      "line": 1,
      "offset": 0,
      "symbol": "lodash",
      "additionalContext": "Found in package.json dependencies"
    }
  ]
}
```

#### evidence.callstack

通過調用棧的組件使用證據。

```json
{
  "callstack": {
    "frames": [
      {
        "package": "com.example",
        "module": "Application",
        "function": "main",
        "parameters": ["args"],
        "line": 10,
        "column": 5,
        "fullFilename": "/src/main/java/com/example/Application.java"
      }
    ]
  }
}
```

#### evidence.licenses

觀察到的許可證形成證據，用於證實已結論的許可證。

#### evidence.copyright

版權證據捕獲知識產權聲明。

```json
{
  "copyright": [
    {
      "text": "Copyright 2024 Example Inc. All rights reserved."
    }
  ]
}
```

### component.releaseNotes

指定可選的發布說明。

```json
{
  "releaseNotes": {
    "type": "major",
    "title": "Release 2.0",
    "featuredImage": "https://example.com/release-image.png",
    "socialImage": "https://example.com/social-image.png",
    "description": "Major release with new features",
    "timestamp": "2024-01-15T10:00:00Z",
    "aliases": ["v2.0", "version-2"],
    "tags": ["stable", "lts"],
    "resolves": [...],
    "notes": [...]
  }
}
```

#### releaseNotes.type

| 值 | 說明 |
|---|---|
| `major` | 主版本 |
| `minor` | 次版本 |
| `patch` | 補丁版本 |
| `pre-release` | 預發布版本 |
| `internal` | 內部版本 |

### component.modelCard

描述機器學習模型的預期用途和潛在限制的模型卡。應為任何 `machine-learning-model` 類型的組件指定此對象。

### component.data

應為任何 `data` 類型的組件指定此對象。

### component.cryptoProperties

加密資產具有唯一定義它們並使其可操作以進行進一步推理的屬性。

### component.properties

提供在名稱-值存儲中記錄屬性的能力。

---

## Licenses（許可證）

### license.id

- **類型**: `string`
- **格式**: SPDX 許可證標識符
- **範例**: `"Apache-2.0"`
- **說明**: 有效的 SPDX 許可證標識符。

### license.name

- **類型**: `string`
- **範例**: `"Acme Software License"`
- **說明**: 許可證的名稱。可以包括商業或專有許可證的名稱，或 SPDX 未定義的開源許可證。

### license.acknowledgement

區分聲明的許可證和已結論的許可證。

| 值 | 說明 |
|---|---|
| `declared` | 聲明的許可證代表作者關於其代碼許可條款的初始意圖 |
| `concluded` | 已結論的許可證是經過驗證和確認的 |

### license.text

包含許可證文本內容的可選方式。

```json
{
  "text": {
    "contentType": "text/plain",
    "encoding": "base64",
    "content": "..."
  }
}
```

### license.url

- **類型**: `string`
- **範例**: `"https://www.apache.org/licenses/LICENSE-2.0.txt"`
- **說明**: 許可證文件的 URL。

### license.licensing

描述許可方/被許可方、許可證類型、續訂和到期日期等詳細信息。

```json
{
  "licensing": {
    "altIds": ["LIC-001", "LIC-002"],
    "licensor": {
      "organization": {...},
      "individual": {...}
    },
    "licensee": {
      "organization": {...},
      "individual": {...}
    },
    "purchaser": {
      "organization": {...},
      "individual": {...}
    },
    "purchaseOrder": "PO-12345",
    "licenseTypes": ["perpetual"],
    "lastRenewal": "2024-01-01T00:00:00Z",
    "expiration": "2025-01-01T00:00:00Z"
  }
}
```

#### licenseTypes

| 值 | 說明 |
|---|---|
| `academic` | 僅用於教育或研究目的的許可證 |
| `appliance` | 涵蓋嵌入特定硬件中使用的軟件的許可證 |
| `client-access` | 客戶端訪問許可證 (CAL) |
| `concurrent-user` | 並發用戶許可證（浮動許可證） |
| `core-points` | 按處理器核心點數計算的許可證 |
| `custom-metric` | 按非標準指標計量的許可證 |
| `device` | 按設備數量計算的許可證 |
| `evaluation` | 試用許可證 |
| `named-user` | 命名用戶許可證 |
| `node-locked` | 節點鎖定許可證 |
| `oem` | OEM 許可證 |
| `perpetual` | 永久許可證 |
| `processor-points` | 按處理器點數計算的許可證 |
| `subscription` | 訂閱許可證 |
| `user` | 用戶許可證 |
| `other` | 其他類型 |

### SPDX License Expression

SPDX 許可證表達式的元組。

```json
{
  "expression": "Apache-2.0 AND (MIT OR GPL-2.0-only)"
}
```

```json
{
  "expression": "GPL-3.0-only WITH Classpath-exception-2.0"
}
```

---

## External References（外部引用）

外部引用提供記錄可能相關但未包含在 BOM 中的系統、網站和信息的方式。

### externalReference.url

- **類型**: `string`
- **格式**: URI
- **說明**: 外部引用的 URI（URL 或 URN）。

#### BOM-Link 格式

```
# 引用另一個 BOM 文檔
^urn:cdx:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/[1-9][0-9]*$

# 引用 BOM 文檔中的元素
^urn:cdx:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/[1-9][0-9]*#.+$
```

### externalReference.comment

- **類型**: `string`
- **說明**: 描述外部引用的可選註釋。

### externalReference.type

| 值 | 說明 |
|---|---|
| `vcs` | 版本控制系統 |
| `issue-tracker` | 問題或缺陷跟蹤系統，或 ALM 系統 |
| `website` | 網站 |
| `advisories` | 安全公告 |
| `bom` | 物料清單（SBOM、OBOM、HBOM、SaaSBOM 等） |
| `mailing-list` | 郵件列表或討論組 |
| `social` | 社交媒體帳戶 |
| `chat` | 實時聊天平台 |
| `documentation` | 文檔、指南或操作說明 |
| `support` | 社區或商業支持 |
| `source-distribution` | 可獲取源代碼分發包的位置 |
| `distribution` | 直接或存儲庫下載位置 |
| `distribution-intake` | 組件發布到的位置 |
| `license` | 許可證文件的引用 |
| `build-meta` | 構建系統特定的元文件 |
| `build-system` | 自動化構建系統的引用 |
| `release-notes` | 發布說明的引用 |
| `security-contact` | 安全事件聯繫方式 |
| `model-card` | 機器學習模型卡 |
| `log` | 日誌記錄 |
| `configuration` | 配置參數或設置 |
| `evidence` | 用於證實聲明的信息 |
| `formulation` | 描述組件或服務如何製造或部署 |
| `attestation` | 包含事實、證據或證詞的聲明 |
| `threat-model` | 威脅模型 |
| `adversary-model` | 對手模型 |
| `risk-assessment` | 風險評估 |
| `vulnerability-assertion` | 漏洞披露報告 (VDR) |
| `exploitability-statement` | 漏洞可利用性交換 (VEX) |
| `pentest-report` | 滲透測試報告 |
| `static-analysis-report` | 靜態分析報告 |
| `dynamic-analysis-report` | 動態分析報告 |
| `runtime-analysis-report` | 運行時分析報告 |
| `component-analysis-report` | 組件分析報告 |
| `maturity-report` | 成熟度報告 |
| `certification-report` | 認證報告 |
| `codified-infrastructure` | 基礎設施即代碼 |
| `quality-metrics` | 質量指標 |
| `poam` | 行動計劃和里程碑 (POA&M) |
| `electronic-signature` | 電子簽名 |
| `digital-signature` | 數字簽名 |
| `rfc-9116` | RFC-9116 合規文檔 |
| `other` | 其他類型 |

### externalReference.hashes

外部引用的哈希值（如適用）。

---

## Organization（組織）

### organization.bom-ref

- **類型**: `string`
- **最小長度**: 1
- **說明**: 可選標識符，用於在 BOM 的其他地方引用該組織。

### organization.name

- **類型**: `string`
- **範例**: `"Example Inc."`
- **說明**: 組織的名稱。

### organization.url

- **類型**: `array`
- **範例**: `["https://example.com"]`
- **說明**: 組織的 URL。允許多個 URL。

### organization.contact

組織中的聯繫人。允許多個聯繫人。

```json
{
  "contact": [
    {
      "bom-ref": "contact-001",
      "name": "Contact name",
      "email": "contact@example.com",
      "phone": "800-555-1212"
    }
  ]
}
```

### organization.address

組織的物理地址（位置）。

```json
{
  "address": {
    "bom-ref": "address-001",
    "country": "United States",
    "region": "Texas",
    "locality": "Austin",
    "postOfficeBoxNumber": "901",
    "postalCode": "78758",
    "streetAddress": "100 Main Street"
  }
}
```

---

## Hash（哈希）

### hash.alg

哈希算法。

| 算法 | 說明 |
|---|---|
| `MD5` | MD5 哈希算法 |
| `SHA-1` | SHA-1 哈希算法 |
| `SHA-256` | SHA-256 哈希算法 |
| `SHA-384` | SHA-384 哈希算法 |
| `SHA-512` | SHA-512 哈希算法 |
| `SHA3-256` | SHA3-256 哈希算法 |
| `SHA3-384` | SHA3-384 哈希算法 |
| `SHA3-512` | SHA3-512 哈希算法 |
| `BLAKE2b-256` | BLAKE2b-256 哈希算法 |
| `BLAKE2b-384` | BLAKE2b-384 哈希算法 |
| `BLAKE2b-512` | BLAKE2b-512 哈希算法 |
| `BLAKE3` | BLAKE3 哈希算法 |

### hash.content

- **類型**: `string`
- **正則表達式**: `^([a-fA-F0-9]{32}|[a-fA-F0-9]{40}|[a-fA-F0-9]{64}|[a-fA-F0-9]{96}|[a-fA-F0-9]{128})$`
- **範例**: `"3942447fac867ae5cdb3229b658f4d48"`
- **說明**: 哈希的值。

---

## Attachment（附件）

### attachment.contentType

- **類型**: `string`
- **範例**: `"text/plain"`, `"application/json"`, `"image/png"`
- **說明**: 指定附加數據的格式和性質。參見 RFC 2045 section 5.1。

### attachment.encoding

| 值 | 說明 |
|---|---|
| `base64` | Base64 是一種二進制到文本的編碼方案 |

### attachment.content

- **類型**: `string`
- **說明**: 附件數據。應採用輸入驗證和消毒等主動控制措施以防止濫用。

---

## Issue（問題）

已解決的單個問題。

### issue.type

| 值 | 說明 |
|---|---|
| `defect` | 軟件中的故障、缺陷或錯誤 |
| `enhancement` | 軟件中的新功能或行為 |
| `security` | 影響安全的特殊類型缺陷 |

### issue.id

- **類型**: `string`
- **說明**: 問題源分配的問題標識符。

### issue.name

- **類型**: `string`
- **說明**: 問題的名稱。

### issue.description

- **類型**: `string`
- **說明**: 問題的描述。

### issue.source

問題記錄的來源。

```json
{
  "source": {
    "name": "National Vulnerability Database",
    "url": "https://nvd.nist.gov/vuln/detail/CVE-2021-44228"
  }
}
```

### issue.references

- **類型**: `array`
- **範例**: `["https://example.com"]`
- **說明**: 參考 URL 的集合。

---

## Properties（屬性）

提供在名稱-值存儲中記錄屬性的能力。這提供了靈活性，可以包含標準中未正式支持的數據，而無需使用額外的命名空間或創建擴展。

```json
{
  "properties": [
    {
      "name": "internal:team",
      "value": "security"
    },
    {
      "name": "internal:priority",
      "value": "high"
    }
  ]
}
```

### property.name

- **類型**: `string`
- **說明**: 屬性的名稱。允許重複名稱，每個可能具有不同的值。建議將對公眾有興趣的屬性名稱註冊到 [CycloneDX Property Taxonomy](https://github.com/CycloneDX/cyclonedx-property-taxonomy)。

### property.value

- **類型**: `string`
- **說明**: 屬性的值。

---

## Cryptographic Assets（加密資產）

加密資產具有唯一定義它們並使其可操作以進行進一步推理的屬性。

### cryptoProperties.assetType

| 值 | 說明 |
|---|---|
| `algorithm` | 通常用於數據加密、認證和數字簽名的數學函數 |
| `certificate` | 用於提供身份或驗證公鑰的電子文檔 |
| `protocol` | 一組管理相互行為和通信的規則和指南 |
| `related-crypto-material` | 與算法、證書和協議相關的其他加密資產 |

### algorithmProperties

特定於加密算法的附加屬性。

#### primitive（加密原語）

| 值 | 說明 |
|---|---|
| `drbg` | 確定性隨機位生成器 |
| `mac` | 消息認證碼 |
| `block-cipher` | 分組密碼 |
| `stream-cipher` | 流密碼 |
| `signature` | 簽名 |
| `hash` | 哈希函數 |
| `pke` | 公鑰加密 |
| `xof` | 可擴展輸出函數 |
| `kdf` | 密鑰派生函數 |
| `key-agree` | 密鑰協商 |
| `kem` | 密鑰封裝機制 |
| `ae` | 認證加密 |
| `combiner` | 組合器 |
| `other` | 其他原語類型 |
| `unknown` | 未知原語 |

#### parameterSetIdentifier

- **類型**: `string`
- **說明**: 加密算法的參數集標識符。例如：AES128 中的 '128' 標識位密鑰長度，SHA256 中的 '256' 標識摘要長度。

#### curve

- **類型**: `string`
- **說明**: 使用的特定底層橢圓曲線 (EC) 定義。建議使用 https://neuromancer.sk/std/ 定義的曲線名稱。

#### executionEnvironment

| 值 | 說明 |
|---|---|
| `software-plain-ram` | 在未加密 RAM 中運行的軟件實現 |
| `software-encrypted-ram` | 在加密 RAM 中運行的軟件實現 |
| `software-tee` | 在可信執行環境中運行的軟件實現 |
| `hardware` | 硬件實現 |
| `other` | 其他實現環境 |
| `unknown` | 未知執行環境 |

#### implementationPlatform

- **類型**: `string`
- **說明**: 實現算法的目標平台。可以是 'generic'（運行在任何平台上）或特定平台。

#### certificationLevel

加密算法實現獲得的認證。

| 值 | 說明 |
|---|---|
| `none` | 未獲得認證 |
| `fips140-1-l1` 到 `fips140-1-l4` | FIPS 140-1 1-4 級 |
| `fips140-2-l1` 到 `fips140-2-l4` | FIPS 140-2 1-4 級 |
| `fips140-3-l1` 到 `fips140-3-l4` | FIPS 140-3 1-4 級 |
| `cc-eal1` 到 `cc-eal7` | Common Criteria EAL 1-7 |
| `cc-eal1+` 到 `cc-eal7+` | Common Criteria EAL 1-7（增強） |
| `other` | 其他認證 |
| `unknown` | 認證級別未知 |

#### mode

加密算法（分組密碼）使用的操作模式。

| 值 | 說明 |
|---|---|
| `cbc` | 密碼分組鏈接 |
| `ecb` | 電子密碼本 |
| `ccm` | 帶密碼分組鏈接消息認證碼的計數器 |
| `gcm` | Galois/計數器 |
| `cfb` | 密碼反饋 |
| `ofb` | 輸出反饋 |
| `ctr` | 計數器 |
| `other` | 其他操作模式 |
| `unknown` | 操作模式未知 |

#### padding

加密算法使用的填充方案。

| 值 | 說明 |
|---|---|
| `pkcs5` | PKCS #5 |
| `pkcs7` | PKCS #7 |
| `pkcs1v15` | PKCS #1 v1.5 |
| `oaep` | 最優非對稱加密填充 |
| `raw` | 無填充 |
| `other` | 其他填充方案 |
| `unknown` | 填充方案未知 |

#### cryptoFunctions

加密資產執行的加密功能。

| 值 | 說明 |
|---|---|
| `generate` | 生成 |
| `keygen` | 密鑰生成 |
| `encrypt` | 加密 |
| `decrypt` | 解密 |
| `digest` | 摘要 |
| `tag` | 標記 |
| `keyderive` | 密鑰派生 |
| `sign` | 簽名 |
| `verify` | 驗證 |
| `encapsulate` | 封裝 |
| `decapsulate` | 解封裝 |
| `other` | 其他 |
| `unknown` | 未知 |

### certificateProperties

特定於證書的附加屬性。

```json
{
  "certificateProperties": {
    "subjectName": "CN=example.com",
    "issuerName": "CN=Example CA",
    "notValidBefore": "2024-01-01T00:00:00Z",
    "notValidAfter": "2025-01-01T00:00:00Z",
    "signatureAlgorithmRef": "algorithm-ref-001",
    "subjectPublicKeyRef": "key-ref-001",
    "certificateFormat": "X.509",
    "certificateExtension": "crt"
  }
}
```

### protocolProperties

特定於協議的附加屬性。

```json
{
  "protocolProperties": {
    "type": "tls",
    "version": "1.3",
    "cipherSuites": [
      {
        "name": "TLS_AES_256_GCM_SHA384",
        "algorithms": ["aes-256-gcm", "sha-384"],
        "identifiers": ["0x1302"]
      }
    ]
  }
}
```

#### protocol.type

| 值 | 說明 |
|---|---|
| `tls` | 傳輸層安全 |
| `ssh` | 安全外殼 |
| `ipsec` | IP 安全 |
| `ike` | 互聯網密鑰交換 |
| `sstp` | 安全套接字隧道協議 |
| `wpa` | Wi-Fi 保護訪問 |
| `other` | 其他協議類型 |
| `unknown` | 協議類型未知 |

### relatedCryptoMaterialProperties

與算法、證書和協議相關的其他加密資產屬性。

```json
{
  "relatedCryptoMaterialProperties": {
    "type": "private-key",
    "id": "key-001",
    "state": "active",
    "algorithmRef": "algorithm-ref-001",
    "creationDate": "2024-01-01T00:00:00Z",
    "activationDate": "2024-01-01T00:00:00Z",
    "updateDate": "2024-06-01T00:00:00Z",
    "expirationDate": "2025-01-01T00:00:00Z",
    "value": "...",
    "size": 256,
    "format": "PEM",
    "securedBy": {
      "mechanism": "Hardware Security Module",
      "algorithmRef": "algorithm-ref-002"
    }
  }
}
```

#### relatedCryptoMaterial.type

| 值 | 說明 |
|---|---|
| `private-key` | 私鑰 |
| `public-key` | 公鑰 |
| `secret-key` | 密鑰 |
| `key` | 通用密鑰 |
| `ciphertext` | 密文 |
| `signature` | 簽名 |
| `digest` | 摘要 |
| `initialization-vector` | 初始化向量 |
| `nonce` | 隨機數 |
| `seed` | 種子 |
| `salt` | 鹽 |
| `shared-secret` | 共享密鑰 |
| `tag` | 標記 |
| `additional-data` | 附加數據 |
| `password` | 密碼 |
| `credential` | 憑證 |
| `token` | 令牌 |
| `other` | 其他類型 |
| `unknown` | 類型未知 |

#### relatedCryptoMaterial.state

| 值 | 說明 |
|---|---|
| `pre-activation` | 預激活 |
| `active` | 激活 |
| `suspended` | 暫停 |
| `deactivated` | 停用 |
| `compromised` | 已洩露 |
| `destroyed` | 已銷毀 |

### oid

- **類型**: `string`
- **說明**: 對象標識符 (OID)，如 IANA 或其他來源註冊表中定義的那樣。

---

## Machine Learning（機器學習）

### modelCard

模型卡描述機器學習模型的預期用途和潛在限制，包括偏見和倫理考慮。

#### modelParameters

模型構建的超參數。

```json
{
  "modelParameters": {
    "approach": {
      "type": "supervised"
    },
    "task": "classification",
    "architectureFamily": "transformer",
    "modelArchitecture": "BERT",
    "datasets": [...],
    "inputs": [{"format": "text"}],
    "outputs": [{"format": "label"}]
  }
}
```

##### approach.type（學習類型）

| 值 | 說明 |
|---|---|
| `supervised` | 監督式機器學習 |
| `unsupervised` | 非監督式機器學習 |
| `reinforcement-learning` | 強化學習 |
| `semi-supervised` | 半監督式機器學習 |
| `self-supervised` | 自監督式機器學習 |

##### dataFormat（輸入/輸出數據格式）

| 值 | 說明 |
|---|---|
| `string` | 字符串 |
| `image` | 圖像 |
| `time-series` | 時間序列 |
| `tabular` | 表格數據 |
| `graph` | 圖數據 |
| `audio` | 音頻 |
| `video` | 視頻 |
| `other` | 其他 |
| `unknown` | 未知 |

#### quantitativeAnalysis

模型的定量分析。

```json
{
  "quantitativeAnalysis": {
    "performanceMetrics": [
      {
        "type": "accuracy",
        "value": "0.95",
        "slice": "overall",
        "confidenceInterval": {
          "lowerBound": "0.93",
          "upperBound": "0.97"
        }
      }
    ],
    "graphics": {
      "description": "Performance metrics visualization",
      "collection": [
        {
          "name": "Confusion Matrix",
          "image": {
            "contentType": "image/png",
            "encoding": "base64",
            "content": "..."
          }
        }
      ]
    }
  }
}
```

#### considerations

關於模型構建、訓練和應用的考慮。

```json
{
  "considerations": {
    "users": ["Data scientists", "ML engineers"],
    "useCases": ["Text classification", "Sentiment analysis"],
    "technicalLimitations": ["May not perform well on short texts"],
    "performanceTradeoffs": ["Accuracy vs. inference speed"],
    "ethicalConsiderations": [
      {
        "name": "Bias in training data",
        "mitigationStrategy": "Use diverse training datasets"
      }
    ],
    "fairnessAssessments": [
      {
        "groupAtRisk": "Non-English speakers",
        "benefits": "Improved accessibility",
        "harms": "Lower accuracy for non-English text",
        "mitigationStrategy": "Include multilingual training data"
      }
    ],
    "environmentalConsiderations": {
      "energyConsumptions": [...],
      "properties": [...]
    }
  }
}
```

#### environmentalConsiderations.energyConsumptions

能源消耗信息。

```json
{
  "energyConsumptions": [
    {
      "activity": "training",
      "energyProviders": [
        {
          "bom-ref": "provider-001",
          "description": "Cloud data center",
          "organization": {...},
          "energySource": "solar",
          "energyProvided": {
            "value": 1000,
            "unit": "kWh"
          }
        }
      ],
      "activityEnergyCost": {
        "value": 500,
        "unit": "kWh"
      },
      "co2CostEquivalent": {
        "value": 0.5,
        "unit": "tCO2eq"
      },
      "co2CostOffset": {
        "value": 0.1,
        "unit": "tCO2eq"
      }
    }
  ]
}
```

##### activity（活動類型）

| 值 | 說明 |
|---|---|
| `design` | 模型設計 |
| `data-collection` | 數據收集 |
| `data-preparation` | 數據準備 |
| `training` | 訓練 |
| `fine-tuning` | 微調 |
| `validation` | 驗證 |
| `deployment` | 部署 |
| `inference` | 推理 |
| `other` | 其他 |

##### energySource（能源來源）

| 值 | 說明 |
|---|---|
| `coal` | 煤炭 |
| `oil` | 石油 |
| `natural-gas` | 天然氣 |
| `nuclear` | 核能 |
| `wind` | 風能 |
| `solar` | 太陽能 |
| `geothermal` | 地熱 |
| `hydropower` | 水力 |
| `biofuel` | 生物燃料 |
| `unknown` | 未知 |
| `other` | 其他 |

---

## Data（數據）

### componentData

用於 `data` 類型組件的數據對象。

```json
{
  "data": {
    "bom-ref": "data-001",
    "type": "dataset",
    "name": "Training Dataset",
    "contents": {
      "attachment": {
        "contentType": "application/json",
        "encoding": "base64",
        "content": "..."
      },
      "url": "https://example.com/dataset.json",
      "properties": [
        {
          "name": "size",
          "value": "10GB"
        }
      ]
    },
    "classification": "confidential",
    "sensitiveData": ["PII", "financial data"],
    "graphics": {...},
    "description": "Dataset used for model training",
    "governance": {
      "custodians": [...],
      "stewards": [...],
      "owners": [...]
    }
  }
}
```

### componentData.type

| 值 | 說明 |
|---|---|
| `source-code` | 任何類型的代碼、代碼片段或數據即代碼 |
| `configuration` | 可能被其他組件使用的參數或設置 |
| `dataset` | 數據集合 |
| `definition` | 可用於創建所定義內容的新實例的數據 |
| `other` | 不符合現有定義的任何其他類型數據 |

### dataGovernance

數據治理捕獲有關數據所有權、管理和保管的信息。

```json
{
  "governance": {
    "custodians": [
      {
        "organization": {...},
        "contact": {...}
      }
    ],
    "stewards": [
      {
        "organization": {...},
        "contact": {...}
      }
    ],
    "owners": [
      {
        "organization": {...},
        "contact": {...}
      }
    ]
  }
}
```

- **custodians（保管人）**: 負責數據的安全保管、傳輸和存儲。
- **stewards（管理人）**: 負責數據內容、上下文和相關業務規則。
- **owners（所有者）**: 關注數據的風險和適當訪問。

---

## Graphics（圖形）

代表各種測量的圖形集合。

```json
{
  "graphics": {
    "description": "Performance visualization",
    "collection": [
      {
        "name": "Accuracy over time",
        "image": {
          "contentType": "image/png",
          "encoding": "base64",
          "content": "..."
        }
      }
    ]
  }
}
```

---

## 完整 BOM 範例

```json
{
  "bomFormat": "CycloneDX",
  "specVersion": "1.6",
  "serialNumber": "urn:uuid:3e671687-395b-41f5-a30f-a58921a69b79",
  "version": 1,
  "metadata": {
    "timestamp": "2024-01-15T10:30:00Z",
    "lifecycles": [
      {
        "phase": "build"
      }
    ],
    "tools": {
      "components": [
        {
          "type": "application",
          "name": "cyclonedx-cli",
          "version": "1.0.0"
        }
      ]
    },
    "component": {
      "type": "application",
      "name": "My Application",
      "version": "1.0.0"
    }
  },
  "components": [
    {
      "type": "library",
      "bom-ref": "pkg:npm/lodash@4.17.21",
      "name": "lodash",
      "version": "4.17.21",
      "purl": "pkg:npm/lodash@4.17.21",
      "licenses": [
        {
          "license": {
            "id": "MIT"
          }
        }
      ],
      "hashes": [
        {
          "alg": "SHA-256",
          "content": "..."
        }
      ]
    }
  ],
  "dependencies": [
    {
      "ref": "pkg:npm/my-app@1.0.0",
      "dependsOn": [
        "pkg:npm/lodash@4.17.21"
      ]
    }
  ]
}
```

---

## 參考資源

- **官方規範**: https://cyclonedx.org/docs/1.6/json/
- **JSON Schema**: https://cyclonedx.org/schema/bom-1.6.schema.json
- **GitHub**: https://github.com/CycloneDX/specification
- **Property Taxonomy**: https://github.com/CycloneDX/cyclonedx-property-taxonomy
- **SPDX License List**: https://spdx.org/licenses/
- **Package URL (purl)**: https://github.com/package-url/purl-spec
- **CPE**: https://nvd.nist.gov/products/cpe
- **BOM-Link**: https://cyclonedx.org/capabilities/bomlink/

---

*本文檔基於 CycloneDX v1.6 JSON Reference 規範生成。*
