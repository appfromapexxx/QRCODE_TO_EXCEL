# QRCODE_TO_EXCEL

自助洗衣店設備 QR Code 生成器 — 快速建立設備資訊並輸出 Excel 表單

---

## 📋 功能介紹

這是一個專為自助洗衣店設計的管理工具：

- 📝 輸入店名與最多 4 台設備資訊（編號、代號、使用時間、價格）
- 🔲 根據設備代號自動生成 QR Code
- 📊 將資料與 QR Code 整合輸出為 Excel 檔案下載

---

## 🛠️ 技術棧

| 類別 | 技術 |
|------|------|
| 後端框架 | Flask |
| 表單處理 | Flask-WTF / WTForms |
| 前端樣式 | Flask-Bootstrap |
| QR Code 生成 | qrcode |
| Excel 處理 | openpyxl |
| 部署 | Gunicorn |

---

## 🚀 本地執行

### 1. 安裝 uv（如尚未安裝）

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. 安裝依賴

```bash
uv sync
```

### 3. 設定環境變數（可選）

```bash
export SECRET_KEY="your-secret-key-here"
export FLASK_DEBUG="true"  # 開發模式
```

### 4. 啟動伺服器

```bash
uv run python main.py
```

### 5. 開啟瀏覽器

前往 [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 📖 使用說明

1. **輸入店名**：例如「華盛頓自助洗」
2. **填寫設備資訊**：
   - 設備編號（如：洗1、烘2）
   - 設備代號（將轉為 QR Code）
   - 使用時間（分鐘）
   - 價格（元）
3. **點擊「輸出 EXCEL」按鈕**
4. **下載檔案**：系統自動產生含 QR Code 的 Excel 檔案

---

## 🔐 環境變數

| 變數名稱 | 說明 | 預設值 |
|----------|------|--------|
| `SECRET_KEY` | Flask 密鑰，用於 CSRF 保護 | 隨機生成 |
| `FLASK_DEBUG` | 是否開啟 debug 模式 | `false` |

> ⚠️ **正式環境請務必設定 `SECRET_KEY`**，避免使用隨機生成的密鑰導致 session 失效。

---

## 📁 專案結構

```
QRCODE_TO_EXCEL/
├── main.py              # Flask 主程式
├── model.py             # WTForms 表單定義
├── templates/
│   └── registration.html  # 前端表單頁面
├── result.xlsx          # Excel 範本
├── pyproject.toml       # 專案設定（uv）
├── Procfile             # 部署設定
└── README.md
```

---

## 📝 License

MIT License
