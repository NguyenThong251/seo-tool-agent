# SEO Guidelines — Trầm Hương (huonglieutramhuong.com.vn)

Tài liệu này thay thế mẫu Castos/podcast — áp cho **nhà phân phối & sản xuất hương liệu thực phẩm B2B** tại Việt Nam.

**Nguồn định hướng:** `brand-knowledge-huonglieutramhuong.md`.

**Giới hạn dự án:** Nội dung trên **.com.vn** phải **HOÀN TOÀN ORIGINAL** — không copy nguyên văn từ domain `.com`.

---

## 1. Chiều dài & định dạng nội dung

| Loại trang | Gợi ý độ dài |
|------------|----------------|
| Trang chủ / About | Theo layout; các block có **heading rõ**, USP bullets |
| Trang nhóm SP (pillar category) | 1.200–2.000 từ (nếu là trang chủ nhóm có nội dung) |
| Trang sản phẩm đơn lẻ | 800–1.600 từ + bảng thông số chuẩn (đã định nghĩa trong `features.md`) |
| Blog / `/ung-dung/` / `/tin-tuc/` | 1.200–2.800 từ; pillar ngành 2.500–4.000 từ tối đa |

- **Không cố nhồi từ** để đủ quota — mỗi đoạn phục vụ một ý có giá trị (ứng dụng, quy trình, quy định, FAQs).
- Bài có thể tách serie nếu quá rộng (ví dụ: ngành mì chia 3 phần: thị trường / lựa chọn hương / QA).

---

## 2. Từ khóa — nghiên cứu & bố cục

### Trước khi viết
1. Chọn **1 primary keyword** (thường 1 cụm sản phẩm hoặc ngành + hương liệu).  
2. Chọn **3–6 secondary** (synonym có dấu/không dấu, TA + TV).  
3. Liệt kê cụm **commercial** («báo giá», «mua», «nhà phân phối», «TP.HCM», «Hóc Môn», «nhập khẩu», «giá sỉ»).

### Placement bắt buộc (primary)
- **Title** trong ~50–65 ký tự (VN + brand khi thích hợp)
- **Meta description** 150–160 ký tự, có benefit + **CTA** (gọi / báo giá)
- **H1** một lần, gần nghĩa với primary
- Đoạn **đầu 100–150 từ** có primary hoặc biến thể tự nhiên
- **Slug** latin, gạch nối, có từ khóa lõi («huong-dua-bot»…)
- **Ít nhất 1–2 H2** mang biến thể/long-tail liên quan

### Tiếng Việt + không dấu
- Chuẩn hóa: `hương liệu thực phẩm`, `huong lieu thuc pham` — không spam cả hai dạng trong cùng một câu nhưng xen kẽ hợp lý nếu cần (URL/alt/meta EN).

### Tránh nhồi từ
Viết một đoạn tự nhiên; đọc thành tiếng để đảm bảo không lặp cùng cụm 5 lần/đoạn.

---

## 3. Kiến trúc tiêu đề (H1 > H2 > H3)

- **Một H1** duy nhất — thường trùng ý Title nhưng có thể mở rộng một chút.
- **Không nhảy cấp** H2 → H4.
- Blog dài nên có **TOC** hoặc H2 cứ mỗi ~300–500 từ.

---

## 4. Meta & URL

### Title templates (gợi ý)
- `[Primary Keyword] | Trầm Hương – Nhập khẩu & phân phối`
- `Mua/Báo giá [Product] nhập khẩu TP.HCM – Trầm Hương`
- `Ứng dụng [hương] trong [ngành] — hướng dẫn B2B`

### Meta description
Công thức: **[Vấn đề/ngành] + đề xuất giá trị + USP chứng từ + CTA.**

### URL (`/slug-rut-gon`)

Ước lược cấu trúc chiến lược trong knowledge:

```
/                          — Trang chủ
/huong-lieu/               — Danh mục chính (pillar)
/huong-[san-pham]/         — Trang cụ thể từng hương
/ung-dung/                  — Hub ứng dụng theo ngành
/tin-tuc/                   — Blog tin & kiến thức
/ve-chung-toi/              — Thương hiệu, chứng nhận
/lien-he/                   — Báo giá B2B
```

*(Điều chỉnh slug thực tế trên WooCommerce/CMS — không bịa slug đã có nếu chưa xác minh trong site)*

---

## 5. Internal linking

Xem **`internal-link-map-target-keyword.md`** và `internal-links-map.md`.

- **Mỗi bài/blog:** ít nhất **3**, tốt nhất **4–6** internal link ngữ cảnh.
- **Anchor:** mô tả (ví dụ «**hương dừa bột** cho bánh kẹo», «danh mục **phụ gia thực phẩm**») — không dùng «click here».
- **Liên kết chéo** giữa: trang nhóm SP ↔ trang chi tiết cùng cluster ngành (mì ↔ hương bò ↔ hương tôm…).
- **Pillar–spoke:** mỗi bài `/ung-dung/` trỏ về trang `/huong-lieu/` hoặc SP liên quan.

---

## 6. External linking & E-E-A-T

- Trích dẫn **quy chuẩn** (ByT, ATTP, ngành F&B) khi nói quy định — link nguồn chính phủ/tổ chức khi có.
- Thống kê thị trường: ghi rõ **năm** và nguồn.
- **Không** liên kết tới đối thủ trực tiếp trừ khi so sánh có kiểm soát (thường không cần cho B2B nhỏ).

---

## 7. Hình ảnh

- **Tên file:** `huong-dua-bot-tram-huong.jpg` (latin, gạch nối).
- **Alt:** mô tả đúng nội dung + từ khóa khi hợp lý; ~125 ký tự.
- **Nén** WebP/AVIF; kích thước phù hợp mobile.

---

## 8. Schema (Rank Math / dev)

Khi publish (hoặc brief dev):
- **Organization** + **LocalBusiness** (địa chỉ Hóc Môn, điện thoại)
- **Product** trên trang SP (giá «Liên hệ» / `priceValidUntil` nếu có)
- **Article** / **BlogPosting** cho `/tin-tuc/`, `/ung-dung/`
- **breadcrumb** JSON-LD

---

## 9. GEO / AI search (căn song song Google)

- **Câu trả lời trực tiếp** trong 1–2 câu đầu cho query «là gì / dùng khi nào / khác gì…».
- Khối **Key takeaways** (blockquote 3–5 gạch) sau intro.
- **FAQ** phần cuối: 4–6 câu theo tiếng nói **procurement**.
- Ngày **cập nhật** và tác giả có tên (không chỉ «admin»).

---

## 10. Kỹ thuật & vận hành (nhắc nhanh)

- **Sitemap XML** và **robots.txt** phải sống; submit GSC/Bing (`bao-cao-audit-seo-ky-thuat-*.md` nếu đã có).
- Đặt **`lang="vi"`** hoặc `vi-VN` khi chỉ có một locale (audit kỹ thuật trước đó có gợi ý).
- Tối ưu **Google Business Profile** cho địa chỉ HCMC/Hóc Môn.

---

## 11. Checklist trước khi xuất bản

**Nội dung**
- [ ] Primary đã vào Title, H1, intro, 1+ H2, kết luận
- [ ] Không trùng nội dung với trang khác trong site (canonical/cannibal)
- [ ] CTA báo giá / hotline khi thích hợp

**Kỹ thuật on-page**
- [ ] Meta title/description duy nhất
- [ ] Slug súc tích
- [ ] 3+ internal links từ bản đồ

**Brand**
- [ ] Theo `brand-voice.md` — B2B, có chứng từ, không hype vô căn cứ

**Đa phương tiện & AI**
- [ ] Featured snippet đủ (`## [Câu hỏi]` + đoạn 40–65 từ)
- [ ] FAQs thực tế (PAA hoặc từ sales)

---

## 12. Gợi ý tần suất & chỉ số

- Giai đoạn đẩy authority: **3–4** bài chất/tuần (theo kiến nghị knowledge base — điều chỉnh theo capacity).
- Theo dõi: impressions/clicks queries sản phẩm và «mua báo giá» location.

---

**Nguyên tắc:** SEO phục vụ **độ tin cậy B2B** và **ráp được vào báo giá thật**. Nếu một từ khóa không thể biện minh trong phòng QA thực phẩm, không chen vào chỉ để có traffic.
