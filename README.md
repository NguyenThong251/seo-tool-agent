# SEO Machine

SEO Machine là workspace hỗ trợ quy trình SEO content: research, viết bài, tối ưu, và publish theo workflow có cấu trúc.

Tài liệu này chỉ giới thiệu nhanh dự án.  
Hướng dẫn cài đặt chi tiết được tách riêng để dễ bảo trì.

## Mục Tiêu

- Chuẩn hóa quy trình tạo nội dung SEO
- Tận dụng `commands`, `agents`, và `skills` để tự động hóa
- Dễ mở rộng theo từng dự án/industry

## Tài Liệu

- Hướng dẫn setup tổng hợp: [`./guide/SETUP.md`](./guide/SETUP.md)
- **Flow marketing SEO & content (vận hành):** [`./guide/FLOW-MARKETING.md`](./guide/FLOW-MARKETING.md)
- Hướng dẫn dùng skills: [`./guide/SKILLS-GUIDE.md`](./guide/SKILLS-GUIDE.md)
- Cấu trúc engine và vận hành: [`./guide/ENGINE-STRUCTURE.md`](./guide/ENGINE-STRUCTURE.md)
- Bản master chi tiết (repo root): [`../MARKETING-SKILLS-MASTER-GUIDE.md`](../MARKETING-SKILLS-MASTER-GUIDE.md)

## Cấu Trúc Chính

- `./.claude/commands/`: workflow commands
- `./.claude/agents/`: specialized agents
- `./.claude/skills/`: skills (bao gồm marketing skills)
- `./context/`: brand voice, keywords, internal links, guidelines
- `./data_sources/`: modules tích hợp nguồn dữ liệu

## Bắt Đầu Nhanh

1. Đọc [`./guide/SETUP.md`](./guide/SETUP.md) và [`./guide/FLOW-MARKETING.md`](./guide/FLOW-MARKETING.md)
2. Điền `.env` theo hướng dẫn
3. Kiểm tra kết nối bằng script test
4. Bắt đầu chạy command workflow
