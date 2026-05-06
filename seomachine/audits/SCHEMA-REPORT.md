# Schema Markup Report — huonglieutramhuong.com.vn

**Audited:** 06/05/2026 · **Skill:** `seo-schema` · **Workspace:** `seomachine\audits\`  
**Stack:** WordPress + WooCommerce + Astra theme + Rank Math (`rank-math-schema-pro`).  
**Format chính:** JSON-LD ✅ (đúng khuyến nghị Google).  
**Format phụ:** Microdata theme Astra — `WPHeader`, `WPFooter`, `SiteNavigationElement`, `Organization`, `Person` (chỉ phục vụ cấu trúc theme, **không** xuất hiện rich result; có duplicate với JSON-LD Organization).

> **Code đã sinh sẵn để dán vào Rank Math / WP MU-plugin:** `seomachine\audits\generated-schema.json`.

---

## 1. Tổng quan phát hiện theo URL

| URL | JSON-LD blocks | Types phát hiện | Ghi chú |
|------|----------------|-----------------|---------|
| `/` (home) | 1 | Organization, WebSite + SearchAction, ImageObject (Unsplash hotlink), WebPage, Person, Article | Article cho 1 page brochure không phù hợp |
| `/gioi-thieu/` | 1 | Organization, WebSite, ImageObject, *(WebPage)* | Thiếu **AboutPage**; meta description = «Since 2013» |
| `/lien-he/` | 1 | Organization, WebSite, BreadcrumbList | **Thiếu ContactPage + LocalBusiness**; meta description chứa **địa chỉ UK demo theme** |
| `/tin-tuc/` | 1 | Organization, WebSite, *(CollectionPage?)* | Cần `CollectionPage` cho danh sách bài |
| `/thong-bao-lich-nghi-tet-duong-lich-2026/` (post) | 1 | Organization, WebSite, ImageObject, BreadcrumbList, *(BlogPosting?)* | Meta = «Semac Thông Báo…» — **brand «Semac» của theme demo** |
| `/san-pham/` (shop) | 2 | (2 blocks; chứa BreadcrumbList duplicate) | Thiếu `CollectionPage` mô tả landing catalog |
| `/product-category/huong-ngot/` | 2 | Organization, WebSite, BreadcrumbList ×2, CollectionPage | **`BreadcrumbList` in 2 lần** |
| `/san-pham/huong-hai-san-dang-bot-…/` | 1 | Organization, WebSite, ImageObject, BreadcrumbList, ItemPage, **Product** | Product **thiếu `offers`, `sku`, `brand`**; name cụt «HƯƠNG HẢI SẢN DẠNG BỘT - »; canonical trỏ về **slug duplicate** |

---

## 2. Validation Results — toàn site

| Schema | URL | Status | Issues |
|---------|-----|--------|--------|
| **Organization** | toàn site | ⚠️ | `name = "TRAM HUONG"` (in hoa, không dấu) thay vì «Trầm Hương»; `inLanguage = en-US` trong khi site VN; thiếu `address`, `contactPoint`, `sameAs`, `foundingDate` |
| **WebSite** | toàn site | ⚠️ | `inLanguage = en-US` (sai locale); `SearchAction` OK |
| **WebPage / ItemPage** | hầu hết page | ⚠️ | `name` thừa « -»; `inLanguage = en-US` |
| **BreadcrumbList** | category, product, post | ❌ | **Duplicate trên category** (2 khối JSON-LD trùng); position dùng string «"1"» thay integer (Rank Math); item URLs OK |
| **ImageObject** | home, post, about | ⚠️ | Hotlink **Unsplash** (`images.unsplash.com/...`) ở home và **Pexels** (`pexels-photo-*`) ở post/about — tự host nhưng caption tiếng Anh stock («fish fry, sea food, fish gravy…»); E-E-A-T weak |
| **Person** (Author) | home, post | ⚠️ | `name = "quanly"`, `sameAs = https://soontech.click` (agency, không phải author) |
| **Article** | home | ❌ | Trang chủ là **brochure** chứ không phải Article; Rank Math gán nhầm `@type: Article` cho homepage |
| **Product** | `/san-pham/{slug}/` | ❌ | **Thiếu `offers`/`price`/`priceCurrency`/`availability`** → không đủ điều kiện Product rich result; `name` cụt; `image` lặp 2 entry; thiếu `sku`, `brand`, `category` schema-type-correct |
| **LocalBusiness** | — | ❌ | **Hoàn toàn vắng** — đây là doanh nghiệp địa chỉ Hóc Môn TP.HCM cần Local SEO |
| **ContactPage** | `/lien-he/` | ❌ | Vắng; meta description page bị infect bởi địa chỉ UK demo theme («Riverside Building, County Hall, London SE1 7PB») |
| **AboutPage** | `/gioi-thieu/` | ❌ | Vắng |
| **CollectionPage** | `/san-pham/`, `/tin-tuc/` | ⚠️ | Có trên product-category, thiếu trên các landing tổng |
| **BlogPosting** | post | ❌ | Có Article nhưng đáng ra `BlogPosting` cho `/tin-tuc/*`; thiếu `author.url`, `publisher.logo`, `mainEntityOfPage` đầy đủ |

---

## 3. Critical Issues (fix ngay — P0)

### CR-1 — `Organization.name` sai và `inLanguage` sai locale
- **Vấn đề:** Mọi page cứ in `"name":"TRAM HUONG"` + `"inLanguage":"en-US"`.
- **Hậu quả:** Knowledge Graph + AI search không gán đúng entity tiếng Việt; brand không nhận diện được dấu thanh.
- **Fix:** Trong **Rank Math → Titles & Meta → Local SEO**:
  - Name: **Công ty TNHH Đầu Tư Thương Mại Trầm Hương**
  - Alternate name: **Trầm Hương · Hương Liệu Trầm Hương**
- Trong **Settings → General → Site Language** → **Tiếng Việt** (Rank Math sẽ output `inLanguage: vi`).

### CR-2 — Product schema thiếu `offers` và `sku/brand`
- **Vấn đề:** `@type: Product` có nhưng không có `offers` → Google sẽ KHÔNG hiển thị rich result. Đối với B2B «Liên hệ báo giá», vẫn cần `Offer` với `priceSpecification` hoặc `price = 0` + `availability: InStock`/`PreOrder` + ghi chú «Liên hệ»; hoặc dùng `priceSpecification.priceType: ListPrice` rồi hiển thị note.
- **Hậu quả:** Mất cơ hội rich snippet shopping; AI search khó parse SKU.
- **Fix:** Áp template `Product` đầy đủ trong `generated-schema.json` (mục «product»). Đảm bảo Rank Math → Schema → Product được bật cho post type `product`.

### CR-3 — `BreadcrumbList` duplicate trên category
- **Vấn đề:** Page category in 2 JSON-LD `BreadcrumbList` — 1 từ Rank Math, 1 từ plugin/theme.
- **Hậu quả:** GSC có thể báo cảnh báo «Duplicate field»; Google chọn block sai.
- **Fix:**
  - **Astra → Customizer → Breadcrumb → Schema markup = OFF** (nếu có), hoặc
  - **WooCommerce → Settings → Products → Display → Disable structured data**, hoặc
  - Tắt schema breadcrumb trong **Yoast** nếu cùng cài.
  - Giữ duy nhất breadcrumb từ Rank Math.

### CR-4 — Trang chủ bị gán `Article`
- **Vấn đề:** Home đang được Rank Math gán `@type: Article` (vì là `page` post type với content dài) → khái niệm sai.
- **Hậu quả:** Tín hiệu chủ đề lệch (Article = bài viết, home = brand).
- **Fix:** **Rank Math → Trang chủ → tab Schema → đổi sang `WebPage`** (hoặc tắt schema riêng và để chỉ Organization/WebSite). Trang chủ B2B **không nên là Article**.

### CR-5 — Trang `/lien-he/` có meta description London UK demo
- **Vấn đề:** `<meta name="description" content="Riverside Building, County Hall, South Bank, London SE1 7PB, United Kingdom">` — di sản theme demo. Schema thì lại nói brand TP.HCM ⇒ **inconsistency entity**.
- **Hậu quả:** Khách Việt thấy snippet địa chỉ Anh → trust giảm; AI có thể trích sai địa chỉ.
- **Fix:** Sửa thủ công meta của page `/lien-he/` trong Rank Math; thêm **ContactPage** + **LocalBusiness** schema (xem `generated-schema.json`).

---

## 4. High Priority (P1) — trong 1 tuần

### HP-1 — Thêm **LocalBusiness**
- B2B địa chỉ Hóc Môn cần `LocalBusiness` (subtype phù hợp: `Manufacturer` hoặc `Wholesaler` hoặc generic `Organization` với `address`).
- Áp template `local-business` trong `generated-schema.json`.

### HP-2 — Thêm **ContactPage** cho `/lien-he/`
- `@type: ContactPage` + nhúng `mainEntity` là Organization với `contactPoint`.

### HP-3 — Thêm **AboutPage** cho `/gioi-thieu/`
- `@type: AboutPage` + `mainEntity` Organization (foundingDate `2013`, về sản phẩm chính).

### HP-4 — Sửa Product `name` cụt và `image` duplicate
- Name template Rank Math hiện cho output trailing « - » → vào **Rank Math → Titles & Meta → Products** sửa template:
  ```
  Title: %title% — %parent_title% | %sitename%
  Description: ${product.short_description} hoặc viết tay
  ```
- Trong schema, ép `image` chỉ 1 entry (Rank Math option «Singular image»).

### HP-5 — Sửa `Person` author
- Tạo author thực (ví dụ Nguyễn Minh Anh — đã được nêu trong knowledge brand). Cập nhật bio + ảnh + LinkedIn (nếu có). Gỡ `sameAs: soontech.click`.

### HP-6 — Bỏ Article cho post hệ thống "Semac"
- Bài `THÔNG BÁO LỊCH NGHỈ TẾT DƯƠNG LỊCH 2026` có meta description «**Semac** Thông Báo…» — text gốc theme demo. Sửa nội dung → schema tự cập nhật.

---

## 5. Medium Priority (P2) — trong 1 tháng

### MP-1 — Slug WooCommerce duplicate
- URL canonical product hiện là `/san-pham/huong-hai-san-dang-bot-huong-hai-san-dang-bot/` (slug bị lặp 2 lần). Lỗi đặt tên khi tạo SP. Sửa slug trong Products → Edit → Permalink, đặt lại 301 từ slug cũ.

### MP-2 — Microdata thừa từ Astra theme
- Astra in `WPHeader`, `WPFooter`, `Organization`, `SiteNavigationElement`, `Person` qua microdata `itemprop` — duplicate với JSON-LD Organization. **Không gây lỗi rich result**, nhưng tăng noise. Astra → Customizer → Header/Footer → tắt schema microdata nếu có option (theme version 4+ có).

### MP-3 — `BreadcrumbList.position` dùng string
- Rank Math output `"position":"1"` (string). Đáng ra integer. Test Rich Results vẫn pass nhưng theo schema spec dùng integer. Theo dõi update Rank Math; không cần fix tay.

### MP-4 — ImageObject hotlink stock + caption tiếng Anh
- Home dùng `images.unsplash.com/photo-1501004318641-...` (hotlink Unsplash). Post/about dùng Pexels stock với caption tiếng Anh «fish fry, sea food…». Bản quyền + Image SEO yếu.
- **Fix:** Upload ảnh chuyên nghiệp own-domain, đặt alt tiếng Việt liên quan SKU.

### MP-5 — Thêm **WebSite SearchAction** đã có; thêm **SiteNavigationElement** cho menu chính
- Đã có SearchAction (tốt). Có thể thêm WebSite-level `inLanguage: vi` sau khi sửa locale.

---

## 6. Low Priority (P3) — backlog

- **Service** schema cho từng nhóm dịch vụ (gia công hương theo yêu cầu, nếu có).
- **Review/AggregateRating** — chỉ thêm khi có review thật (không bịa).
- **VideoObject** nếu sau này có video sản phẩm/giới thiệu nhà máy.
- **JobPosting** nếu tuyển dụng.

---

## 7. Loại schema **KHÔNG** dùng (deprecated / restricted)

| Schema | Trạng thái | Ghi chú |
|---------|-------------|---------|
| **FAQ** | Restricted (Aug 2023) | Chỉ áp dụng với site **chính phủ / y tế authority**. Trầm Hương là B2B thực phẩm → **KHÔNG dùng FAQ schema** dù có FAQ trên trang. |
| HowTo | Deprecated 09/2023 | Không dùng. |
| SpecialAnnouncement | Deprecated 31/07/2025 | Không dùng cho «Thông báo lịch nghỉ Tết». |
| Dataset, ClaimReview, VehicleListing, EstimatedSalary, CourseInfo, LearningVideo, Practice Problem | Đã retire 2025 | Không liên quan ngành B2B hương liệu. |

---

## 8. Generated Schema (sẵn để dán)

Toàn bộ JSON-LD đã sinh nằm trong **`seomachine\audits\generated-schema.json`** với 6 mục:

1. `organization` — thay thế `Organization` hiện tại (có `name` đúng dấu, address, contactPoint, sameAs, foundingDate).
2. `local-business` — `LocalBusiness` cho footer toàn site (Local SEO).
3. `website` — `WebSite` + SearchAction với `inLanguage: vi`.
4. `contact-page` — cho `/lien-he/`, có `mainEntity` Organization + ContactPoint.
5. `about-page` — cho `/gioi-thieu/`.
6. `product` — template Product B2B đầy đủ với `offers` (PriceSpecification «Liên hệ báo giá»), `sku`, `brand`, `category`.
7. `blog-posting` — template `BlogPosting` cho `/tin-tuc/{slug}/`.

> **Cách triển khai:**
> - Cách 1 (khuyên dùng): Cấu hình lại Rank Math (Settings → Local SEO + post type schemas) — schema sẽ auto-generate đúng.
> - Cách 2 (override): Dán JSON-LD này vào theme footer/MU-plugin (đảm bảo **server-side render**, không inject qua JS — theo guidance Google 12/2025 cho JS rendering).
> - Sau khi deploy, test bằng [Google Rich Results Test](https://search.google.com/test/rich-results) cho mỗi URL.

---

## 9. Test sau khi fix (checklist)

- [ ] [Rich Results Test](https://search.google.com/test/rich-results?url=https://huonglieutramhuong.com.vn/) cho `/`, `/gioi-thieu/`, `/lien-he/`, `/san-pham/{slug}/`, `/tin-tuc/{slug}/` → 0 lỗi
- [ ] Schema Markup Validator (schema.org) → mọi block valid
- [ ] GSC → Enhancements → không còn cảnh báo «Duplicate field BreadcrumbList»
- [ ] `Organization.name` toàn site = «Công ty TNHH Đầu Tư Thương Mại Trầm Hương»
- [ ] `inLanguage` = `vi` toàn site
- [ ] Trang chủ schema **không** còn `@type: Article`
- [ ] Trang Product có `offers.priceCurrency: VND` + `offers.availability: InStock` (hoặc PreOrder)
- [ ] LocalBusiness JSON-LD có address chính xác Hóc Môn
- [ ] `/lien-he/` không còn meta UK demo
- [ ] Author Person sameAs gỡ `soontech.click`

---

*Schema audit · skill `seo-schema` · output trong `seomachine\audits\`. Tham chiếu chéo: `seo-audit-…md`, `seo-technical-…md`.*
