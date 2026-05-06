# SEO Audit — huonglieutramhuong.com.vn

**Audited:** 06/05/2026 · **Auditor:** Cursor (skill: `seo-audit`) · **Scope:** Technical + On-page + Content quality (toàn site, sample pages)  
**Site context:** WordPress + WooCommerce + Astra theme + Elementor + Rank Math; CDN Cloudflare; LiteSpeed origin.  
**Brand context:** Công ty TNHH Đầu Tư Thương Mại **Trầm Hương** — phân phối hương liệu thực phẩm B2B (Hóc Môn, TP.HCM). Reference: `context/brand-voice.md`, `context/features.md`, `context/internal-link-map-target-keyword.md`.

---

## 1. Tóm tắt điều hành (Executive Summary)

**Tình trạng tổng thể:** Trung bình — site hoạt động kỹ thuật cơ bản, có HTTPS, schema Rank Math, taxonomy WooCommerce mạch lạc. Tuy nhiên có **5 lỗi nặng** đang chặn hiệu quả Index/CTR/E-E-A-T:

### Top 5 vấn đề ưu tiên
1. **Sitemap XML chết** (`/sitemap_index.xml` → 404; `robots.txt` vẫn trỏ tới URL chết). → Khám phá URL kém.
2. **Trang chủ KHÔNG có thẻ `<h1>`** — chỉ có H2/H3 từ Elementor. → Tín hiệu chủ đề trang quan trọng nhất bị thiếu.
3. **Sai chính tả thương hiệu** trong meta/OG/twitter/body trang chủ: «**Trâm Hương**» (sai) thay vì «**Trầm Hương**». → Brand consistency + E-E-A-T.
4. **Tín hiệu ngôn ngữ HTML & schema = `en-US`** trong khi nội dung & thị trường tiếng Việt. → Mismatch cho Google VN.
5. **Trang category thiếu meta description** + title bị cắt cụt («Hương Ngọt -») + **Breadcrumb schema bị duplicate** (Rank Math + plugin khác in 2 lần). → CTR thấp + cảnh báo Search Console.

### Quick wins (xử lý trong ngày)
- Sửa locale `<html lang="vi">`, `og:locale=vi_VN`, schema `inLanguage=vi`.
- Sửa lỗi typo «**Trâm Hương**» → «**Trầm Hương**» trong page nội dung trang chủ (Elementor block) và mẫu meta Rank Math.
- Sửa template title category trong **Rank Math → Titles & Meta → Product Categories**: bỏ ký tự « -» thừa, thêm brand suffix, viết meta description mặc định.
- Trong Rank Math → Sitemap, **bật module + Regenerate**; submit lại Search Console.

---

## 2. Technical SEO Findings

### T1 — Sitemap XML 404 (chặn khám phá)

- **Issue:** `https://huonglieutramhuong.com.vn/sitemap_index.xml` trả **404**. `wp-sitemap.xml` 301 → `sitemap_index.xml` rồi cũng 404. Các slug Rank Math chuẩn (`page-sitemap.xml`, `post-sitemap.xml`, `product-sitemap.xml`, `collection-sitemap.xml`) đều **404**.
- **Impact:** **High** — Google/Bing không có index URL chính thức của site; bài/sản phẩm mới được crawl chậm hoặc thiếu sót.
- **Evidence:** `curl -sIL` trả 404 cho 5 URL sitemap. `robots.txt` chứa dòng `Sitemap: https://huonglieutramhuong.com.vn/sitemap_index.xml`.
- **Fix:**
  1. **Rank Math → Sitemap Settings** → bật module + nhấn **Regenerate**.
  2. Vào **Settings → Permalinks** và Save lại để làm mới rewrite rules.
  3. Kiểm tra **LiteSpeed Cache** và **Cloudflare WAF/Page Rules** có rule nào chặn `*.xml` không.
  4. Nếu Rank Math vẫn lỗi → fallback `/wp-sitemap.xml` (không redirect).
  5. Cập nhật dòng `Sitemap:` trong `robots.txt` cho khớp URL hoạt động + submit lại GSC + Bing Webmaster.
- **Priority:** **1 — Khẩn**

### T2 — Tín hiệu ngôn ngữ sai (en-US cho site tiếng Việt)

- **Issue:** Trang chủ + category đều có `<html lang="en-US">`, `og:locale="en_US"`, schema `inLanguage="en-US"`.
- **Impact:** **Medium-High** — Google có thể phân loại sai locale, snippet hiển thị tiếng Việt nhưng tín hiệu metadata mặc định EN.
- **Evidence:** HTML trang chủ + JSON-LD trang `/product-category/huong-ngot/`.
- **Fix:**
  1. **Settings → General → Site Language**: chuyển sang **Tiếng Việt**.
  2. Kiểm tra **Astra Customizer** không override `lang`.
  3. Trong **Rank Math → General Settings → Other**: đặt locale `vi_VN`.
  4. Đảm bảo schema Organization/WebSite/CollectionPage có `inLanguage: vi`.
- **Priority:** **2**

### T3 — HSTS/security headers vắng

- **Issue:** Header phản hồi không có `Strict-Transport-Security`, `X-Frame-Options`, `Content-Security-Policy`.
- **Impact:** **Low-Medium** (bảo mật/trust, không trực tiếp ảnh hưởng ranking nhưng PageSpeed/Lighthouse Best Practices sẽ giảm điểm).
- **Evidence:** `curl -sI https://huonglieutramhuong.com.vn/` → không thấy 3 header trên.
- **Fix:** Cloudflare → SSL/TLS → Edge Certificates → bật **HSTS** (max-age 6 tháng đầu, sau nâng dần). Cân nhắc bộ header bảo mật cơ bản trên Cloudflare Transform Rules.
- **Priority:** **3**

### T4 — Cấu hình host & redirect (đang đúng — cần duy trì)

- **Issue:** Không có lỗi.
- **Evidence:**
  - `http://` → 301 → `https://` ✅
  - `https://www.` → 301 → apex ✅
  - Canonical homepage = `https://huonglieutramhuong.com.vn/` ✅
- **Fix:** Giữ nguyên; không tạo phiên bản `www` mới.
- **Priority:** **5 — duy trì**

### T5 — Core Web Vitals / cache

- **Issue:** `cf-cache-status: DYNAMIC` trên trang chủ → mọi request đều miss CF cache; chưa có số đo CWV trong audit này.
- **Impact:** Trung bình (TTFB không tối ưu, Lighthouse field data sẽ phụ thuộc origin LiteSpeed).
- **Evidence:** Header phản hồi.
- **Fix:**
  1. Bật **LiteSpeed Cache** (page cache) cho khách chưa đăng nhập.
  2. Tạo **Cloudflare Page Rule** hoặc Cache Rule cho HTML không có cookie session (cẩn trọng với WooCommerce cart).
  3. Đo PSI cho `/`, `/product-category/huong-ngot/`, một sản phẩm — fix LCP image, defer JS Elementor không thiết yếu.
- **Priority:** **2**

---

## 3. On-Page SEO Findings

### O1 — Trang chủ KHÔNG có `<h1>`

- **Issue:** Toàn HTML trang chủ không tồn tại thẻ `<h1>` mở/đóng nào. Heading lớn nhất là `<h2 class="elementor-heading-title">Hương Liệu Trầm Hương – Đồng Hành Cùng Doanh Nghiệp Từ 2013</h2>`.
- **Impact:** **High** — H1 là tín hiệu chủ đề mạnh nhất trên trang quan trọng nhất của domain.
- **Evidence:** Grep `<h1[ >]` trên `home.html` (452 KB) → 0 match. Grep `<h2|<h3` → 12 match.
- **Fix:** Đổi widget Elementor đầu tiên («Hương Liệu Trầm Hương – Đồng Hành Cùng Doanh Nghiệp Từ 2013») sang HTML Tag = **H1**. Đặt nội dung chứa từ khóa primary, ví dụ:
  > *Công Ty Hương Liệu Thực Phẩm Trầm Hương — Phân Phối B2B Tại TP.HCM*
- **Priority:** **1**

### O2 — Sai chính tả thương hiệu trong meta/OG/body trang chủ

- **Issue:** Meta description, OG description, Twitter description, và body paragraph dưới H2 đều dùng «**Trâm Hương**» (thiếu dấu nặng). Tên đúng theo `brand-knowledge` là «**Trầm Hương**».
- **Impact:** **High** — entity mismatch với Schema (`name: "TRAM HUONG"`), ảnh hưởng nhận diện thương hiệu trong SERP, **giảm trust** với khách hàng B2B.
- **Evidence:**
  - Line 10 home: `<meta name="description" content="...Trâm Hương tự hào..."/>`
  - Line 16/24: cùng nội dung trong `og:description`, `twitter:description`.
  - Line 839: paragraph trong block About cũng viết «Trâm Hương».
- **Fix:** Sửa Elementor block về văn bản đúng «**Trầm Hương**». Trong **Rank Math** — nếu meta được auto-generate từ first paragraph, sửa nguồn paragraph là đủ; nếu set thủ công, sửa trong Rank Math meta box.
- **Priority:** **1**

### O3 — Title trang chủ quá dài, có «Since 2013» tiếng Anh xen tiếng Việt

- **Issue:** `<title>Công Ty Chuyên Cung Cấp Hương Liệu Và Mùi Hương Since 2013 | Trầm Hương</title>` ≈ **70 ký tự** → SERP thường cắt ở ~580px (~60 ký tự).
- **Impact:** **Medium** — bị cắt cụt; cụm tiếng Anh «Since 2013» chiếm chỗ không cần thiết với keyword tiếng Việt.
- **Evidence:** Đếm ký tự title trong `home.html` line 9.
- **Fix gợi ý:** `Hương Liệu Thực Phẩm Trầm Hương – Phân Phối B2B Từ 2013` (≈ 56 ký tự, có primary KW + USP + năm).
- **Priority:** **2**

### O4 — Meta description bị cắt giữa câu

- **Issue:** Meta description kết thúc bằng từ «**giúp**» — câu chưa xong, do Rank Math tự lấy 160 ký tự đầu của paragraph.
- **Impact:** **Medium** — CTR thấp, cảm giác thiếu chuyên nghiệp.
- **Evidence:** `<meta name="description" content="Là một trong những đơn vị hàng đầu... toàn diện, giúp"/>`.
- **Fix:** Viết tay meta trong Rank Math, công thức: *[Vấn đề/ngành] + [Giải pháp/USP] + [CTA].* Ví dụ:
  > Trầm Hương — phân phối **hương liệu thực phẩm nhập khẩu** dạng lỏng & bột cho ngành mì, bánh kẹo, NGK, snack. Báo giá sỉ: **0989 247 217**.
- **Priority:** **2**

### O5 — Title category cắt cụt («Hương Ngọt -») + meta description vắng mặt

- **Issue:** `<title>Hương Ngọt -</title>` — kết thúc bằng « -». Page **không có** `<meta name="description">`.
- **Impact:** **High** — toàn bộ trang **product-category** đang dùng cùng template lỗi → mất CTR ở các trang category vốn có ý định mua hàng cao.
- **Evidence:** `cat.html` line 9 + grep meta description = 0 match.
- **Fix:** Trong **Rank Math → Titles & Meta → Product Categories**:
  - Title template: `%term%` → `%term% — Hương liệu nhập khẩu %sep% %sitename%`
  - Description template: viết template chứa biến (ví dụ): `Mua %term% nhập khẩu chính ngạch tại Trầm Hương — chứng từ đầy đủ, dạng lỏng/bột chịu nhiệt. Báo giá sỉ TP.HCM.`
  - Sau đó kiểm tra từng category lớn (huong-ngot, huong-man, phu-gia-thuc-pham) viết meta tay nếu cần personalization.
- **Priority:** **1**

### O6 — Schema BreadcrumbList bị duplicate

- **Issue:** Page category xuất **hai khối JSON-LD `BreadcrumbList`** — một do Rank Math (line 19), một có vẻ do plugin/markup khác (line 1142).
- **Impact:** **Medium** — Search Console có thể báo «Duplicate field» hoặc chọn block sai. Lãng phí byte HTML.
- **Evidence:** Hai khối có cùng `BreadcrumbList` cho cùng URL trong `cat.html`.
- **Fix:** Trong Rank Math giữ lại 1 nguồn schema (tắt Yoast/Site Kit/WooCommerce breadcrumb structured data trùng lặp), hoặc tắt schema breadcrumb của plugin khác. Test lại bằng Google Rich Results Test.
- **Priority:** **2**

### O7 — Trang chủ dùng ảnh placeholder WooCommerce cho 5/6 category

- **Issue:** Block «Danh mục sản phẩm» trên home dùng `woocommerce-placeholder-300x300.webp` cho **Hương Cà Phê, Hương Các Loại Hạt, Hương Gia Vị, Hương Ngọt, Hương Rau Củ** — chỉ **Hương Mặn** có ảnh thật.
- **Impact:** **Medium** (UX + first impression + image SEO).
- **Evidence:** `home.html` line 917–937.
- **Fix:** Upload ảnh **đại diện danh mục** (ảnh sản phẩm trong nhà máy/COA shot) trong **Products → Categories → Edit → Thumbnail**. Đặt tên file latin có gạch ngang («huong-ca-phe-tram-huong.jpg»), alt mô tả («Hương cà phê thực phẩm dạng bột — Trầm Hương»).
- **Priority:** **2**

### O8 — Trang chủ lặp 3 lần cùng 2 sản phẩm

- **Issue:** Block «Sản phẩm nổi bật» hiển thị **HƯƠNG HẢI SẢN DẠNG BỘT** và **HƯƠNG CÀ PHÊ ARABICA DẠNG BỘT** mỗi cái xuất hiện 3 lần, kèm cụm «Bán chạy nhất / Nổi bật / Giảm giá» — có thể là 3 tab cùng query mặc định.
- **Impact:** **Medium-High** (UX «trống», tín hiệu **thin/duplicate content** trên trang chủ; impact thương hiệu B2B).
- **Evidence:** Render WebFetch trang chủ → 3 cặp sản phẩm trùng tên trong 3 block.
- **Fix:**
  1. Đăng đủ tối thiểu 6–10 sản phẩm cho 3 trạng thái (Bán chạy / Nổi bật / Giảm giá).
  2. Hoặc xoá tab không có hàng để không lặp.
  3. Đặt tag «featured / on-sale / best-seller» riêng cho từng SKU.
- **Priority:** **2**

### O9 — URL tốt; nhưng `/san-pham/` đôi khi lặp với `/product-category/` (kiểm tra cannibal)

- **Issue:** Có 2 hub: `/san-pham/` (page) và `/product-category/...` (taxonomy WooCommerce). Cần đảm bảo `/san-pham/` không cố target cùng KW «hương liệu thực phẩm» với category gốc.
- **Impact:** **Medium** nếu không phân vai.
- **Evidence:** Cấu trúc menu + breadcrumb cho thấy `/san-pham/` là parent của tất cả `product-category`.
- **Fix:** Phân vai:
  - `/san-pham/` = **landing tổng catalog**, viết content bao quát + link tới các category.
  - `/product-category/huong-ngot/` & `/huong-man/` = trang taxonomy với content giới thiệu nhóm hương + grid SP.
  - Khác biệt H1, intro 80–120 từ, focus KW khác nhau (xem `target-keywords.md`).
- **Priority:** **3**

### O10 — Author E-E-A-T yếu

- **Issue:** Schema Article ghi `author: "quanly"` với `sameAs: https://soontech.click` — thấy như tài khoản dev/agency, không phải chuyên gia ngành hương liệu.
- **Impact:** **Medium** — không có author profile thực, ảnh hưởng E-E-A-T (Experience, Expertise).
- **Evidence:** JSON-LD line đầu home.html.
- **Fix:** Tạo author thực (ví dụ chuyên gia Nguyễn Minh Anh đã được nhắc trên home), upload ảnh, viết bio ngắn có credentials, gắn LinkedIn nếu có. Xóa hoặc đổi `sameAs: soontech.click` (đó là agency dev).
- **Priority:** **3**

---

## 4. Content Findings

### C1 — Hero homepage còn copy demo tiếng Anh về cây cảnh

- **Issue:** 3 slide hero còn nội dung «*specially designed for shipping delicate living plants*… *plants and people belong together…*» — di sản theme demo, không liên quan ngành hương liệu thực phẩm B2B.
- **Impact:** **High** — trang quan trọng nhất xuất hiện nội dung lệch chủ đề & sai ngôn ngữ. Thiệt hại E-E-A-T + bounce rate.
- **Evidence:** WebFetch render homepage trả về 3 đoạn copy này.
- **Fix:** Viết lại 3 hero theo brand voice B2B (tham chiếu `context/brand-voice.md`):
  - Slide 1: USP nhập khẩu/chứng từ + CTA «Nhận báo giá».
  - Slide 2: USP đa nhóm hương (ngọt + mặn + phụ gia) + CTA «Xem catalogue».
  - Slide 3: USP tư vấn kỹ thuật + CTA «Yêu cầu mẫu thử».
- **Priority:** **1**

### C2 — Một category link đang dùng slug tiếng Anh (`/category/plant-care`)

- **Issue:** Trên trang chủ có link «Phụ Gia Thực Phẩm» chỉ tới `/category/plant-care` (theo lần fetch trước) — slug **demo theme cũ**, hiện trả 404.
- **Impact:** **Medium** — broken internal link + entity nhầm chủ đề.
- **Evidence:** WebFetch homepage + `curl -sIL https://huonglieutramhuong.com.vn/category/plant-care` → **404**.
- **Fix:** Sửa link trong Elementor về `/product-category/phu-gia-thuc-pham/`. Quét toàn site bằng Search & Replace plugin tìm chuỗi `/category/plant-care` và thay.
- **Priority:** **1**

### C3 — Nội dung trang category «Hương Ngọt» mỏng

- **Issue:** Trang `/product-category/huong-ngot/` chỉ có H1 + grid SP, **không có** đoạn giới thiệu nhóm, không liệt kê ứng dụng ngành hàng (bánh kẹo, NGK…), không có FAQ.
- **Impact:** **High** (thin category page, một trong các vấn đề SEO phổ biến nhất của e-commerce — đã nêu trong khung skill seo-audit).
- **Evidence:** Render `cat.html`.
- **Fix:** Thêm khối content 250–500 từ ngay dưới H1 / phía trên grid:
  - Đoạn intro 80–120 từ chứa primary KW + variants.
  - Bullet 4–6 ứng dụng ngành (bánh kẹo, NGK, kem, sữa…).
  - 3–5 FAQ B2B (dạng: «hương ngọt nào chịu nhiệt tốt cho bánh nướng?», «báo giá tối thiểu bao nhiêu?»).
  - Liên kết nội bộ tới `/lien-he/`, `/gioi-thieu/`, các SP đại diện.
- **Priority:** **1**

### C4 — Site rất mới, content production chưa khởi động

- **Issue:** `datePublished: 2026-04-08`, hiển thị 1 bài blog duy nhất là «Thông báo lịch nghỉ Tết Dương Lịch 2026» — chưa có pillar content ngành.
- **Impact:** **High** (thiếu authority topical, không có hub bài blog để hỗ trợ category).
- **Evidence:** Block «Chuyện về mùi hương» trên home chỉ có 1 card.
- **Fix:** Khởi chạy theo `target-keywords.md` & `internal-link-map-target-keyword.md`:
  - 5 bài pillar đầu tiên: «Hương liệu thực phẩm là gì», «Hương liệu cho ngành mì ăn liền», «Hương liệu cho bánh kẹo», «Hương liệu cho nước giải khát», «Phân biệt hương tự nhiên & tổng hợp».
  - Mỗi bài 1.500–2.500 từ, đủ FAQ + internal link tới `/product-category/...` tương ứng.
- **Priority:** **2**

### C5 — Block «Đối Tác Tin Dùng» dùng chữ «0 +» 4 lần

- **Issue:** Khối social proof trên home có 4 thẻ counter nhưng tất cả hiển thị «**0 +**» (chưa cấu hình số liệu) với cùng label «Đối Tác Tin Dùng».
- **Impact:** **Medium** — phản tác dụng (nói «0 đối tác»), giảm trust.
- **Evidence:** WebFetch render home.
- **Fix:** Hoặc điền số thật (ví dụ: số năm, số đối tác F&B, số quốc gia nhập khẩu, SKU); hoặc xoá block tới khi có số liệu.
- **Priority:** **2**

### C6 — Footer NAP & GBP

- **Issue:** Knowledge base ghi địa chỉ rõ ràng (3/21 Ấp 4, Đông Thạnh, Hóc Môn) và hotline 0989 247 217 — cần confirm hiển thị đầy đủ trong footer + có **LocalBusiness schema** + **Google Business Profile** đã claim.
- **Impact:** **Medium** (local SEO + AI citations cần NAP nhất quán).
- **Evidence:** Footer thấy `<h3>CÔNG TY TNHH ĐẦU TƯ THƯƠNG MẠI TRẦM HƯƠNG</h3>` nhưng cần audit địa chỉ/điện thoại có schema không.
- **Fix:**
  1. Thêm **LocalBusiness** JSON-LD trong Rank Math → Local SEO.
  2. Tạo/optimize Google Business Profile cho địa chỉ Hóc Môn.
  3. Đồng bộ NAP với website + GBP + các directory ngành thực phẩm.
- **Priority:** **3**

---

## 5. Internal Linking & Site Architecture (chi tiết)

**Đã xác minh trên site (06/05/2026):**

```
/                                                — home (404 hero còn copy demo)
/san-pham/                                       — landing catalog gốc
/product-category/huong-ngot/                    — Hương Ngọt
  ├─ /huong-trai-cay/
  ├─ /huong-tra/
  ├─ /huong-ca-phe/
  ├─ /huong-sua/
  └─ /huong-cac-loai-hat/
/product-category/huong-man/                     — Hương Mặn
  ├─ /huong-thuy-san/
  ├─ /huong-thit/
  ├─ /huong-gia-vi/
  └─ /huong-rau-cu/
/product-category/phu-gia-thuc-pham/             — Phụ gia
/gioi-thieu/                                     — About
/lien-he/                                        — Contact (CTA chính)
/tin-tuc/                                        — Blog
```

**Vấn đề internal linking:**
- Bài blog duy nhất chưa có internal link về `/lien-he/`, `/san-pham/`.
- Trang `/san-pham/` cần outbound links phong phú tới từng category con.
- Footer cần giữ link tới `/gioi-thieu/`, `/lien-he/`, `/tin-tuc/`, các category lớn.

**Khuyến nghị:** Áp `context/internal-link-map-target-keyword.md` (đã cập nhật theo URL thực tế).

---

## 6. Kế hoạch hành động ưu tiên

### Tuần này (P1 — chặn ranking/index)
1. **Sitemap:** Regenerate Rank Math → submit GSC + Bing.  *(T1)*
2. **H1 trang chủ:** Đổi block heading đầu sang H1.  *(O1)*
3. **Brand spelling:** Sửa «Trâm Hương» → «Trầm Hương» trong Elementor + Rank Math meta.  *(O2)*
4. **Hero copy:** Viết lại 3 slide hero theo brand-voice B2B.  *(C1)*
5. **Broken link:** Sửa `/category/plant-care` → `/product-category/phu-gia-thuc-pham/`.  *(C2)*
6. **Title + meta category:** Sửa template Rank Math cho `Product Categories`.  *(O5)*
7. **Content category «Hương Ngọt»** (và Hương Mặn, Phụ gia) — thêm intro 250–500 từ + FAQ.  *(C3)*

### 2–4 tuần (P2 — chất lượng & CTR)
8. **Locale → vi:** Site Language + schema `inLanguage`.  *(T2)*
9. **Title homepage:** Rút gọn dưới 60 ký tự, viết meta description thủ công.  *(O3, O4)*
10. **Schema breadcrumb duplicate:** Tắt 1 nguồn.  *(O6)*
11. **Ảnh category thật + alt latin:** Upload thumbnails đúng cho 5 category.  *(O7)*
12. **Đồng bộ Featured products:** Đăng đủ SKU, không lặp 3 lần.  *(O8)*
13. **CWV:** Đo PSI + bật cache LiteSpeed/CF hợp lý.  *(T5)*
14. **Counter «0 +»:** Điền số thật hoặc gỡ.  *(C5)*

### 1–3 tháng (P3 — authority & E-E-A-T)
15. **5 pillar blog đầu tiên** theo `target-keywords.md`.  *(C4)*
16. **Author/credit thật**, gỡ `sameAs: soontech.click`.  *(O10)*
17. **Local SEO:** LocalBusiness schema + GBP Hóc Môn.  *(C6)*
18. **Backlinks ngành F&B** (hiệp hội, supplier directories).
19. **HSTS + security headers** trên Cloudflare.  *(T3)*
20. **Phân vai `/san-pham/` vs taxonomy** để tránh cannibal.  *(O9)*

---

## 7. Cần để mở rộng audit

- **Quyền Google Search Console** → đối chiếu Coverage / Sitemap errors / CWV field data / Queries.
- **Google Analytics 4** → so engagement bounce rate per landing.
- **DataForSEO / Ahrefs** key (đã có module trong `seomachine/data_sources/modules/dataforseo.py`) → SERP positions + backlink profile.
- Danh sách **đối thủ chính** ngành hương liệu thực phẩm B2B Việt Nam → benchmark depth content.

---

## 8. Phụ lục — checklist chạy lại sau khi fix

- [ ] `https://huonglieutramhuong.com.vn/sitemap_index.xml` → 200 + XML hợp lệ
- [ ] `<html lang="vi">` trên mọi page
- [ ] Trang chủ có đúng 1 `<h1>` chứa primary KW
- [ ] Meta description trang chủ ≤ 160 ký tự, không cụt câu, không sai «Trâm/Trầm»
- [ ] Hero homepage không còn copy «plants»
- [ ] Mọi `product-category/*` có title đầy đủ + meta description tự viết
- [ ] BreadcrumbList JSON-LD chỉ in 1 lần / page (Rich Results Test xanh)
- [ ] Tất cả category có ảnh thumbnail thật + alt mô tả
- [ ] Featured products không lặp 3 lần
- [ ] PSI mobile ≥ 70 cho `/`, danh mục lớn, 1 sản phẩm
- [ ] LocalBusiness schema có đúng NAP Hóc Môn
- [ ] Đã có ≥ 5 bài pillar trong `/tin-tuc/` với internal link tới category & `/lien-he/`

---

*Audit chạy theo skill `seo-audit` trong workspace `seomachine` · context tham chiếu: `context/brand-voice.md`, `context/features.md`, `context/seo-guidelines.md`, `context/internal-link-map-target-keyword.md`.*
