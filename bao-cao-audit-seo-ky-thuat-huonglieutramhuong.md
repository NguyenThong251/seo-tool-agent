# Báo cáo Technical SEO — huonglieutramhuong.com.vn

**URL:** https://huonglieutramhuong.com.vn/  
**Ngày kiểm tra:** 06/05/2026  
**Phạm vi:** Technical SEO (crawl/index, HTTPS, sitemap, robots, headers, tín hiệu kỹ thuật cơ bản)

**Ghi chú:** Báo cáo dựa trên kiểm tra trực tiếp (HTTP headers, `robots.txt`, URL sitemap, HTML meta). Không có truy cập Google Search Console — nên đối chiếu coverage, CWV field data trong GSC.

---

## Tóm tắt điều hành

Site chạy **WordPress** (LiteSpeed, Cloudflare, Rank Math SEO). **Chuyển hướng HTTP→HTTPS và www→apex** hoạt động ổn.

**Ưu tiên số 1:** **Toàn bộ luồng XML sitemap đang lỗi** — `robots.txt` khai báo sitemap nhưng URL đích trả **404**; WordPress `/wp-sitemap.xml` redirect về URL đó rồi cũng 404 — ảnh hưởng rõ đến **khám phá URL và cập nhật index**.

**Ưu tiên số 2:** Tín hiệu **ngôn ngữ** (`lang`, Open Graph locale, schema `inLanguage`) đang **`en-US`** trong khi nội dung và thị trường là **tiếng Việt** — kém tối ưu cho tìm kiếm tại VN.

**Ưu tiên số 3:** Đo **Core Web Vitals** (PSI/GSC); bổ sung **HSTS**/security headers nếu chưa có ở edge.

---

## Phát hiện Technical SEO

### 1. XML Sitemap & khám phá URL

| Hạng mục | Mô tả |
|----------|--------|
| **Vấn đề** | `robots.txt` chỉ đến `https://huonglieutramhuong.com.vn/sitemap_index.xml` nhưng endpoint **404**. `wp-sitemap.xml` **301** → `sitemap_index.xml`, sau đó **404**. Các slug thử: `page-sitemap.xml`, `post-sitemap.xml`, `product-sitemap.xml` — đều **404**. |
| **Mức độ ảnh hưởng** | **Cao** |
| **Bằng chứng** | Kiểm tra `curl`/fetch: `sitemap_index.xml` → HTTP 404; `robots.txt` có dòng `Sitemap: .../sitemap_index.xml`. |
| **Khắc phục** | **Rank Math → Sitemap:** bật module, regenerate/flush; kiểm tra xung đột plugin sitemap; rule LiteSpeed/Cloudflare chặn `*.xml`; **Settings → Permalinks** — Save để làm mới rewrite. Nếu Rank Math chưa ổn: dùng sitemap lõi WP (`/wp-sitemap.xml`) **không** redirect sang URL chết. Cập nhật `robots.txt` nếu URL sitemap thay đổi; gửi lại **Google Search Console** và **Bing Webmaster**. |
| **Ưu tiên** | **1 — Khẩn** |

---

### 2. Canonical & phiên bản host (www / http)

| Hạng mục | Mô tả |
|----------|--------|
| **Vấn đề** | Không phát hiện lỗi lớn trong phạm vi kiểm tra. |
| **Mức độ ảnh hưởng** | Thấp (duy trì cấu hình đúng) |
| **Bằng chứng** | `http://huonglieutramhuong.com.vn/` → **301** → `https://huonglieutramhuong.com.vn/`. `https://www.huonglieutramhuong.com.vn/` → **301** → apex. Canonical trang chủ: `https://huonglieutramhuong.com.vn/`. |
| **Khắc phục** | Giữ một phiên bản host chính (đang không www); đảm bảo WP **Site Address** và **WordPress Address** nhất quán. |
| **Ưu tiên** | Thấp |

---

### 3. Robots.txt & crawl cho Google

| Hạng mục | Mô tả |
|----------|--------|
| **Vấn đề** | `User-agent: *` được `Allow: /`. Cloudflare có khối chặn một số bot AI; **không ảnh hưởng Googlebot cốt lõi**. `Disallow` hợp lý cho `wp-admin`, log WooCommerce, tham số `add-to-cart`. |
| **Mức độ ảnh hưởng** | Thấp (Google); trung bình nếu mục tiêu có AIO/GEO. |
| **Bằng chứng** | Nội dung file `robots.txt` được tải trực tiếp. |
| **Khắc phục** | Chỉ chỉnh nếu có chiến lược hiển thị trên công cụ AI tìm kiếm riêng. |
| **Ưu tiên** | Thấp |

---

### 4. Tốc độ & Core Web Vitals

| Hạng mục | Mô tả |
|----------|--------|
| **Vấn đề** | Chưa có số đo LCP/INP/CLS trong báo cáo này. Response `cf-cache-status: DYNAMIC` — phụ thuộc cache origin/plugin. |
| **Mức độ ảnh hưởng** | Chưa xếp hạng; CWV + UX là yếu tố xếp hạng/phần hiển thị. |
| **Bằng chứng** | Headers trả về khi HEAD trang chủ. |
| **Khắc phục** | Chạy [PageSpeed Insights](https://pagespeed.web.dev/) trên trang chủ + mẫu category/product; tối ưu ảnh/font/JS chủ đề; cấu hình cache LiteSpeed + Cloudflare. Đối chiếu **GSC → Core Web Vitals**. |
| **Ưu tiên** | **2** (sau khi xử lý sitemap) |

---

### 5. HTTPS & HTTP security headers

| Hạng mục | Mô tả |
|----------|--------|
| **Vấn đề** | HTTPS hoạt động; trong mẫu header trang chủ **không thấy** `Strict-Transport-Security`. Không thấy rõ `Content-Security-Policy` / `X-Frame-Options` trong mẫu đã grep. |
| **Mức độ ảnh hưởng** | HSTS: trung bình (bảo mật, trust). CSP: tùy rủi ro. |
| **Bằng chứng** | `curl -sI` `https://huonglieutramhuong.com.vn/`. |
| **Khắc phục** | Bật HSTS trên Cloudflare sau khi chắc HTTPS toàn site; cân nhắc bộ header bảo mật (Careful rollout với CSP). |
| **Ưu tiên** | Trung bình |

---

### 6. Cấu trúc URL & WordPress

| Hạng mục | Mô tả |
|----------|--------|
| **Vấn đề** | Có WordPress **shortlink** — thường ổn nếu canonical đúng. Ví dụ trên UI: nhãn tiếng Việt nhưng slug `/category/plant-care` — lệch chủ đề **hương liệu** (SEO thông tin + IA). |
| **Mức độ ảnh hưởng** | Trung bình |
| **Bằng chứng** | Nội dung trích trang chủ. |
| **Khắc phục** | Chuẩn hóa slug theo chủ đề/từ khóa VN; 301 sau khi đổi. |
| **Ưu tiên** | Trung bình |

---

### 7. Ngôn ngữ document & structured data locale

| Hạng mục | Mô tả |
|----------|--------|
| **Vấn đề** | `<html lang="en-US">`, `og:locale` = `en_US`, schema JSON-LD `inLanguage` = `en-US` trong khi nội dung chủ đạo tiếng Việt. |
| **Mức độ ảnh hưởng** | **Trung bình–cao** (tín hiệu ngôn ngữ/snippet cho thị trường VN) |
| **Bằng chứng** | Meta/HTML trang chủ. |
| **Khắc phục** | Đặt ngôn ngữ site WordPress **`vi`**; chỉnh theme/Rank Math cho locale `vi` hoặc `vi-VN`; đảm bảo schema đồng bộ. |
| **Ưu tiên** | **2** |

---

## Ghi chú nội dung / UX (liên quan chất lượng trang)

Phần **hero** còn **copy demo tiếng Anh về “plants”** không khớp thương hiệu hương liệu Trầm Hương — nên thay trong đợt chỉnh nội dung/UI (ảo ảnh hưởng E-E-A-T và chủ đề).

---

## Kế hoạch hành động (đã sắp xếp)

1. **Khẩn:** Sửa sitemap Rank Math/rewrite — **`sitemap_index.xml` hoặc `wp-sitemap.xml`** trả **200 + XML hợp lệ**; cập nhật `robots.txt` nếu URL khác; submit lại GSC/Bing.  
2. **Cao:** Sửa **ngôn ngữ/locale** toàn site (`vi`) và schema/Open Graph cho đồng bộ.  
3. **Trung bình:** Đo **CWV** và tối ưu theo chỉ số cụ thể; cache trang/queries.  
4. **Tiếp theo:** HSTS và security headers; chuẩn hóa slug danh mục.  

---

## Tài nguyên cần có để audit sâu hơn

- Quyền **Google Search Console** (coverage, lỗi sitemap crawl, excluded URLs).  
- Xác nhận **staging**/WAF có chặn `*.xml` hay không chỉ trong môi trường production.  

---

## Phụ lục: checklist nhanh

- [ ] `https://huonglieutramhuong.com.vn/sitemap_index.xml` (hoặc sitemap chủ đích) → **200 OK**  
- [ ] `robots.txt` dòng `Sitemap:` trùng URL thực tế có hiệu lực  
- [ ] GSC: gửi sitemap mới và theo dõi “Couldn’t fetch”  
- [ ] `<html lang="...">` = `vi` hoặc `vi-VN`  
- [ ] PSI + GSC Core Web Vitals cho URL mẫu  
- [ ] Kiểm tra HSTS sau khi bật (preload tùy chính sách domain)
