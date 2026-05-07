# Internal Link Map × Target Keywords — Trầm Hương

Domain: **https://huonglieutramhuong.com.vn**  
Đồng bộ với: `brand-knowledge-huonglieutramhuong.md`.

Mục đích: Cho writer/agent biết **trang đích**, **primary/secondary KW** gợi ý và **anchor mẫu** khi nội liên trong bài `/tin-tuc/`, `/ung-dung/` và các trang sản phẩm.

> **Quy ước URL** (đã xác minh trên site 06/05/2026):
> - Trang Sản phẩm gốc: `/san-pham/`
> - Taxonomy WooCommerce: `/product-category/huong-ngot/...`, `/product-category/huong-man/...`, `/product-category/phu-gia-thuc-pham/`
> - Trang chính: `/gioi-thieu/`, `/lien-he/`, `/tin-tuc/` *(không phải `/ve-chung-toi/`)*
> - URL sản phẩm đơn lẻ: `/san-pham/[slug-san-pham]/`

---

## A. Hub trung tâm (luôn có thể link về)

| URL / pattern đích | Primary KW (VN) | Secondary / EN | Anchor gợi ý |
|--------------------|-----------------|----------------|----------------|
| `/` | hương liệu trầm hương · công ty trầm hương | huong lieu tram huong, TRAM HUONG | «Trầm Hương – nhà phân phối hương liệu nhập khẩu», «về nhà máy/phân phối hương liệu thực phẩm» |
| `/san-pham/` | hương liệu thực phẩm · danh mục hương liệu | food flavor vietnam wholesale | «danh mục **hương liệu thực phẩm**», «kho **sản phẩm hương liệu** Trầm Hương» |
| `/gioi-thieu/` | công ty trầm hương · hương liệu tp hcm | — | «**giới thiệu Trầm Hương**», «quy trình **nhập khẩu & chứng từ**» |
| `/lien-he/` | mua hương liệu thực phẩm tại tphcm · báo giá hương liệu | nhà phân phối Hóc Môn | «**nhận báo giá sỉ**», «liên hệ **0989 247 217**» |
| `/tin-tuc/` | kiến thức hương liệu thực phẩm | — | «**bài viết & kiến thức** hương liệu» |

---

## B. Theo nhóm ngành — pillars (xác nhận trên menu WooCommerce)

Taxonomy hai nhánh chính: **Hương Ngọt** & **Hương Mặn** + **Phụ Gia Thực Phẩm**. Bài blog ngành nên đặt trong `/tin-tuc/` rồi trỏ về taxonomy + sản phẩm.

| Pillar / Hub | URL chính (canonical) | Primary KW | Secondary / Long-tail |
|---------------|------------------------|------------|-------------------------|
| Hương Ngọt (tổng) | `/product-category/huong-ngot/` | hương ngọt thực phẩm · hương liệu bánh kẹo nước giải khát | hương dạng lỏng tan trong nước cho NGK |
| └ Hương Trái Cây | `/product-category/huong-ngot/huong-trai-cay/` | hương trái cây thực phẩm | hương xoài/vải/me/dưa lưới |
| └ Hương Trà | `/product-category/huong-ngot/huong-tra/` | hương liệu trà | trà đen / trà xanh / oolong |
| └ Hương Cà Phê | `/product-category/huong-ngot/huong-ca-phe/` | hương liệu cà phê | cà phê chồn, cà phê Đông Đức |
| └ Hương Sữa | `/product-category/huong-ngot/huong-sua/` | hương kem sữa | hương sữa cho kem, sữa chua |
| └ Hương Các Loại Hạt | `/product-category/huong-ngot/huong-cac-loai-hat/` | hương hạt thực phẩm | hạnh nhân, óc chó… |
| Hương Mặn (tổng) | `/product-category/huong-man/` | hương mặn thực phẩm · hương liệu mì ăn liền | seasoning savory B2B |
| └ Hương Thủy Sản | `/product-category/huong-man/huong-thuy-san/` | hương hải sản · hương tôm/mực | snack hải sản, mì tôm |
| └ Hương Thịt | `/product-category/huong-man/huong-thit/` | hương thịt nướng · hương bò | xúc xích, mì gói thịt |
| └ Hương Gia Vị | `/product-category/huong-man/huong-gia-vi/` | hương liệu gia vị | tỏi phi, ngũ vị hương, tiêu sọ |
| └ Hương Rau Củ | `/product-category/huong-man/huong-rau-cu/` | hương rau củ thực phẩm | hương khoai lang, hành phi |
| Phụ Gia Thực Phẩm | `/product-category/phu-gia-thuc-pham/` | phụ gia thực phẩm nhập khẩu | bột béo, chất ổn định, nhũ hoá |

**Anchor ví dụ (ngành mì):** «**hương liệu cho dây chuyền mì ăn liền**», «combo **tiêu sọ và tỏi phi** phổ biến trong seasoning bag».

---

## C. Chi tiết sản phẩm chính (spoke URLs)

Đặt **primary = tên cụm sản phẩm**. Slug ví dụ: `/san-pham/huong-dua-bot/` hoặc `/huong-dua-bot/` — thống nhất một pattern trên CMS.

| Sản phẩm | Primary KW | Biến thể / không dấu | Cross-link cụm ngành |
|----------|-----------|-----------------------|-----------------------|
| Dừa bột | hương dừa bột · coconut flavour powder vietnam | huong dua bot | Bánh kẹo · kem · NGO |
| Dừa nước | hương dừa nước | huong dua nuoc | Beverage carton |
| Cà phê chồn | hương cà phê chồn | huong cafe chon | Cà phê hòa tan |
| Café Đông Đức | hương cà phê đông đức | huong cafe dong duc | Rang xay, extract |
| Tỏi phi | hương tỏi phi thực phẩm | — | Gia vị, mì seasoning |
| Me / Xoài / Vải / Dưa lưới / Mía … | các cụm tương ứng + «thực phẩm» | long-tail trong §7 brand knowledge | Theo bảng trái cây NGK/bánh trong knowledge |
| Bộ nhóm «mặn» (bò, tôm, nước mắm…) | cụm sản phẩm + *hương liệu thực phẩm nhập khẩu* | — | Gia vị, mì, xúc xích |

**Quy tắc anchor:** Ưu tiên ** cụm mô tả + tên SP**, không tái lập y hệt Primary trên mọi liên kết (đổi cách diễn đạt: «**mùi dừa dạng bột** trong kem», «COA và **xuất xứ Singapore/HQ** cho dừa bột».

---

## D. Geo & local-commercial

| KW | Landing đề xuất | Anchor |
|----|------------------|--------|
| mua hương liệu thực phẩm tại tphcm | `/lien-he/` + GBP | «**đặt mẫu tại TP.HCM**» |
| nhà phân phối hương liệu thực phẩm Hóc Môn | `/ve-chung-toi/` | «nhà máy/phân phối khu **Hóc Môn**» |
| hương me thực phẩm giá sỉ | `/[sp-me]` + lien-he | «**giá sỉ me** trong mẻ thử nhỏ» |

---

## E. Tiếng Anh (commercial international)

*(Dùng khi có trang `/en/` sau này; tạm thời chèn vào FAQ hoặc block «Export» trong bài pillar.)*

| EN cluster | Keywords | Link nội bộ sang |
|------------|----------|-------------------|
| Flavor distributor VN | food flavor manufacturer Vietnam | `/huong-lieu/` |
| Coconut powder B2B | coconut flavor powder supplier Ho Chi Minh | SP dừa bột |
| Liquid flavour RTD | food flavoring agent Vietnam wholesale | hub NGK |

---

## F. Ma trận liên kết nhanh (theo chủ đề bài đang viết)

**Khi viết:** *Blog về seasoning mì*  
→ Hub: `/ung-dung/mi-an-lien/` (khi có) hoặc category mì · Spoke: hương bò · hương tôm · tiêu sọ · tỏi phi · `/lien-he/`.

**Khi viết:** *Case bánh có dừa*  
→ SP dừa bột *và* dừa nước · Hub bánh · CTA báo giá.

**Khi viết:** *FAQs chứng nhận*  
→ `/ve-chung-toi/` + block Organization schema + không claim vượt ngoài CO/CQ được phép công khai.

---

## G. Canonical & cannibal hoá

| Chủ đề | Canonical trang | Notes |
|---------|-----------------|------|
| Cùng tên hương ngọt/ngành khác nhau | 1 URL SP + rel canonical về phiên «đầy đủ nhất» | Tránh hai URL `/huong-hoa-nhai-ngot` và `/jasmine-snack/` trùng intent |
| Bài Knowledge «là gì» vs trang SP | Bài pillar → không target cùng H1 như SP | pillar = informational, SP = commercial |

---

## H. Theo dõi cập nhật

**Mỗi khi:**
- Publish SP mới → thêm 1 block vào mục **C** của file này *và* trong `internal-links-map.md`.
- Đổi slug/category → sửa cột URL; giữ redirects 301.

---

*Tài liệu sống — sửa bằng commit rõ ngày khi taxonomy website thực tế được xác nhận trong CMS.*
