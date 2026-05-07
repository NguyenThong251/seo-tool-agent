# Hướng Dẫn Bắt Đầu Nhanh

Khởi động SEO Machine trong **10 phút** ⚡

## Bước 1: Cài Dependencies (2 phút)

```bash
# Cài Python dependencies cho các module phân tích
pip install -r data_sources/requirements.txt
```

## Bước 2: Cấu Hình Context Files (5 phút)

Điền thông tin doanh nghiệp vào **3 file bắt buộc**:

### 1. Brand Voice (`context/brand-voice.md`)
- Xác định 3-5 trụ cột voice
- Bổ sung hướng dẫn tone
- Thêm danh sách nên/không nên viết

💡 **Mẹo**: Xem `examples/castos/brand-voice.md` để tham khảo mẫu đầy đủ

### 2. Features (`context/features.md`)
- Liệt kê tính năng sản phẩm/dịch vụ
- Them value proposition
- Nêu rõ các điểm khác biệt chính

### 3. Writing Examples (`context/writing-examples.md`)
- Copy/paste 3-5 bai blog tot nhat
- Dán toàn bộ nội dung (không chỉ trích đoạn)
- Ghi rõ vì sao từng bài được xem là tốt

**Không bắt buộc nhưng nên có**:
- `internal-links-map.md` - Bản đồ các trang quan trọng
- `target-keywords.md` - Bổ sung keyword research

## Bước 3: Tạo Bài Viết Đầu Tiên (3 phút)

```bash
# Mở project trong Claude Code
claude-code .

# Research chủ đề
/research [your topic]

# Xem research brief trong thư mục /research/

# Viết bài
/write [your topic]

# Kiểm tra /drafts/ để xem bài viết + optimization reports
```

## Xong! 🎉

Bạn đã có:
- ✅ A comprehensive, SEO-optimized article (2000+ words)
- ✅ Meta elements (title, description, keywords)
- ✅ SEO optimization report
- ✅ Internal linking suggestions
- ✅ Keyword analysis

## Bước Tiếp Theo

**Để publish:**
1. Review bài viết trong `/drafts/`
2. Chỉnh sửa lần cuối nếu cần
3. Copy to your CMS
4. Publish and watch it rank!

**Để nâng chất lượng:**
- Add more writing examples to `context/writing-examples.md`
- Refine your brand voice in `context/brand-voice.md`
- Map more internal links in `context/internal-links-map.md`

## Lệnh Phổ Biến

```bash
# Core workflow
/research [topic]           # Research trước khi viết
/write [topic]              # Tạo bài mới
/article [topic]            # Quy trình viết rút gọn
/rewrite [topic]            # Cập nhật bài cũ
/optimize [file]            # Đánh bóng SEO lần cuối
/scrub [file]               # Xóa dấu vết AI
/publish-draft [file]       # Publish len WordPress

# Analysis
/analyze-existing [URL]     # Phân tích bài hiện có
/performance-review         # Ưu tiên dựa trên analytics
/priorities                 # Ma trận ưu tiên nội dung

# Research
/research-serp [keyword]    # SERP analysis
/research-gaps              # Khoảng trống nội dung đối thủ
/research-trending          # Chủ đề đang tăng
/research-topics            # Topic clusters

# Landing pages
/landing-write [topic]      # Tao landing page
/landing-audit [file]       # Audit lỗi CRO
/landing-research [topic]   # Research positioning
```

## Cần Hỗ Trợ?

- Tài liệu đầy đủ: xem `README.md`
- Ví dụ thực tế: xem thư mục `examples/castos/`
- Issues: https://github.com/TheCraigHewitt/seomachine/issues

---

**Pro Tip**: Chất lượng output phụ thuộc trực tiếp vào chất lượng context files. Hãy đầu tư thời gian điền đầy đủ.
