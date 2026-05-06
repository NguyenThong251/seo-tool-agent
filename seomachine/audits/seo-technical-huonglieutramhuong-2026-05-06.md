# Technical SEO Audit — huonglieutramhuong.com.vn

**Audited:** 06/05/2026 · **Skill:** `seo-technical` · **Workspace:** `seomachine/`  
**Site stack:** WordPress + WooCommerce, Astra theme + Elementor Pro, Rank Math SEO, LiteSpeed origin, Cloudflare CDN.  
**Related audits in this folder:** `seo-audit-huonglieutramhuong-2026-05-06.md` (full audit), `bao-cao-audit-seo-ky-thuat-huonglieutramhuong.md` (initial technical pass).

---

## Technical Score: **48 / 100**

> Penalty chính: sitemap chết (-20), không có HSTS / security headers (-8), locale `en-US` cho site VN (-7), TTFB chưa tối ưu (-6), JS-heavy stack chưa SSR-pure cho structured data (-4), thiếu IndexNow (-3), schema brand-name lệch và hotlink Unsplash (-4).

### Category Breakdown

| Category | Status | Score |
|----------|--------|-------|
| 1. Crawlability | warn | **55/100** |
| 2. Indexability | pass | **75/100** |
| 3. Security | fail | **45/100** |
| 4. URL Structure | pass | **80/100** |
| 5. Mobile | pass | **80/100** |
| 6. Core Web Vitals | warn | **50/100** *(field data chưa có quyền GSC; lab cần đo PSI)* |
| 7. Structured Data | warn | **55/100** |
| 8. JS Rendering | warn | **60/100** |
| 9. IndexNow | fail | **0/100** |

---

## 1. Crawlability — **55/100** *(warn)*

### ✅ Good
- `robots.txt` 200 OK; `User-agent: *` được `Allow: /` (Googlebot truy cập đầy đủ).
- Khối Cloudflare quản lý hợp lý: chặn các bot crawler training AI (xem mục AI Crawlers).
- `/wp-admin/`, `/wp-content/uploads/wc-logs/`, query `?add-to-cart=` được chặn — phù hợp.
- Có `Allow: /wp-admin/admin-ajax.php` (cần cho Elementor/WooCommerce AJAX).

### ❌ Critical: Sitemap XML chết
- **Issue:** `robots.txt` có dòng `Sitemap: https://huonglieutramhuong.com.vn/sitemap_index.xml` nhưng URL trả **404**. Tất cả slug Rank Math đều 404 (`page-sitemap.xml`, `post-sitemap.xml`, `product-sitemap.xml`, `collection-sitemap.xml`). `wp-sitemap.xml` 301 → `sitemap_index.xml` rồi cũng 404.
- **Evidence:** `curl.exe -sIL` lần lượt cho 5 URL.
- **Fix:**
  1. Rank Math → Sitemap → bật module + Regenerate.
  2. Settings → Permalinks → Save (refresh rewrite).
  3. Kiểm tra LiteSpeed Cache rules + Cloudflare WAF không chặn `*.xml`.
  4. Fallback: dùng `/wp-sitemap.xml` (WordPress core) — tắt redirect Rank Math về URL chết.
  5. Cập nhật `robots.txt` dòng `Sitemap:` cho khớp; submit lại GSC + Bing.
- **Priority:** **P0 — Critical**

### AI Crawler Management (đã có; review chiến lược)

| Bot | Trạng thái hiện tại |
|------|---------------------|
| GPTBot, ClaudeBot, Google-Extended, Bytespider, CCBot, Applebot-Extended, meta-externalagent, Amazonbot, CloudflareBrowserRenderingCrawler | **Disallow: /** *(do Cloudflare Managed Content)* |
| `User-agent: *` (Googlebot, Bingbot, etc.) | **Allow: /** + `Content-Signal: search=yes,ai-train=no` |

- **Phân biệt quan trọng:** Chặn `Google-Extended` → **không** ảnh hưởng Google Search index hay AI Overviews (vẫn dùng `Googlebot`). OK.
- **Cân nhắc chiến lược:** Thị trường AI search đang lên (Perplexity, ChatGPT browsing) — có thể cân nhắc **cho phép `ChatGPT-User` và `PerplexityBot`** (vì là real-time browsing, không phải training) để tăng cơ hội được trích dẫn trong câu trả lời AI cho query B2B Việt Nam:
  ```
  User-agent: ChatGPT-User
  Allow: /
  
  User-agent: PerplexityBot
  Allow: /
  ```
  Thêm trên block Cloudflare managed (dòng `User-agent: *` của site, không sửa block managed).
- **Priority:** **P3 — chiến lược tùy chọn**

### Crawl depth
- Menu chính có 3 tầng: Home → Sản phẩm → Hương Ngọt → Hương Trái Cây. Mọi category trong **3 click** từ home → đạt yêu cầu.
- Tổng URL hiện tại nhỏ (site mới `2026-04`), chưa có vấn đề crawl budget.

---

## 2. Indexability — **75/100** *(pass)*

### ✅ Good
- Trang chủ có canonical tự trỏ: `<link rel="canonical" href="https://huonglieutramhuong.com.vn/" />`.
- Trang category cũng có canonical đúng: `https://huonglieutramhuong.com.vn/product-category/huong-ngot/`.
- `<meta name="robots" content="index, follow, ...">` rõ ràng.
- **Không** thấy thẻ `noindex` trên các trang quan trọng (đã grep `home.html` & `cat.html`).
- HTTP → HTTPS 301 ✅. www → apex 301 ✅. Một redirect duy nhất, không có chain.
- Không có hreflang (site chỉ tiếng Việt) — phù hợp.

### ⚠️ Warn: Index bloat tiềm tàng (giai đoạn xây dựng)
- Site mới (publish 2026-04-08), cần xác minh các URL Rank Math/WordPress mặc định **không** vào index trước khi sitemap sống:
  - `/author/quanly/` (author archive) — khả năng xuất hiện vì có Person schema.
  - `/feed/`, `/comments/feed/` — có alternate link.
  - `/?p=NN`, `/?page_id=NN` — short-link redirects.
- **Fix:**
  - Rank Math → Titles & Meta → Misc → tắt **Author Archives** (vì site B2B 1 admin).
  - Rank Math → Titles & Meta → Misc → tắt **Date Archives**.
  - Cân nhắc `noindex` cho `/checkout/`, `/cart/`, `/my-account/` (WooCommerce).
- **Priority:** **P2**

### Pagination
- Chưa thấy pagination (site đang ít sản phẩm). Khi catalogue scale, cấu hình `?paged=` của WooCommerce + canonical đúng.

---

## 3. Security — **45/100** *(fail)*

### ✅ Good
- HTTPS bắt buộc; certificate hợp lệ (Cloudflare).
- HTTP → HTTPS 301 đầy đủ.
- Không phát hiện **mixed content** trong response (tất cả asset/link đều `https://`).

### ❌ Fail: Thiếu hầu hết security headers

Header phản hồi `https://huonglieutramhuong.com.vn/` chỉ có:
```
permissions-policy: ... (mặc định Cloudflare cho recaptcha/turnstile)
link: <wp-json/...>
```

**Thiếu hoàn toàn:**
| Header | Trạng thái | Mức độ |
|--------|-------------|--------|
| `Strict-Transport-Security` (HSTS) | ❌ | High |
| `X-Frame-Options` | ❌ | Medium |
| `X-Content-Type-Options: nosniff` | ❌ | Medium |
| `Referrer-Policy` | ❌ | Medium |
| `Content-Security-Policy` (CSP) | ❌ | Low (tùy chính sách) |

### Fix
1. **Cloudflare → SSL/TLS → Edge Certificates → bật HSTS:**
   - Bắt đầu `max-age=15552000` (6 tháng), KHÔNG bật `includeSubDomains` ngay nếu chưa chắc.
   - Sau 1–2 tháng ổn định → tăng lên 1 năm + `includeSubDomains`.
2. **Cloudflare → Rules → Transform Rules → HTTP Response Header Modifications:**
   ```
   X-Content-Type-Options: nosniff
   X-Frame-Options: SAMEORIGIN
   Referrer-Policy: strict-origin-when-cross-origin
   ```
3. **CSP**: tạm bỏ qua (Elementor + WooCommerce có nhiều inline → setup CSP cần test kỹ); có thể làm sau với `Content-Security-Policy-Report-Only` để theo dõi.
- **Priority:** **P1 — High**

---

## 4. URL Structure — **80/100** *(pass)*

### ✅ Good
- URL latin, gạch nối, lowercase: `/product-category/huong-ngot/huong-trai-cay/`.
- Cấu trúc phân tầng logic: `san-pham → product-category → sub-category → san-pham-name`.
- Pretty permalink hoạt động (không thấy `?p=` ở front-end).
- Trailing slash nhất quán (đa số có `/` cuối).

### ⚠️ Warn: Slug shop wrapper khác slug taxonomy
- Wrapper page = `/san-pham/` (tiếng Việt — phù hợp).
- Taxonomy WooCommerce = `/product-category/...` (English slug do WooCommerce mặc định).
- **Đề xuất:** Đổi prefix WooCommerce trong **Settings → Permalinks → Product permalinks** thành `danh-muc-san-pham` hoặc `danh-muc` để URL **toàn tiếng Việt**:
  ```
  /danh-muc-san-pham/huong-ngot/huong-trai-cay/
  ```
  *Lưu ý:* Nếu đổi sau khi đã có index, cần 301 redirect từ `/product-category/*` → `/danh-muc-san-pham/*` để tránh mất ranking.
- **Priority:** **P3 — chiến lược dài hạn**

### Redirect chain
- `http://` → `https://` (1 hop) ✅
- `https://www.` → `https://` (1 hop) ✅
- Không có chain >1 hop trên các URL đã test.

---

## 5. Mobile Optimization — **80/100** *(pass)*

### ✅ Good
- `<meta name="viewport" content="width=device-width, initial-scale=1.0" />` có mặt (line 5 + 396 + 599 home.html).
- Astra theme + Elementor → responsive mặc định.
- Không thấy `m.` subdomain riêng — mobile-first ready.

### ⚠️ Warn (cần kiểm tra trực quan)
- **Chưa test:** tap target ≥48×48px, font ≥16px, horizontal scroll. Cần PSI Mobile để xác nhận.
- **Mobile-first indexing:** Google đã hoàn thành 100% từ 05/07/2024 — toàn bộ index dùng mobile Googlebot. Mọi nội dung và schema **phải** giống nhau giữa desktop & mobile. Elementor có 3 chế độ display (desktop/tablet/mobile) — kiểm tra không có block ẩn chỉ trên mobile chứa nội dung quan trọng.
- **Priority:** **P2**

---

## 6. Core Web Vitals — **50/100** *(warn)*

### Lab data sơ bộ (curl)
| URL | TTFB | Total Time | HTML Size |
|-----|------|------------|-----------|
| `/` | **0.74s** | 1.36s | 442 KB |
| `/product-category/huong-ngot/` | **0.90s** | 0.99s | 341 KB |

**Đánh giá:**
- **TTFB ~0.74–0.90s** — chậm; mục tiêu **<0.6s** (excellent <0.2s).
- HTML size **~440 KB** cho homepage không nhỏ — thường do Elementor inline CSS/JS lớn.
- `cf-cache-status: DYNAMIC` cho mọi request → **không** cache HTML qua CDN → mọi visit hit origin LiteSpeed.

### ❌ Field data
- Chưa có quyền GSC/CrUX → không có LCP/INP/CLS thực tế. Cần PSI hoặc thêm GSC.

### Fix
1. **Bật page cache LiteSpeed** cho khách chưa login (Settings → Advanced → Object Cache nếu có Redis).
2. **Cloudflare Cache Rule** cho HTML không cookie session:
   ```
   (http.host eq "huonglieutramhuong.com.vn" 
    and not http.cookie contains "wordpress_logged_in" 
    and not http.cookie contains "woocommerce_cart_hash"
    and starts_with(http.request.uri.path, "/"))
   → Cache Eligibility: Eligible for cache
     Edge TTL: 4 hours
   ```
3. **Elementor:** bật **Improved CSS Loading** + **Optimized DOM** + tắt widget không dùng (đã thấy `e_optimized_markup: true` — tốt).
4. **Image:** ép Cloudflare Polish + WebP/AVIF.
5. **Font:** Astra/Google Fonts → preload font chính, `font-display: swap`.
6. **Đo PSI** sau mỗi step:
   - https://pagespeed.web.dev/analysis?url=https://huonglieutramhuong.com.vn/
   - Mục tiêu Mobile Performance ≥ 70.
- **Priority:** **P1 — High**

---

## 7. Structured Data — **55/100** *(warn)*

### Đã phát hiện trên trang chủ (Rank Math `@graph`)
- `Organization` (id `#organization`) — name = «**TRAM HUONG**» (chữ in, không dấu)
- `WebSite` + `SearchAction`
- `ImageObject` — **hotlink Unsplash** `https://images.unsplash.com/photo-1501004318641-...`
- `WebPage` (id `#webpage`)
- `Person` (id `/author/quanly/`) — `sameAs: https://soontech.click`
- `Article` — `headline`, `datePublished`, `dateModified`, author = quanly

### Trên category (`/product-category/huong-ngot/`)
- `Organization`, `WebSite`, `BreadcrumbList`, `CollectionPage`
- ⚠️ **`BreadcrumbList` xuất hiện 2 lần** trong cùng HTML (line 19 + line 1142) — duplicate.

### ❌ Issues

| # | Issue | Impact | Fix |
|---|-------|--------|-----|
| S1 | `Organization.name = "TRAM HUONG"` (no diacritics) trong khi thương hiệu là «**Trầm Hương**» | Brand entity | Sửa name + alternateName trong Rank Math → Titles & Meta → Local SEO |
| S2 | Toàn bộ schema `inLanguage: en-US` cho nội dung VN | Locale mismatch | Sửa Site Language `vi`; xác minh Rank Math output `inLanguage: vi` |
| S3 | `primaryImageOfPage` hotlink Unsplash, không phải image của site | Bản quyền + SEO image | Upload ảnh lên Media Library; gỡ link Unsplash |
| S4 | `BreadcrumbList` duplicate trên category | Search Console warning | Tắt 1 nguồn (Yoast/WooCommerce/Astra breadcrumb structured data) |
| S5 | Author `Person.sameAs: https://soontech.click` | E-E-A-T weak | Tạo author thực, gỡ sameAs agency |
| S6 | Thiếu **LocalBusiness** schema (B2B local TP.HCM) | Local SEO | Thêm trong Rank Math → Titles & Meta → Local SEO với NAP Hóc Môn |
| S7 | Thiếu **Product** schema cho trang sản phẩm (chưa kiểm tra trên SP cụ thể vì chưa có URL public confirmed) | Rich snippet | Đảm bảo Rank Math → Schema → Product type được gán cho post type `product` |

- **Priority chung:** **P1** cho S2, S6; **P2** cho S1, S4; **P3** cho S3, S5, S7.

---

## 8. JavaScript Rendering — **60/100** *(warn)*

### Stack
- WordPress server-side render HTML đầy đủ (Astra theme).
- Elementor inject CSS + JS (đã bật `e_optimized_markup`).
- Schema JSON-LD **trong HTML server-rendered** — Googlebot thấy ngay (không cần JS) ✅.

### Validate theo guidance Google 12/2025

| Kiểm tra | Kết quả |
|----------|---------|
| Canonical tag trong raw HTML và đồng nhất giữa SSR vs JS | ✅ Có canonical trong raw HTML; chưa thấy JS inject canonical khác |
| `<meta robots>` trong raw HTML | ✅ `index, follow, ...` trong raw HTML; không thấy JS thay đổi |
| Trạng thái HTTP **trước khi** content hiển thị | ✅ Tất cả URL đã test trả 200 hoặc 404 đúng |
| Structured data trong raw HTML | ✅ JSON-LD có trong raw HTML, không cần JS |

### ⚠️ Warn
- Khối lượng inline CSS/JS Elementor lớn — **không** ảnh hưởng index, nhưng ảnh hưởng CWV (xem mục 6).
- Có một số HTML từ Elementor để rỗng (line wrapper) → tăng DOM size.

### Fix
- Elementor → Site Settings → Performance → enable **Lazy Loading** cho ảnh không above-the-fold (đa số ảnh đã có `loading="lazy"`).
- Site Settings → Custom Code → kiểm tra không có 3rd-party JS injects nội dung quan trọng cho SEO sau load.
- **Priority:** **P2**

---

## 9. IndexNow Protocol — **0/100** *(fail)*

### Issue
- **Chưa cấu hình** IndexNow. Test file (`/{key}.txt` mẫu) → 404.
- Ý nghĩa: Bing, Yandex, Naver không nhận thông báo URL mới/đổi nhanh chóng (vẫn được index tự nhiên qua sitemap, nhưng chậm).

### Fix
1. **Rank Math → General Settings → IndexNow** (free, đi kèm Rank Math).  
   Hoặc plugin **IndexNow** chính chủ của Microsoft Bing.
2. Sinh API key, tạo file `https://huonglieutramhuong.com.vn/{key}.txt` chứa key.
3. Plugin sẽ ping `api.indexnow.org/indexnow?url=...&key=...` mỗi khi publish/update.
4. Verify trong **Bing Webmaster Tools → IndexNow**.
- **Priority:** **P3** (sau khi sitemap đã sống)

---

## Critical Issues — fix ngay (P0)
1. **Sitemap XML 404** — chặn khám phá URL toàn site (mục 1).

## High Priority — trong 1 tuần (P1)
2. **Bật HSTS + 3 security headers** trên Cloudflare (mục 3).
3. **Locale `<html lang="vi">` + `inLanguage: vi`** cho schema (mục 7 S2 + audit on-page).
4. **Cache HTML** trên Cloudflare/LiteSpeed để giảm TTFB (mục 6).
5. **Thêm LocalBusiness schema** với NAP Hóc Môn (mục 7 S6).

## Medium Priority — trong 1 tháng (P2)
6. Tắt author archives, date archives trong Rank Math (mục 2).
7. Mobile UX kiểm tra qua PSI Mobile + manual (mục 5).
8. Sửa name `Organization` schema thành «Trầm Hương» có dấu (mục 7 S1).
9. Tắt 1 nguồn `BreadcrumbList` để hết duplicate (mục 7 S4).
10. Elementor: gỡ widget không dùng + lazy load + preload font (mục 8).

## Low Priority / Backlog (P3)
11. Cân nhắc `Allow: ChatGPT-User`, `PerplexityBot` cho AI citations (mục 1).
12. Đổi prefix WooCommerce sang slug tiếng Việt + 301 (mục 4).
13. Bỏ hotlink Unsplash, upload ảnh own-domain (mục 7 S3).
14. Tạo author thực thay agency soontech.click (mục 7 S5).
15. Cấu hình **IndexNow** sau khi sitemap sống (mục 9).
16. CSP report-only để chuẩn bị bảo mật (mục 3).

---

## Phụ lục — bằng chứng curl/grep

| Test | Lệnh | Kết quả |
|------|------|---------|
| Sitemap | `curl -sIL https://...sitemap_index.xml` | **404** |
| WP core sitemap | `curl -sIL https://.../wp-sitemap.xml` | 301 → `sitemap_index.xml` → 404 |
| Apex HTTPS | `curl -sI https://huonglieutramhuong.com.vn/` | 200; thiếu HSTS/XFO/XCTO/RP |
| HTTP redirect | `curl -sI http://...` | 301 → HTTPS apex |
| www redirect | `curl -sI https://www....` | 301 → apex |
| Category | `curl -sI https://.../product-category/huong-ngot/` | 200; canonical OK; **không có meta description**; title cụt «Hương Ngọt -» |
| H1 home | `rg '<h1[ >]' home.html` | **0 match** |
| H1 category | `rg '<h1[ >]' cat.html` | 1 match («Hương Ngọt») |
| robots | `curl -s https://.../robots.txt` | OK + sitemap dòng trỏ URL chết |
| IndexNow key file | `curl -sI https://.../abc-test-indexnow.txt` | 404 (chưa setup) |
| TTFB home | `curl -w time_starttransfer` | **0.74s** |
| TTFB category | `curl -w time_starttransfer` | **0.90s** |

---

## DataForSEO / Google API (chưa chạy)

Dự án `seomachine/` đã có module `data_sources/modules/dataforseo.py`, `pagespeed_check.py` (qua Google API). Khi có credentials cấu hình (`data_sources/config/.env`):

```bash
python3 scripts/pagespeed_check.py https://huonglieutramhuong.com.vn/ --json
python3 scripts/crux_history.py https://huonglieutramhuong.com.vn/ --json
python3 scripts/gsc_inspect.py https://huonglieutramhuong.com.vn/ --json
```

→ Sẽ thay 6 (CWV) sang số thực + xác nhận indexation status.

---

*Audit lưu trong `seomachine/audits/`. Tham chiếu chéo: `seo-audit-huonglieutramhuong-2026-05-06.md`.*
