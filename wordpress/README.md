# WordPress Integration Files

Các file trong thư mục này giúp SEO Machine ghi meta fields của Yoast SEO hoặc Rank Math SEO thông qua REST API.

**Chỉ cần chọn MỘT cách**: mu-plugin hoặc `functions.php` snippet. Cả hai cho kết quả tương đương.

---

## Cách A: MU-Plugin (Khuyến dùng)

**File:** `seo-machine-seo-rest.php`

**Cài đặt:**
1. Upload file vao: `wp-content/mu-plugins/seo-machine-seo-rest.php`
2. Tạo thư mục `mu-plugins` nếu chưa có
3. Xong - mu-plugins tự động kích hoạt, không cần bật thủ công

**Ưu điểm:**
- Không bị mất khi update theme
- Khó bị tắt nhầm
- Tách biệt rõ với code theme

---

## Cách B: Functions.php Snippet

**File:** `functions-snippet.php`

**Cài đặt:**
1. Copy noi dung file
2. Dán vào cuối file `functions.php` của theme
3. Hoặc dùng plugin code snippets (WPCode, Code Snippets, ...)

**Ưu điểm:**
- Không cần quản lý thêm file mới
- Hoat dong tot voi code snippet plugins

**Nhược điểm:**
- Có thể bị mất khi đổi/update theme (nếu không dùng child theme)

---

## Code Này Làm Gì

Đăng ký custom REST API fields trên post cho các SEO plugins được hỗ trợ:

- `yoast_seo.focus_keyphrase` → `_yoast_wpseo_focuskw`
- `yoast_seo.seo_title` → `_yoast_wpseo_title`
- `yoast_seo.meta_description` → `_yoast_wpseo_metadesc`
- `rankmath_seo.focus_keyword` → `rank_math_focus_keyword`
- `rankmath_seo.seo_title` → `rank_math_title`
- `rankmath_seo.meta_description` → `rank_math_description`

**API Usage:**
```json
POST /wp-json/wp/v2/posts/{id}
{
  "yoast_seo": {
    "focus_keyphrase": "your target keyword",
    "seo_title": "Your SEO Title | Brand",
    "meta_description": "Your meta description here."
  }
}
```

---

## Bảo Mật

- Bắt buộc xác thực (Application Password)
- User phải có quyền `edit_post`
- Mọi input đều được sanitize bằng `sanitize_text_field()`
