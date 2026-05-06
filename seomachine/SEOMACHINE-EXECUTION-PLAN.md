# SEOMachine Execution Plan — Trầm Hương

Mục tiêu: chạy đúng thứ tự để có kết quả nhanh, không bị rối context.

---

## Phase 0 — Kiểm tra trước khi chạy (1 lần)

Đảm bảo các file context đã có:
- `context/brand-voice.md`
- `context/features.md`
- `context/seo-guidelines.md`
- `context/target-keywords.md`
- `context/internal-link-map-target-keyword.md`
- `context/writing-examples.md`
- `context/style-guide.md`
- `context/competitor-analysis.md`

---

## Phase 1 — Research theo thứ tự ưu tiên

Chạy trong `seomachine/` theo đúng thứ tự:

1. `/research mua hương liệu thực phẩm tại TPHCM`
2. `/research báo giá hương liệu thực phẩm nhập khẩu`
3. `/research COA hương liệu thực phẩm`
4. `/research hương dừa bột dùng trong sản xuất bánh kẹo`
5. `/research phụ gia thực phẩm fat powder`

Kết quả sẽ nằm trong `research/`.

---

## Phase 2 — Write theo đúng thứ tự của research

Sau khi duyệt từng brief, chạy:

1. `/write mua hương liệu thực phẩm tại TPHCM`
2. `/write báo giá hương liệu thực phẩm nhập khẩu`
3. `/write COA hương liệu thực phẩm`
4. `/write hương dừa bột dùng trong sản xuất bánh kẹo`
5. `/write phụ gia thực phẩm fat powder`

Kết quả sẽ nằm trong `drafts/`.

---

## Phase 3 — Optimize và chốt bản publish

Với từng draft:
1. `/optimize drafts/[ten-file].md`
2. Đọc report optimize, sửa các mục High/Critical
3. Chạy lại `/optimize` nếu cần
4. Khi đạt yêu cầu, chuyển bản cuối vào `published/`

---

## Phase 4 — Triển khai sửa trang quan trọng (theo audit)

Ưu tiên sửa ngay:

1. Trang chủ:
   - Dùng file: `output/homepage-core-copy-rewrite-2026-05-06.md`
2. Category Hương Ngọt:
   - Dùng file: `output/category-intro-huong-ngot-rewrite-2026-05-06.md`

Mục tiêu: xử lý lỗi on-page nặng trước, đồng thời nuôi content mới.

---

## Checklist Done cho mỗi bài

- Có primary keyword ở Title + H1 + intro
- Có 3-5 internal links đúng ngữ cảnh
- Có FAQ cuối bài
- Có CTA báo giá/mẫu thử + hotline
- Không sai chính tả thương hiệu "Trầm Hương"
- Không copy nội dung từ domain cũ

