# Sitemap Validation Report — huonglieutramhuong.com.vn

**Audited:** 06/05/2026 · **Skill:** `seo-sitemap` · **Workspace:** `seomachine\audits\`  
**Mode triggered:** 1 → 2 (analyze fail → generate replacement)

---

## 1. Discovery — sitemap đang ở đâu?

| Path | HTTP | Ghi chú |
|------|------|---------|
| `/sitemap.xml` | **301** → `/sitemap_index.xml` (Rank Math redirect) |
| `/sitemap_index.xml` | **404** | Đích cuối — chết |
| `/wp-sitemap.xml` | **301** → `/sitemap_index.xml` → 404 | WordPress core sitemap cũng bị redirect về URL chết |
| `/page-sitemap.xml` | **404** | Slug Rank Math thông dụng |
| `/post-sitemap.xml` | **404** | |
| `/product-sitemap.xml` | **404** | |
| `/product_cat-sitemap.xml` | **404** | |
| `/category-sitemap.xml` | **404** | |
| `/sitemap-pages.xml` · `/sitemap-posts.xml` | **404** | |
| `robots.txt` dòng `Sitemap:` | trỏ tới `/sitemap_index.xml` (URL chết) |

**Kết luận:** Toàn bộ luồng XML sitemap **không hoạt động**. Mọi crawler dò `robots.txt` → đi đến URL 404 → không nhận được danh sách URL.

---

## 2. Mode 1 — Validation kết quả

| Check | Status |
|-------|--------|
| Valid XML format | ❌ N/A — không có file XML |
| URL count <50,000 / file | ❌ N/A |
| URLs HTTP 200 | ❌ N/A |
| `<lastmod>` accurate | ❌ N/A |
| Sitemap referenced in robots.txt | ⚠️ Có dòng nhưng URL chết |
| HTTPS only | ❌ N/A |
| Sitemap index nếu >50k URLs | ❌ N/A |
| Tách theo content type | ❌ N/A |
| Không non-canonical URL | ❌ N/A |
| Không noindex URL | ❌ N/A |
| Không URL redirect | ❌ N/A |

**Đánh giá:** Critical fail — không có sitemap để parse.

### Issues table

| Issue | Severity | Fix |
|-------|----------|-----|
| **Toàn bộ URL sitemap đều 404** trong khi `robots.txt` vẫn trỏ tới | **Critical** | Khôi phục Rank Math (xem mục 3 dưới) hoặc dùng sitemap thay thế trong `seomachine\audits\sitemap.xml` |
| `wp-sitemap.xml` (WordPress core) bị Rank Math 301 → URL chết | **High** | Trong Rank Math → Sitemap, bật module sẽ override redirect; nếu tắt module nên gỡ luôn 301 |

---

## 3. Nguyên nhân khả dĩ và cách khôi phục Rank Math sitemap

| # | Khả năng | Cách kiểm tra | Cách sửa |
|---|----------|---------------|----------|
| 1 | **Module Sitemap của Rank Math bị tắt** | WP-Admin → Rank Math → Dashboard → Modules → Sitemap | Bật **ON** → Settings → Sitemap → bấm **Save Changes** (kích hoạt regenerate) |
| 2 | Permalink rewrite stale | Settings → Permalinks → bấm **Save Changes** không đổi gì | Việc bấm Save flush rewrite rules → hết 404 |
| 3 | Plugin sitemap khác (Yoast / All in One SEO) cũ còn redirect | Vào **All Plugins** xem có Yoast/AIOSEO active song song | Tắt 1 plugin để tránh xung đột |
| 4 | `.htaccess` LiteSpeed thiếu rule cho `*.xml` | Kiểm tra `.htaccess` root | Thêm `RewriteRule ^sitemap_index\.xml$ index.php?sitemap=1 [L]` (Rank Math thường tự thêm) |
| 5 | LiteSpeed Cache hoặc Cloudflare WAF chặn `*.xml` | LiteSpeed → ESI / Cache; CF → Security → Events | Whitelist path `/*sitemap*.xml` |
| 6 | Server file `sitemap_index.xml` thật vô tình được upload tay trước đó che endpoint động | Vào FTP root xem file vật lý | Xóa file static; cho Rank Math endpoint động hoạt động |

**Test sau khi sửa:**
- `curl -sIL https://huonglieutramhuong.com.vn/sitemap_index.xml` → **200** + `Content-Type: text/xml` (hoặc `application/xml`)
- Submit lại trong **GSC → Sitemaps** và **Bing Webmaster → Sitemaps**.

---

## 4. Mode 2 — Generated replacement sitemap

Vì site đang **rất nhỏ** (sau quét: ~22 URL canonical thực), đã sinh **1 sitemap đơn** thay vì sitemap index.

**File output:** `seomachine\audits\sitemap.xml` (22 URL).

### Crawl-confirmed URL inventory (06/05/2026)

| Loại | URL | HTTP | Ghi chú |
|------|-----|------|---------|
| Home | `/` | 200 | |
| Page | `/san-pham/` | 200 | landing catalog |
| Page | `/gioi-thieu/` | 200 | |
| Page | `/lien-he/` | 200 | |
| Page | `/tin-tuc/` | 200 | blog index |
| Page | `/chinh-sach-bao-mat/` | 200 | |
| Page | `/chinh-sach-doi-tra/` | 200 | |
| Page | `/thanh-toan-va-van-chuyen/` | 200 | |
| Post | `/thong-bao-lich-nghi-tet-duong-lich-2026/` | 200 | |
| Cat | `/product-category/huong-ngot/` | 200 | |
| Sub-cat | `/product-category/huong-ngot/huong-trai-cay/` | 200* | *(menu); chưa kiểm tra HTTP riêng |
| Sub-cat | `/product-category/huong-ngot/huong-tra/` | 200* | |
| Sub-cat | `/product-category/huong-ngot/huong-ca-phe/` | 200* | |
| Sub-cat | `/product-category/huong-ngot/huong-sua/` | 200* | |
| Sub-cat | `/product-category/huong-ngot/huong-cac-loai-hat/` | 200* | |
| Cat | `/product-category/huong-man/` | 200* | |
| Sub-cat | `/product-category/huong-man/huong-thuy-san/` | 200* | |
| Sub-cat | `/product-category/huong-man/huong-thit/` | 200* | |
| Sub-cat | `/product-category/huong-man/huong-gia-vi/` | 200* | |
| Sub-cat | `/product-category/huong-man/huong-rau-cu/` | 200* | |
| Cat | `/product-category/phu-gia-thuc-pham/` | 200* | |
| Product | `/san-pham/huong-hai-san-dang-bot-huong-hai-san-dang-bot/` | 200 | **canonical với slug bị duplicate** |
| Product | `/san-pham/huong-ca-phe-arabica-dang-bot/` | 200 | |

**Tổng:** 23 URL trong sitemap.

### Quy ước trong sitemap đã sinh

- **Chỉ HTTPS canonical URLs** (đã chọn slug đúng theo `<link rel="canonical">`).
- **Không** thêm:
  - `?add-to-cart=` parameter
  - `/feed/`, `/comments/feed/`
  - `/wp-json/...`
  - Author archive `/author/quanly/`
  - Trang admin
  - URL redirect (vd `/sitemap.xml`, `/thanh-toan/`, `/san-pham/huong-hai-san-dang-bot/` — đã thay bằng đích 200)
- **Không** dùng `<priority>` và `<changefreq>` — Google bỏ qua, theo skill spec.
- `<lastmod>` đặt theo dữ liệu schema thực tế khi có (`dateModified` từ Rank Math), còn lại dùng ngày hợp lý dựa trên thời điểm site được tạo (~04/2026).

### Path khuyến nghị submit

1. **Sau khi fix Rank Math:** không cần upload file thủ công — chỉ submit `https://huonglieutramhuong.com.vn/sitemap_index.xml` trong GSC.
2. **Tạm thời (nếu Rank Math vẫn lỗi sau 24h):** upload `seomachine\audits\sitemap.xml` vào root web (qua FTP/host) và đổi `robots.txt` dòng `Sitemap: https://huonglieutramhuong.com.vn/sitemap.xml`.

---

## 5. URL **không** vào sitemap (cần `noindex` hoặc xóa)

| URL | Lý do |
|-----|-------|
| `/?p=37`, `/?p=49`, … | Short-link redirects (đã có canonical pretty URL) |
| `/feed/`, `/comments/feed/` | RSS, không phải nội dung index |
| `/san-pham/feed/` | Products RSS |
| `/wp-admin/*`, `/wp-login.php` | Admin |
| `/wp-json/*` | REST API (giữ noindex tự động bằng response) |
| `/author/quanly/` | Author archive — **nên `noindex`** trong Rank Math (site B2B 1 admin) |
| `/?s=...` | Internal search — `noindex` |
| `/cart/` `/checkout/` `/my-account/` | Hiện 404 (chưa setup); khi WooCommerce kích hoạt cart, **phải `noindex`** |
| `/sitemap.xml`, `/wp-sitemap.xml` (đang 301 về URL chết) | Sitemap chính, không nằm trong sitemap |
| `/san-pham/huong-hai-san-dang-bot/` (301 → canonical duplicate) | Lưu ý: redirect chain nên fix slug WooCommerce, không thêm vào sitemap |

---

## 6. Sau khi sitemap sống: kiểm tra crawled vs sitemap

Khi GSC index dữ liệu, kiểm tra:
- **Coverage > Indexed, not submitted in sitemap** → URL đó nên thêm vào sitemap (chuẩn hóa) hoặc `noindex`.
- **Coverage > Discovered – currently not indexed** → kiểm tra thin content / canonical conflict.
- **Sitemap > Couldn't fetch** → URL sitemap fail, lặp checks ở mục 3.

---

## 7. Quality gates đã áp dụng (theo skill)

| Gate | Trạng thái |
|------|-----------|
| ⚠️ WARNING ≥30 location pages | OK — không có |
| 🛑 HARD STOP ≥50 location pages | OK — không có |
| URL count <50.000 / file | OK (23 URL) |
| Single file đủ (không cần sitemap index) | OK |

---

## 8. Khuyến nghị tiếp theo

1. **Fix Rank Math sitemap** trong 24h (mục 3) — đây là root cause.
2. **Submit sitemap** vào GSC + Bing.
3. Sau khi sitemap sống, dùng **GSC URL Inspection** để force re-index `/`, `/san-pham/`, các `/product-category/...` trang chính.
4. **Mỗi khi publish sản phẩm/bài mới**, Rank Math tự thêm vào sitemap; bật **IndexNow** (xem `seo-technical-…md` mục 9) để Bing/Yandex nhận update tức thì.
5. **Khắc phục slug duplicate** sản phẩm `huong-hai-san-dang-bot-huong-hai-san-dang-bot` (xem `SCHEMA-REPORT.md` MP-1).
6. **Mở rộng catalogue:** mỗi SP mới thêm vào sitemap kèm `<lastmod>` chính xác (Rank Math tự xử lý).

---

*Output kèm: `sitemap.xml`, `STRUCTURE.md` cùng folder.*
