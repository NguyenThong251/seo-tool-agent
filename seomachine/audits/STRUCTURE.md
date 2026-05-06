# Site Architecture — huonglieutramhuong.com.vn

**Generated:** 06/05/2026 · **Skill:** `seo-sitemap`  
**Total URLs in current sitemap:** **23** (1 home, 7 pages, 1 post, 11 categories, 2 products, 1 blog index)

---

## Cây cấu trúc URL

```
huonglieutramhuong.com.vn/
│
├── /  ──────────────────────────────  (Home / brochure)
│
├── Core pages
│   ├── /san-pham/  ──────────────────  Catalog landing
│   ├── /gioi-thieu/  ────────────────  About company
│   ├── /lien-he/  ───────────────────  Contact / RFQ
│   └── /tin-tuc/  ───────────────────  Blog index
│
├── Policy / utility (no link in primary nav, footer-only)
│   ├── /chinh-sach-bao-mat/
│   ├── /chinh-sach-doi-tra/
│   └── /thanh-toan-va-van-chuyen/
│
├── /tin-tuc/  (1 post hiện có)
│   └── /thong-bao-lich-nghi-tet-duong-lich-2026/
│
├── /product-category/
│   ├── huong-ngot/  ─────────────────  PILLAR Hương Ngọt
│   │   ├── huong-trai-cay/
│   │   ├── huong-tra/
│   │   ├── huong-ca-phe/
│   │   ├── huong-sua/
│   │   └── huong-cac-loai-hat/
│   ├── huong-man/  ──────────────────  PILLAR Hương Mặn
│   │   ├── huong-thuy-san/
│   │   ├── huong-thit/
│   │   ├── huong-gia-vi/
│   │   └── huong-rau-cu/
│   └── phu-gia-thuc-pham/  ──────────  PILLAR Phụ Gia
│
└── /san-pham/  (2 SP đang live)
    ├── huong-hai-san-dang-bot-huong-hai-san-dang-bot/  ⚠️ slug duplicate (cần fix)
    └── huong-ca-phe-arabica-dang-bot/
```

---

## Phân lớp & độ sâu (depth)

| Depth | URL count | Ví dụ |
|-------|-----------|-------|
| **0** | 1 | `/` |
| **1** | 11 | `/san-pham/`, `/gioi-thieu/`, `/lien-he/`, `/tin-tuc/`, 3 policy, 3 cat root, `/thong-bao-…/` |
| **2** | 9 | sub-categories Hương Ngọt (5) + Hương Mặn (4) |
| **3** | 2 | products `/san-pham/{slug}/` |

**Crawl depth:** Mọi URL nằm trong **3 click từ home** → đạt yêu cầu skill `seo-technical` mục 1.

---

## Phân loại theo content type

| Content type | Count | Path pattern |
|--------------|-------|--------------|
| Home | 1 | `/` |
| Page | 7 | `/{slug}/` (gioi-thieu, lien-he, tin-tuc, san-pham, 3 policy) |
| Post | 1 | `/{slug}/` (slug ở root, theo Rank Math template không có `/blog/` hoặc `/tin-tuc/{slug}`) |
| Product category (taxonomy) | 11 | `/product-category/{cat}/[{sub}/]` |
| Product (CPT) | 2 | `/san-pham/{slug}/` |

> **Ghi chú post URL:** Bài blog «Thông báo lịch nghỉ Tết Dương Lịch 2026» có canonical `/thong-bao-lich-nghi-tet-duong-lich-2026/` (slug ở root, không có prefix `/tin-tuc/`). Nếu muốn URL đẹp hơn `/tin-tuc/{slug}/`, đổi **Settings → Permalinks → Custom Structure** sang `/tin-tuc/%postname%/` rồi 301 redirect bài cũ.

---

## Phân tích kiến trúc theo mục đích SEO

### Pillars (3) — đã có taxonomy
- **Hương Ngọt** (`/product-category/huong-ngot/`) — 5 sub: trái cây, trà, cà phê, sữa, các loại hạt.
- **Hương Mặn** (`/product-category/huong-man/`) — 4 sub: thủy sản, thịt, gia vị, rau củ.
- **Phụ Gia Thực Phẩm** (`/product-category/phu-gia-thuc-pham/`).

### Spokes (sản phẩm) — chỉ **2/100+** SKU theo brand knowledge

| SKU đang có | URL | Cần làm |
|-------------|-----|---------|
| Hương hải sản dạng bột | `/san-pham/huong-hai-san-dang-bot-huong-hai-san-dang-bot/` | Sửa slug duplicate; thêm Product schema đầy đủ (xem `generated-schema.json` template `product`) |
| Hương cà phê Arabica dạng bột | `/san-pham/huong-ca-phe-arabica-dang-bot/` | Thêm Product schema offers/sku/brand |

**Theo brand knowledge §3:** site cần publish ~50–100 SKU thực tế (dừa, hoa nhài, xoài, vải, me, dưa lưới, mía, kem sữa, khoai lang, tỏi phi, tiêu sọ, ngũ vị hương, thịt nướng, mực, nước mắm, bộ rượu…). Mỗi SKU sẽ tự vào sitemap khi publish.

### Hub blog — đang trống
`/tin-tuc/` mới có 1 bài (thông báo lịch nghỉ Tết). Cần publish theo `target-keywords.md` & `internal-link-map-target-keyword.md`:
- 5 pillar đầu (xem audit `seo-audit-…md` C4).
- Mỗi pillar 1.500–2.500 từ; trỏ về category + Liên hệ.

---

## Priority targets (cao → thấp) cho re-crawl ngay sau khi sitemap sống

1. `/` — home (sửa H1 + spelling + hero)
2. `/san-pham/` — landing catalog
3. `/product-category/huong-ngot/`, `/huong-man/`, `/phu-gia-thuc-pham/` — 3 pillar
4. `/lien-he/` — sửa meta UK demo + ContactPage schema
5. `/gioi-thieu/` — sửa meta «Since 2013» + AboutPage schema
6. 9 sub-category — nội dung 250–500 từ + FAQ
7. 2 trang sản phẩm — Product schema offers/sku
8. `/tin-tuc/` + 1 bài hiện có — sửa demo «Semac»

---

## URL **không** vào sitemap (chú thích)

| URL | Lý do | Action |
|-----|-------|--------|
| `/feed/` `/comments/feed/` `/san-pham/feed/` | RSS | Để mặc định, không cần action |
| `/?p=37` `/?p=49` … | Short-link | Đã có canonical pretty; không cần action |
| `/wp-admin/*` `/wp-login.php` | Admin | `robots.txt` đã chặn ✅ |
| `/wp-json/*` | REST API | Mặc định không index |
| `/author/quanly/` | Author archive | **Bật `noindex`** trong Rank Math → Titles & Meta → Misc → Author Archives = OFF |
| `/?s=*` | Search results | Rank Math `noindex` mặc định ✅ |
| `/cart/` `/checkout/` `/my-account/` | WooCommerce account/cart (hiện 404, sẽ tạo khi bật cart) | **`noindex`** khi bật |
| `/sitemap.xml` `/wp-sitemap.xml` | Đang 301 về sitemap_index 404 | Sửa Rank Math (đã hướng dẫn ở `VALIDATION-REPORT.md` mục 3) |

---

## Khi catalogue mở rộng (>50k URLs trong tương lai)

Khả năng rất thấp với SKU dự kiến (~100), nhưng nếu có:

```xml
<!-- sitemap_index.xml (Rank Math sẽ tự sinh) -->
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap><loc>.../page-sitemap.xml</loc></sitemap>
  <sitemap><loc>.../post-sitemap.xml</loc></sitemap>
  <sitemap><loc>.../product-sitemap.xml</loc></sitemap>
  <sitemap><loc>.../product_cat-sitemap.xml</loc></sitemap>
</sitemapindex>
```

→ Khi đó, file `seomachine\audits\sitemap.xml` này nên được **gỡ** (chỉ là fallback tạm).

---

## Quality gates (skill `seo-sitemap`)

| Gate | Trạng thái |
|------|-----------|
| ⚠️ WARNING ≥30 location pages | **OK** — site B2B 1 địa chỉ |
| 🛑 HARD STOP ≥50 location pages | **OK** |
| URL count <50.000 / file | **OK** (23) |
| Mọi URL HTTPS canonical | **OK** |
| Không URL noindex | **OK** (đã loại trừ) |
| Không URL redirect | **OK** (đã thay bằng đích 200) |
| `<priority>` `<changefreq>` đã bỏ (Google ignore) | **OK** |

---

*Generated alongside `sitemap.xml` and `VALIDATION-REPORT.md`.  
Reference: `internal-link-map-target-keyword.md`, `seo-audit-…md`, `seo-technical-…md`.*
