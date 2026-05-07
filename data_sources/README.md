# Data Sources

Thư mục này chứa các tích hợp nguồn dữ liệu Analytics và SEO để phục vụ `Performance Agent` và hỗ trợ ra quyết định content strategy dựa trên dữ liệu.

## Tổng Quan

Các data source cung cấp số liệu theo thời gian thực cho:

- **Hiệu suất nội dung**: bài nào kéo traffic và chuyển đổi tốt
- **Cơ hội SEO**: keyword đang ở vị trí 11-20 để đẩy lên trang 1
- **Khoảng trống nội dung**: chủ đề đối thủ có rank nhưng site bạn chưa có
- **Ưu tiên cập nhật**: bài đang giảm traffic hoặc đã lỗi thời

## Nguồn Dữ Liệu Được Hỗ Trợ

### Google Analytics 4 (GA4)
- **Mục đích**: dữ liệu traffic, engagement, conversion
- **Chỉ số chính**:
  - Pageviews/sessions theo trang
  - Thời gian tương tác trung bình
  - Bounce rate và chiều sâu phiên
  - Conversion events
  - Nguồn traffic (organic/direct/referral)

### Google Search Console
- **Mục đích**: dữ liệu hiệu suất tìm kiếm và keyword
- **Chỉ số chính**:
  - Impressions/clicks theo trang
  - Vị trí trung bình theo query
  - CTR
  - Query đang ở vị trí 11-20 (quick wins)
  - Search appearance signals

### SEO Provider (`serpapi` / `searxng`)
- **Mục đích**: dữ liệu SERP để phân tích đối thủ và ranking
- **Chỉ số chính**:
  - Vị trí domain theo keyword
  - Kết quả organic và SERP features
  - Gợi ý keyword/suggestions (tùy provider)

## Cấu Trúc Thư Mục

```text
data_sources/
├── config/                  # Config và env cho data source
│   └── .env.example
├── modules/                 # Python modules tích hợp
│   ├── google_analytics.py
│   ├── google_search_console.py
│   ├── dataforseo.py        # adapter SEO provider (serpapi/searxng)
│   └── data_aggregator.py
├── cache/                   # Cache API responses
└── README.md
```

## Setup

### 1) Tạo virtual environment và cài dependencies

Khuyến nghị dùng `venv` tại root dự án:

```bash
# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r data_sources/requirements.txt
```

Nếu dùng Git Bash:

```bash
source venv/Scripts/activate
pip install -r data_sources/requirements.txt
```

### Vì sao cài trực tiếp `data_sources/requirements.txt`?

- Đây là bộ dependencies chuẩn để chạy các module trong `data_sources/modules`.
- Giảm rủi ro lệch môi trường khi agent chạy các script phân tích.
- Dễ vận hành: chỉ 1 file requirements cho data pipeline.

### 2) (Khuyến nghị) Luôn cài theo file này

```bash
pip install -r data_sources/requirements.txt
```

### 3) Tạo file env cho data source

```bash
cp data_sources/config/.env.example data_sources/config/.env
```

Ví dụ cấu hình:

```env
# Google
GA4_PROPERTY_ID=123456789
GA4_CREDENTIALS_PATH=./credentials/ga4-credentials.json
GSC_SITE_URL=https://yourdomain.com/
GSC_CREDENTIALS_PATH=./credentials/gsc-credentials.json

# OAuth (nếu dùng)
GOOGLE_AUTH_MODE=oauth
GOOGLE_OAUTH_CLIENT_SECRETS=./credentials/oauth-client.json
GOOGLE_OAUTH_TOKEN_PATH=./credentials/oauth-token.json

# SEO Provider: auto | serpapi | searxng
SEO_DATA_PROVIDER=auto
SERPAPI_API_KEY=
SEARXNG_BASE_URL=https://search.domain.com
SEARXNG_LANGUAGE=vi
SEARXNG_SAFESEARCH=0
SEARXNG_TIMEOUT=20
SEARXNG_RATE_LIMIT=1
SEO_PROVIDER_RETRIES=2

# Cache
CACHE_ENABLED=true
CACHE_TTL_HOURS=24
```

## Cách Dùng

### Dùng trong Python

#### GA4

```python
from data_sources.modules.google_analytics import GoogleAnalytics

ga = GoogleAnalytics()
top_pages = ga.get_top_pages(days=30, limit=10)
```

#### GSC

```python
from data_sources.modules.google_search_console import GoogleSearchConsole

gsc = GoogleSearchConsole()
quick_wins = gsc.get_quick_wins()
```

#### SEO Provider (`dataforseo.py` adapter)

```python
from data_sources.modules.dataforseo import DataForSEO

seo = DataForSEO()
serp = seo.get_serp_data("huong lieu thuc pham", limit=10)
```

### Dùng qua Claude command

Command ` /performance-review ` sẽ tự động:
1. Lấy dữ liệu từ các nguồn đã cấu hình
2. Phân tích xu hướng
3. Xác định cơ hội ưu tiên
4. Tạo recommendation report

## Data Aggregation

`DataAggregator` gom dữ liệu từ nhiều nguồn về một payload thống nhất để đánh giá:
- page performance
- cơ hội SEO
- ưu tiên nội dung cần xử lý

## Caching

Để giảm chi phí và tránh rate limit:
- cache mặc định 24 giờ
- lưu trong `data_sources/cache/`
- chỉnh bằng `CACHE_TTL_HOURS`

## Bảo Mật

**Không commit credentials lên git**

- `.env` và file JSON credentials phải nằm trong `.gitignore`
- dùng quyền tối thiểu cho tài khoản Google
- xoay vòng credentials định kỳ

## Troubleshooting

### Lỗi xác thực Google
- kiểm tra path credentials
- kiểm tra quyền GA4/GSC cho email dùng auth
- kiểm tra API đã enable trong Google Cloud

### Không có dữ liệu
- kiểm tra date range
- kiểm tra đúng `GA4_PROPERTY_ID` và `GSC_SITE_URL`

### Lỗi provider SEO
- `serpapi`: kiểm tra `SERPAPI_API_KEY`
- `searxng`: kiểm tra `SEARXNG_BASE_URL` và endpoint `format=json`

### Lỗi module
- chạy lại: `pip install -r data_sources/requirements.txt`

## Tài Liệu Tham Khảo

- [Google Analytics Data API docs](https://developers.google.com/analytics/devguides/reporting/data/v1)
- [Google Search Console API docs](https://developers.google.com/webmaster-tools/search-console-api-original)
- [SerpAPI docs](https://serpapi.com/search-api)
- [SearXNG docs](https://docs.searxng.org/)

---

Data sources là nền cho `Performance Agent` để ra quyết định content theo dữ liệu thực tế.
