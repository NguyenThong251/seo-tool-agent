# Hướng Dẫn Setup SEO Machine (Tổng Hợp)

Tài liệu này gộp chung toàn bộ phần setup quan trọng:

- Setup commands/agents/skills
- Setup môi trường Python
- Setup `.env` và API keys
- Setup data sources
- Setup Google Cloud OAuth cho GA4 + GSC
- Setup WordPress publish

---

## 0) Cài Đặt Môi Trường Ban Đầu (1 lần duy nhất)

### Yêu cầu

- Node.js >= 18
- Python >= 3.10
- Claude Code đã cài:

```bash
npm install -g @anthropic-ai/claude-code
```

- Anthropic API key đã set:

```bash
# macOS / Linux
export ANTHROPIC_API_KEY=sk-...

# Windows PowerShell
$env:ANTHROPIC_API_KEY="sk-..."
```

### Cài marketingskills (dùng toàn cục ở mọi project)

```bash
# Cài tất cả marketing skills
npx skills add coreyhaines31/marketingskills

# Hoặc cài theo nhóm cụ thể
npx skills add coreyhaines31/marketingskills --skill page-cro copywriting research

# Kiểm tra danh sách
npx skills add coreyhaines31/marketingskills --list

or

# Add the marketplace

/plugin marketplace add coreyhaines31/marketingskills

# Install all marketing skills

/plugin install marketing-skills
```

Theo playbook, skills sẽ cài vào `.agents/skills/` và symlink vào `.claude/skills/`.

### Cài claude-seo (dùng global)

```bash
# macOS / Linux
git clone --depth 1 https://github.com/AgriciDaniel/claude-seo.git
bash claude-seo/install.sh

# Windows PowerShell
git clone --depth 1 https://github.com/AgriciDaniel/claude-seo.git
powershell -ExecutionPolicy Bypass -File claude-seo\install.ps1

# Hoặc qua Claude Code plugin
/plugin marketplace add AgriciDaniel/claude-seo
/plugin install claude-seo@AgriciDaniel-claude-seo

Cách 1: Dùng script PowerShell có sẵn trong repo
powershellgit clone --depth 1 https://github.com/AgriciDaniel/claude-seo.git
powershell -ExecutionPolicy Bypass -File claude-seo\install.ps1
Nếu bạn đã clone rồi (vì bạn đang ở trong thư mục D:\seo-skills\claude-seo):
powershellpowershell -ExecutionPolicy Bypass -File install.ps1

Cách 2: Dùng Git Bash thay vì PowerShell
Nếu bạn có Git for Windows cài rồi, mở Git Bash (không phải PowerShell) rồi chạy:
bashbash install.sh

```

Sau khi cài, skills thường nằm ở:

- `~/.claude/skills/seo/`
- `~/.claude/skills/seo-*/`

### Cài seomachine workspace cho từng business

```bash
git clone https://github.com/TheCraigHewitt/seomachine.git my-business-content
cd my-business-content
pip install -r data_sources/requirements.txt
```

---

## 1) Setup Commands, Agents, Skills

Repo đã có sẵn cấu trúc:

- `../.claude/commands/`
- `../.claude/agents/`
- `../.claude/skills/`

Bạn không cần cài thêm package riêng cho skills.  
Chỉ cần đảm bảo mở đúng workspace `seomachine` để agent đọc đúng context.

---

## 2) Setup Môi Trường Python

Khuyến nghị dùng virtual environment tên `venv` (đồng bộ cách chạy agent/script):

```bash
# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r data_sources/requirements.txt
```

Nếu bạn dùng Git Bash (Windows), lệnh activate là:

```bash
source venv/Scripts/activate
```

> Lưu ý: thường bị gõ nhầm `actiavte`; đúng là `activate`.

### Giải thích requirements để tránh cài sai

- Tài liệu chuẩn của dự án dùng trực tiếp:
  - `data_sources/requirements.txt`
- Lý do:
  - engine chính đang chạy quanh các module trong `data_sources/modules`
  - cài đúng tập package cần thiết cho GA4, GSC, SEO provider, WordPress publisher
- Không cần tạo thêm `requirements.txt` ở ngoài để vận hành luồng chính.

### Quy trình chuẩn để chạy work ổn định

1. `python -m venv venv`
2. Activate môi trường (`.\venv\Scripts\Activate.ps1` hoặc `source venv/Scripts/activate`)
3. `pip install -r data_sources/requirements.txt`
4. Chạy script/test/command trong cùng terminal đã activate

---

## 3) Setup `.env` và API Keys

Tạo `.env`:

```bash
cp .env.example .env
```

Các biến quan trọng:

- `SEO_DATA_PROVIDER`: `searxng` hoặc `serpapi`
- `SEARXNG_BASE_URL`: URL SearXNG self-host
- `SERPAPI_API_KEY`: key từ [SerpAPI](https://serpapi.com/)
- `WORDPRESS_URL`, `WORDPRESS_USERNAME`, `WORDPRESS_APP_PASSWORD`

Ví dụ:

```env
SEO_DATA_PROVIDER=searxng
SEARXNG_BASE_URL=https://search.domain.com
SEARXNG_LANGUAGE=vi
SEARXNG_SAFESEARCH=0
SEARXNG_TIMEOUT=20
SEARXNG_RATE_LIMIT=1
SEO_PROVIDER_RETRIES=2
```

---

## 4) Setup Data Sources

### 4.1 SEO Provider

#### Option A: SearXNG (khuyến nghị tiết kiệm chi phí)

- Tự host SearXNG
- Bật JSON endpoint: `/search?q=...&format=json`
- Set:
  - `SEO_DATA_PROVIDER=searxng`
  - `SEARXNG_BASE_URL=...`

#### Option B: SerpAPI

- Tạo account tại [SerpAPI](https://serpapi.com/)
- Lấy API key trong dashboard
- Set:
  - `SEO_DATA_PROVIDER=serpapi`
  - `SERPAPI_API_KEY=...`

---

## 5) Google Cloud OAuth cho GA4 + GSC

## 5.1 Tạo project và bật API

Trong [Google Cloud Console](https://console.cloud.google.com/):

1. Tạo/chọn project
2. Enable:
   - `Google Analytics Data API`
   - `Google Search Console API`

## 5.2 Tạo OAuth Consent Screen

Vào `APIs & Services` -> `OAuth consent screen`:

1. Chọn `External`
2. Điền app info
3. Add scopes:
   - `https://www.googleapis.com/auth/analytics.readonly`
   - `https://www.googleapis.com/auth/webmasters.readonly`
4. Add test users

## 5.3 Tạo OAuth Client ID (rất quan trọng phần URL)

Vào `APIs & Services` -> `Credentials` -> `Create Credentials` -> `OAuth client ID`.

### Cách 1 (khuyên dùng): Desktop app

- Chọn `Desktop app`
- Không cần điền Redirect URI thủ công
- Download JSON về:
  - `../credentials/oauth-client.json`

### Cách 2: Web application (nếu bắt buộc dùng callback URL tự khai báo)

Bạn phải thêm đầy đủ `Authorized redirect URIs` như:

- `http://localhost`
- `http://localhost:8080/`
- `http://127.0.0.1`
- `http://127.0.0.1:8080/`

Nếu thiếu URI phù hợp runtime sẽ lỗi: `redirect_uri_mismatch`.

## 5.4 Cấp quyền GA4/GSC cho tài khoản đăng nhập OAuth

Email Google dùng để login OAuth phải có quyền:

- GA4: Viewer/Analyst
- GSC: Full permission

## 5.5 Cấu hình `.env` cho OAuth

```env
GOOGLE_AUTH_MODE=oauth
GOOGLE_OAUTH_CLIENT_SECRETS=./credentials/oauth-client.json
GOOGLE_OAUTH_TOKEN_PATH=./credentials/oauth-token.json

GA4_PROPERTY_ID=your_property_id
GSC_SITE_URL=https://yourdomain.com/
```

Lần chạy đầu sẽ mở browser để xác thực và tạo `oauth-token.json`.

---

## 6) Setup WordPress Publish

### 6.1 Plugin/REST support

Dùng file trong `../wordpress/` để expose SEO fields qua REST API:

- `seo-machine-seo-rest.php` (khuyến nghị, dạng MU plugin)
- hoặc `functions-snippet.php` (nếu dùng theme/plugin snippets)

### 6.2 Tạo Application Password

Trong WordPress admin:

1. User Profile
2. Application Passwords
3. Tạo password cho SEO Machine

### 6.3 Cấu hình `.env`

```env
WORDPRESS_URL=https://yourdomain.com
WORDPRESS_USERNAME=your_user
WORDPRESS_APP_PASSWORD=xxxx xxxx xxxx xxxx
```

---

## 7) Kiểm Tra Sau Setup

### Test SEO provider

```bash
$env:PYTHONIOENCODING='utf-8'; python test_dataforseo.py
```

### Test GA4/GSC

```bash
python data_sources/modules/google_analytics.py
python data_sources/modules/google_search_console.py
```

Nếu lỗi OAuth, kiểm tra lại:

- Consent screen
- Scopes
- Test users
- Redirect URI (nếu dùng Web application)

---

## 8) Thứ Tự Setup Khuyến Nghị

1. Python env + dependencies
2. `.env` + SEO provider (SearXNG/SerpAPI)
3. Test SEO provider pass
4. Setup Google OAuth GA4/GSC
5. Test GA4/GSC pass
6. Setup WordPress publish
7. Hoàn thiện thư mục `../context/`
