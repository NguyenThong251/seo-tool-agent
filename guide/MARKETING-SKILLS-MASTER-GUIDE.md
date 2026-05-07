# 🚀 FLOW-MARKETING MASTER GUIDE

> **Bản tóm tắt trong workspace (relative từ `seomachine/`):** [`seomachine/guide/FLOW-MARKETING.md`](seomachine/guide/FLOW-MARKETING.md)

## Luồng vận hành SEO Marketing theo business cho `huonglieutramhuong.com.vn`

> **3 nguồn skill đang dùng:**
>
> - **marketingskills** (Corey Haines) — 40+ marketing skills: CRO, copywriting, SEO, growth
> - **claude-seo** (AgriciDaniel) — 21 SEO sub-skills kỹ thuật sâu + audit tool
> - **seomachine** (TheCraigHewitt) — Content pipeline tự động hóa + Python analytics

---

## 📐 KIẾN TRÚC TỔNG THỂ

```
┌─────────────────────────────────────────────────────────┐
│              FOUNDATION (Làm 1 lần duy nhất)            │
│   brand knowledge + product context + seomachine context│
└─────────────────────────┬───────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────────┐
│  SEO KỸ     │  │  CONTENT     │  │  GROWTH &        │
│  THUẬT      │  │  PIPELINE    │  │  CONVERSION      │
│ (claude-seo)│  │(seomachine)  │  │(marketingskills) │
└──────────────┘  └──────────────┘  └──────────────────┘
        │                  │                  │
        └──────────────────┴──────────────────┘
                           │
                    ┌──────▼──────┐
                    │  ĐO LƯỜNG  │
                    │  & KIỂM TRA │
                    └─────────────┘
```

---

## 🎯 SKILL MAP THEO MỤC ĐÍCH

| Mục tiêu | Skill/Command nên dùng trước | Skill/Command bổ trợ |
| --- | --- | --- |
| Audit tổng thể website | `/seo audit <url>` | `/seo technical`, `/seo schema`, `/seo sitemap` |
| Lên kế hoạch SEO theo business | `content-strategy`, `/cluster` | `seo-plan`, `site-architecture` |
| Viết bài theo keyword có ý định mua | `/research <keyword>` -> `/write <keyword>` | `copywriting`, `/optimize <file>` |
| Tăng chuyển đổi từ traffic B2B | `page-cro`, `form-cro` | `email-sequence`, `analytics-tracking` |
| Theo dõi hiệu suất và ưu tiên lại | `/performance-review`, `/priorities` | `/seo drift compare`, `/analyze-existing` |
| Mở rộng local authority | `/seo local`, `/seo maps` | `directory-submissions`, `/seo backlinks` |

---

## PHASE 0 — BRAND INTAKE & FOUNDATION (Tuần 1 — Làm 1 lần)

### 🎯 Mục tiêu: tạo "bộ não business" để mọi skill chạy đúng ngữ cảnh

Nếu thiếu bước này, output thường bị generic, sai sản phẩm, sai ICP.

---

### BƯỚC 0.1 — Crawl domain gốc và tạo brand-knowledge

**File chính:** `seomachine/brand/brand-knowledge-huonglieutramhuong.md`

**Prompt intake mẫu:**

```text
https://huonglieutramhuong.com/ hãy crawl và tạo file markdown brand-knowledge đầy đủ cho business.
Mục tiêu: cho AI marketing đọc để triển khai skill SEO/CRO/content và đẩy từ khóa lên top cho domain mới huonglieutramhuong.com.vn.
Yêu cầu: tổng hợp công ty, định vị, sản phẩm, ngành ứng dụng, ICP, pain points, USP, CTA, dữ liệu liên hệ, từ khóa thương hiệu, đề xuất content pillar, và ghi rõ nguồn crawl.
```

**Nguồn crawl tối thiểu cần có:**

- `https://huonglieutramhuong.com/`
- `https://huonglieutramhuong.com/gioi-thieu.html`
- `https://huonglieutramhuong.com/lien-he.html`

---

### BƯỚC 0.2 — Đồng bộ vào context mà seomachine đọc trực tiếp

Điền các file trong `seomachine/context/`:

- `brand-voice.md`
- `features.md`
- `seo-guidelines.md`
- `internal-links-map.md`
- `target-keywords.md`

---

### BƯỚC 0.3 — Khởi tạo Product Marketing Context cho marketing skills

**Skill dùng:** `product-marketing-context`
**Output:** `.claude/product-marketing-context.md`

Gợi ý: lấy dữ liệu từ file brand ở bước 0.1 để điền nhanh 12 mục (overview, audience, pain points, differentiation, objections, voice, proof points, goals).

---

### BƯỚC 0.4 — Audit baseline trước khi sản xuất content

```bash
/seo audit https://huonglieutramhuong.com.vn
/seo technical https://huonglieutramhuong.com.vn
/seo schema https://huonglieutramhuong.com.vn
/seo sitemap https://huonglieutramhuong.com.vn
```

**Deliverables bắt buộc:**

- backlog lỗi kỹ thuật ưu tiên P1/P2
- baseline indexation + CWV
- danh sách trang cần sửa trước khi publish hàng loạt

---

## PHASE 1 — SEO KỸ THUẬT (Tuần 1–2)

### 🎯 Mục tiêu: Site sạch về kỹ thuật trước khi làm content

---

### BƯỚC 1.1 — Cấu trúc Site Architecture

**Skill dùng:** `marketingskills/skills/site-architecture`

Xây dựng cấu trúc URL chuẩn:

```
/                                  → Trang chủ
/huong-lieu-thuc-pham/            → Danh mục tổng
/huong-lieu-thuc-pham/trai-cay/   → Sub-category trái cây
/huong-[ten-san-pham]/            → Trang sản phẩm (VD: /huong-dua-bot/)
/ung-dung/                        → Trang ứng dụng theo ngành
/ung-dung/mi-an-lien/             → Hương liệu cho mì ăn liền
/tin-tuc/                         → Blog
/ve-chung-toi/                    → Giới thiệu
/lien-he/                         → Liên hệ
```

**Lệnh chạy trong Claude Code:**

```
/seo plan local   (cho local business tại Hóc Môn, TP.HCM)
```

---

### BƯỚC 1.2 — Schema Markup

**Skill dùng:** `claude-seo` → `/seo schema` + `marketingskills/skills/schema-markup`

Schema cần thiết cho từng loại trang:

| Trang          | Schema type                  |
| -------------- | ---------------------------- |
| Trang chủ      | Organization + LocalBusiness |
| Trang sản phẩm | Product + Offer              |
| Trang blog     | Article + BreadcrumbList     |
| Trang liên hệ  | LocalBusiness + ContactPoint |

**Chạy:**

```bash
/seo schema https://huonglieutramhuong.com.vn
# → Nhận gợi ý schema JSON-LD, copy vào CMS
```

**✅ Test kết quả:** https://search.google.com/test/rich-results

---

### BƯỚC 1.3 — Sitemap & Technical Fix

**Skill dùng:** `claude-seo`

```bash
/seo sitemap generate    # Tạo sitemap XML
/seo technical https://huonglieutramhuong.com.vn   # Fix 9 loại lỗi kỹ thuật
```

**Checklist kỹ thuật cần pass:**

- [ ] Sitemap.xml submit lên Google Search Console
- [ ] robots.txt đúng
- [ ] HTTPS hoạt động
- [ ] Mobile-friendly (Core Web Vitals INP < 200ms, LCP < 2.5s, CLS < 0.1)
- [ ] Canonical tags đúng
- [ ] 404 pages được xử lý
- [ ] Internal links không bị broken

---

## PHASE 2 — KEYWORD RESEARCH & CONTENT STRATEGY (Tuần 2–3)

### 🎯 Mục tiêu: Biết chính xác viết gì, viết cho ai, từ khóa nào

---

### BƯỚC 2.1 — Xây dựng Topic Clusters

**Skill dùng:** `marketingskills/skills/content-strategy` + `seomachine` → `/cluster`

**5 Pillar chính cho huonglieutramhuong.com.vn:**

```
PILLAR 1: Hương liệu thực phẩm (tổng quát)
├── hương liệu thực phẩm là gì
├── phụ gia thực phẩm vs hương liệu
├── hương liệu dạng lỏng vs dạng bột
└── cách chọn hương liệu cho sản xuất

PILLAR 2: Hương liệu theo sản phẩm (từng loại)
├── hương dừa bột / hương dừa nước
├── hương cà phê chồn / cà phê Đông Đức
├── hương me / hương xoài / hương vải
├── hương tỏi phi / hương tiêu sọ
└── [100+ trang sản phẩm riêng biệt]

PILLAR 3: Hương liệu theo ngành
├── hương liệu cho mì ăn liền
├── hương liệu cho bánh kẹo
├── hương liệu cho nước giải khát
├── hương liệu cho snack chips
└── hương liệu cho xúc xích chả lụa

PILLAR 4: Kiến thức & Hướng dẫn
├── xu hướng hương liệu thực phẩm
├── tiêu chuẩn nhập khẩu hương liệu vào VN
├── cách sử dụng hương liệu đúng liều lượng
└── bảo quản hương liệu đúng cách

PILLAR 5: Local / B2B
├── nhà cung cấp hương liệu tại TPHCM
├── mua hương liệu thực phẩm giá sỉ
└── hương liệu nhập khẩu Hóc Môn
```

**Chạy trong Claude Code:**

```bash
/cluster "hương liệu thực phẩm"
/cluster "hương dừa thực phẩm"
/cluster "phụ gia thực phẩm"
```

---

### BƯỚC 2.2 — Competitor Analysis

**Skill dùng:** `marketingskills/skills/competitor-profiling` + `seomachine` research scripts

```bash
# Trong Claude Code
/seo competitor-pages https://huonglieutramhuong.com.vn

# Python scripts của seomachine
python3 research_competitor_gaps.py
python3 seo_competitor_analysis.py # Toàn bộ từ khóa theo cluster + scoring chua có credit nhưng có thể dựa theo
```

**Tìm:** Content gap mà đối thủ chưa có → đây là cơ hội lên top nhanh nhất.

---

### BƯỚC 2.3 — Keyword Priority Matrix

**Chạy:**

```bash
python3 research_priorities_comprehensive.py
python3 research_quick_wins.py   # Từ khóa dễ lên top nhất
```

**Scoring của seomachine (8 yếu tố):**

- Volume (25%), Position (20%), Intent (20%), Competition (15%)
- Cluster (10%), CTR (5%), Freshness (5%), Trend (5%)

**✅ Output mục tiêu:** File `research/keyword-priority-matrix.md` với 50 từ khóa được xếp hạng ưu tiên

---

## PHASE 3 — CONTENT PRODUCTION PIPELINE (Tuần 3 trở đi, liên tục)

### 🎯 Mục tiêu: Sản xuất 3–4 bài/tuần theo quy trình chuẩn

---

### QUY TRÌNH CHUẨN CHO MỖI BÀI VIẾT

```
[1] RESEARCH → [2] WRITE → [3] AUTO-OPTIMIZE → [4] QA → [5] PUBLISH
   (5 phút)    (tự động)    (tự động)          (15 phút)  (1 phút)
```

---

#### BƯỚC 3.1 — Research

**Chạy trong Claude Code (seomachine):**

```bash
/research hương liệu cho mì ăn liền
```

**Output tự động:**

- Primary + secondary keywords
- Top 10 competitor analysis
- Content gaps
- Recommended outline
- Internal linking strategy
- Meta elements preview

**Lưu tại:** `research/brief-huong-lieu-mi-an-lien-[date].md`

---

#### BƯỚC 3.2 — Write

```bash
/write hương liệu cho mì ăn liền
```

**Output tự động (2000–3000+ từ):**

- Bài viết hoàn chỉnh H1/H2/H3
- SEO-optimized content theo context files
- Internal & external links
- Meta title + description + keywords
- SEO checklist

**Auto-trigger 4 agents:**

1. SEO Optimizer → kiểm tra on-page
2. Meta Creator → tạo nhiều lựa chọn meta
3. Internal Linker → gợi ý liên kết nội bộ
4. Keyword Mapper → phân tích mật độ từ khóa

**Lưu tại:** `drafts/huong-lieu-mi-an-lien-[date].md`

---

#### BƯỚC 3.3 — Optimize & QA

```bash
/optimize drafts/huong-lieu-mi-an-lien-[date].md
```

**Checklist QA thủ công (15 phút):**

- [ ] SEO score ≥ 75/100
- [ ] Title tag 50–60 ký tự, có từ khóa chính
- [ ] Meta description 150–160 ký tự, có CTA
- [ ] H1 duy nhất, chứa từ khóa
- [ ] Từ khóa xuất hiện ở đoạn đầu tiên
- [ ] Ít nhất 2–3 internal links
- [ ] Ít nhất 1 external link (nguồn uy tín)
- [ ] Alt text cho ảnh
- [ ] URL slug ngắn, có từ khóa
- [ ] Tone B2B, chuyên nghiệp, có dữ liệu/ví dụ thực tế

---

#### BƯỚC 3.4 — Copywriting nâng cao (nếu cần)

**Skill dùng:** `marketingskills/skills/copywriting`

Áp dụng các framework:

- **AIDA** (Attention → Interest → Desire → Action) cho landing page sản phẩm
- **PAS** (Problem → Agitate → Solution) cho blog giải quyết pain point
- **FAB** (Feature → Advantage → Benefit) cho trang sản phẩm chi tiết

---

#### BƯỚC 3.5 — Distribute Content

```bash
/repurpose drafts/[article].md
```

**Output repurpose tự động:**

- LinkedIn post (B2B reach)
- Reddit post (cho cộng đồng ngành F&B)
- Email newsletter snippet

**Skill dùng:** `marketingskills/skills/social-content`

---

## PHASE 4 — CRO & CONVERSION (Tuần 4 trở đi)

### 🎯 Mục tiêu: Chuyển traffic thành leads B2B

---

### BƯỚC 4.1 — Tối ưu Landing Page

**Skill dùng:** `marketingskills/skills/page-cro`

**Cho trang sản phẩm (VD: /huong-dua-bot/):**

- Hero: Tên sản phẩm + lợi ích B2B ngay đầu trang
- Social proof: Thương hiệu lớn đang dùng (Cholimex, Acecook...)
- Thông số kỹ thuật rõ ràng (dạng, xuất xứ, hạn dùng)
- CTA: "Yêu cầu mẫu thử miễn phí" / "Nhận báo giá sỉ"
- Trust signals: Logo nhà sản xuất, chứng nhận nhập khẩu

**Chạy:**

```bash
/landing-audit https://huonglieutramhuong.com.vn/huong-dua-bot/
/landing-write trang sản phẩm hương dừa bột B2B
```

---

### BƯỚC 4.2 — Form & Lead Capture

**Skill dùng:** `marketingskills/skills/form-cro`

Form liên hệ B2B tối ưu:

- Tên công ty (required)
- Họ tên người liên hệ (required)
- SĐT (required)
- Sản phẩm quan tâm (dropdown)
- Nhu cầu số lượng (optional)
- CTA: "Gửi yêu cầu báo giá" (không phải "Submit")

---

### BƯỚC 4.3 — Email Sequence (Lead Nurturing)

**Skill dùng:** `marketingskills/skills/email-sequence`

Chuỗi email sau khi form được gửi:

```
Email 1 (ngay lập tức): Xác nhận nhận yêu cầu + giới thiệu sản phẩm
Email 2 (ngày 2): Catalog PDF + bảng giá sỉ
Email 3 (ngày 5): Case study khách hàng cùng ngành
Email 4 (ngày 10): Mời gửi mẫu thử miễn phí
Email 5 (ngày 20): Follow-up + hỏi phản hồi
```

---

### BƯỚC 4.4 — AI SEO (GEO — Generative Engine Optimization)

**Skill dùng:** `claude-seo` → `/seo geo`

Tối ưu để AI (ChatGPT, Google AI Overview) cite website khi ai hỏi về hương liệu thực phẩm:

```bash
/seo geo https://huonglieutramhuong.com.vn
/research-ai-citations "hương liệu thực phẩm nhập khẩu"
```

**Chiến lược:**

- Trang FAQ chuẩn structured data Q&A Schema
- Câu trả lời rõ ràng cho câu hỏi = "hương liệu thực phẩm là gì"
- Mention trên các platform: Reddit, Quora, diễn đàn ngành F&B

---

## PHASE 5 — LOCAL SEO & AUTHORITY (Tháng 2 trở đi)

### BƯỚC 5.1 — Google Business Profile

**Skill dùng:** `claude-seo` → `/seo local` + `/seo maps`

```bash
/seo local https://huonglieutramhuong.com.vn
/seo maps geo-grid "hương liệu thực phẩm" "Hóc Môn TPHCM"
```

**Checklist GBP:**

- [ ] Đăng ký Google Business Profile
- [ ] Category: "Nhà cung cấp hóa chất thực phẩm" hoặc "Food ingredient supplier"
- [ ] Địa chỉ chính xác: 3/21 Ấp 4, Xã Đông Thạnh, Hóc Môn, TP.HCM
- [ ] SĐT: 0989 247 217
- [ ] Ảnh sản phẩm, kho hàng (10+ ảnh)
- [ ] Đăng bài weekly

---

### BƯỚC 5.2 — Directory Submissions

**Skill dùng:** `marketingskills/skills/directory-submissions`

Submit lên:

- Vietrade (Cục Xúc tiến Thương mại)
- Vietnam Yellow Pages
- Hotfrog.vn
- Muaban.net
- B2B Vietnam platforms
- Các hiệp hội ngành thực phẩm VN

---

### BƯỚC 5.3 — Backlink Strategy

**Skill dùng:** `claude-seo` → `/seo backlinks`

```bash
/seo backlinks https://huonglieutramhuong.com.vn
```

**Target backlinks:**

- Guest post trên blog ngành F&B
- Mention trong các bài viết về "nguyên liệu thực phẩm" trên Tạp chí Công Thương
- Partner link từ các hiệp hội doanh nghiệp Hóc Môn

---

## PHASE 6 — ĐO LƯỜNG & TỐI ƯU LIÊN TỤC

### BƯỚC 6.1 — Setup Analytics

**Skill dùng:** `marketingskills/skills/analytics-tracking`

```bash
/seo google gsc https://huonglieutramhuong.com.vn   # Search Console
/seo google ga4 https://huonglieutramhuong.com.vn   # GA4
/seo google pagespeed https://huonglieutramhuong.com.vn
```

**KPI cần theo dõi:**

| Metric               | Mục tiêu tháng 1 | Tháng 3 | Tháng 6 |
| -------------------- | ---------------- | ------- | ------- |
| Organic clicks/tháng | 200              | 1,000   | 5,000   |
| Keywords top 10      | 5                | 30      | 100     |
| Pages indexed        | 20               | 80      | 200     |
| Form submissions     | 5                | 20      | 50      |
| SEO score trung bình | 60               | 75      | 85      |

---

### BƯỚC 6.2 — Performance Review

**Chạy hàng tuần:**

```bash
/performance-review       # Analytics-driven content priorities
/priorities               # Content prioritization matrix
python3 seo_baseline_analysis.py   # SEO baseline tracking
python3 research_performance_matrix.py
```

---

### BƯỚC 6.3 — Content Update Cycle

**Chạy hàng tháng:**

```bash
/analyze-existing https://huonglieutramhuong.com.vn/huong-dua-bot/
/rewrite [bài viết cần cập nhật]

# SEO Drift — phát hiện thay đổi thứ hạng
/seo drift baseline https://huonglieutramhuong.com.vn   # tháng đầu
/seo drift compare https://huonglieutramhuong.com.vn    # tháng sau
```

---

## 📋 LỊCH THỰC HIỆN TỔNG QUAN

| Tuần     | Phase    | Việc làm                          | Skill sử dụng                               |
| -------- | -------- | --------------------------------- | ------------------------------------------- |
| 1        | Setup    | Tạo context files, audit kỹ thuật | product-marketing-context, claude-seo audit |
| 2        | SEO tech | Schema, sitemap, fix lỗi kỹ thuật | claude-seo schema/technical/sitemap         |
| 3        | Strategy | Keyword research, topic clusters  | content-strategy, seomachine research       |
| 4–6      | Content  | 3–4 bài/tuần theo pipeline        | seomachine /research /write /optimize       |
| 7–8      | CRO      | Tối ưu landing page, form, email  | page-cro, form-cro, email-sequence          |
| 9–10     | Local    | GBP, directory, backlinks         | seo-local, directory-submissions            |
| Liên tục | Measure  | Weekly review, monthly rewrite    | analytics, seo-drift, performance           |

---

## ⚙️ VẬN HÀNH FLOW-MARKETING (KHÔNG LẶP LẠI PHẦN SETUP)

> Phần setup kỹ thuật đã tách sang `seomachine/guide/SETUP.md`. Trong tài liệu này chỉ tập trung cách dùng skill để ra kết quả business.

### Daily Flow (mỗi ngày)

```text
[08:30] Chọn 1 keyword ưu tiên từ priority matrix
[09:00] /research [keyword]
[09:20] /write [keyword]
[10:00] /optimize [draft-file]
[10:30] QA checklist + bổ sung proof/CTA theo brand
[11:00] /publish-draft [draft-file]
```

### Weekly Flow (mỗi tuần)

```text
1) /performance-review
2) /priorities
3) /seo technical [domain] (spot-check)
4) Rà 3 nhóm KPI: ranking, organic clicks, leads
5) Chọn 3-5 bài cần update hoặc mở rộng
```

### Monthly Flow (mỗi tháng)

```text
1) /seo audit [domain]
2) /seo drift compare [domain]
3) /analyze-existing [url tụt hạng]
4) /rewrite [bài cần refresh]
5) Tổng hợp báo cáo tháng: wins, blockers, kế hoạch tháng sau
```

### Checklist Publish chuẩn B2B SEO

- Search intent khớp (informational/commercial)
- Bài có dữ liệu sản phẩm và ứng dụng theo ngành
- Có CTA B2B rõ: báo giá, mẫu thử, tư vấn kỹ thuật
- Có internal links về trang danh mục + trang sản phẩm
- Đã set slug, title, meta, schema tối thiểu
- Đã ghi ngày publish vào log triển khai

### Bảng theo dõi triển khai cho 1 business đang vận hành

| Nhóm việc | Nhịp độ | Chủ sở hữu | KPI đầu ra |
| --- | --- | --- | --- |
| Research + Writing | Hàng ngày | Content/SEO | 3-4 bài chất lượng/tuần |
| Technical + Audit | Hàng tuần/tháng | SEO lead | Giảm lỗi kỹ thuật, tăng index hợp lệ |
| CRO + Lead capture | Hàng tuần | Marketing | Tăng tỉ lệ form submit B2B |
| Analytics review | Hàng tuần | Analyst/Owner | Quyết định đúng ưu tiên nội dung |

---

## 🔁 FLOW TÓM TẮT 1 TRANG

```
SETUP (1 lần)
└─ Điền product-marketing-context.md + 5 context files seomachine
└─ /seo audit → fix lỗi kỹ thuật → /seo schema → /seo sitemap

HÀNG TUẦN (liên tục)
└─ Chọn từ khóa từ priority matrix
└─ /research [topic] → /write [topic] → /optimize [file]
└─ QA manual 15 phút → /publish-draft
└─ /repurpose → post LinkedIn / Reddit

HÀNG THÁNG
└─ /performance-review → cập nhật priority list
└─ /seo drift compare → phát hiện keyword nào tụt
└─ /analyze-existing + /rewrite cho bài tụt hạng
└─ Kiểm tra GBP, cập nhật ảnh, đăng bài
```

---

_Tài liệu được tổng hợp từ: marketingskills (Corey Haines), claude-seo (AgriciDaniel), seomachine (TheCraigHewitt)_
_Tùy chỉnh cho business: Công ty TNHH Đầu Tư Thương Mại Trầm Hương — huonglieutramhuong.com.vn_
_Cập nhật: Tháng 5/2026_
