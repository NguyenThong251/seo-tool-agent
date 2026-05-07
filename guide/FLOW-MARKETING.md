# Flow Marketing — SEO & Content (Workspace)

Tài liệu này nằm trong `seomachine/guide/`: mô tả **luồng vận hành** từ brand intake → kỹ thuật → content → publish → đo lường, dùng chung `commands` / `skills` của SEO Machine.

- **Setup kỹ thuật (môi trường, `.env`, API):** xem [`./SETUP.md`](./SETUP.md)
- **Danh sách skill & gợi ý input:** xem [`./SKILLS-GUIDE.md`](./SKILLS-GUIDE.md)
- **Cấu trúc thư mục & mapping output:** xem [`./ENGINE-STRUCTURE.md`](./ENGINE-STRUCTURE.md)
- **Brand knowledge mẫu (intake):** xem [`../brand/brand-knowledge-huonglieutramhuong.md`](../brand/brand-knowledge-huonglieutramhuong.md)
- **Bản master đầy đủ (Phase 1–6 chi tiết + ví dụ domain):** xem [`./MARKETING-SKILLS-MASTER-GUIDE.md`](./MARKETING-SKILLS-MASTER-GUIDE.md)

---

## Nguồn skill (3 hệ)

| Nguồn               | Vai trò                                                              |
| ------------------- | -------------------------------------------------------------------- |
| **marketingskills** | CRO, copywriting, content strategy, analytics…                       |
| **claude-seo**      | Audit kỹ thuật, schema, sitemap, local, drift…                       |
| **seomachine**      | Pipeline `/research` → `/write` → `/optimize` → publish + `context/` |

---

## Kiến trúc tổng thể

```text
FOUNDATION (1 lần)
  brand knowledge + product-marketing-context + seomachine/context/
        │
        ├─ SEO kỹ thuật (claude-seo)
        ├─ Content pipeline (seomachine)
        └─ Growth & CRO (marketingskills)
        │
        └─ Đo lường & kiểm tra (GSC/GA4 + review định kỳ)
```

---

## Skill map theo mục đích

| Mục tiêu              | Dùng trước                           | Bổ trợ                                          |
| --------------------- | ------------------------------------ | ----------------------------------------------- |
| Audit tổng thể        | `/seo audit <url>`                   | `/seo technical`, `/seo schema`, `/seo sitemap` |
| Chiến lược & cluster  | `content-strategy`, `/cluster`       | `site-architecture`                             |
| Viết bài theo keyword | `/research …` → `/write …`           | `copywriting`, `/optimize <file>`               |
| Chuyển đổi B2B        | `page-cro`, `form-cro`               | `email-sequence`, `analytics-tracking`          |
| Ưu tiên lại nội dung  | `/performance-review`, `/priorities` | `/seo drift compare`, `/analyze-existing`       |
| Local & authority     | `/seo local`, `/seo maps`            | `directory-submissions`, `/seo backlinks`       |

---

## Phase 0 — Brand intake & foundation (làm 1 lần)

1. **Crawl domain gốc → tạo / cập nhật brand-knowledge** trong [`../brand/`](../brand/) (prompt mẫu nằm trong file brand).
2. **Đồng bộ `../context/`:** `brand-voice.md`, `features.md`, `seo-guidelines.md`, `internal-links-map.md`, `target-keywords.md`.
3. **Skill `product-marketing-context`** → tạo `.claude/product-marketing-context.md`.
4. **Audit baseline:** `/seo audit`, `/seo technical`, `/seo schema`, `/seo sitemap` trên domain đang triển khai (ví dụ `https://huonglieutramhuong.com.vn`).

Deliverable: backlog P1/P2, baseline index/CWV, danh sách trang sửa trước khi publish hàng loạt.

---

## Phase 1–6 (tóm tắt)

| Phase | Trọng tâm                                            |
| ----- | ---------------------------------------------------- |
| 1     | Site architecture, schema, sitemap & technical fix   |
| 2     | Topic cluster, đối thủ, ma trận ưu tiên keyword      |
| 3     | Pipeline: research → write → optimize → QA → publish |
| 4     | CRO landing, form, email nurture, GEO/AI search      |
| 5     | Local SEO, directory, backlinks                      |
| 6     | GA4/GSC, performance review, refresh nội dung, drift |

Chi tiết từng bước, lệnh mẫu và checklist dài: [`../../MARKETING-SKILLS-MASTER-GUIDE.md`](../../MARKETING-SKILLS-MASTER-GUIDE.md).

---

## Vận hành hằng ngày / tuần / tháng

### Daily

```text
Chọn keyword ưu tiên → /research → /write → /optimize
→ QA + CTA/proof theo brand → /publish-draft
```

### Weekly

```text
/performance-review → /priorities → spot-check /seo technical [domain]
→ rà KPI: ranking, organic clicks, leads → chọn 3–5 bài cần update
```

### Monthly

```text
/seo audit [domain] → /seo drift compare [domain]
→ /analyze-existing [url tụt] → /rewrite nếu cần
→ báo cáo tháng: wins, blockers, kế hoạch tháng sau
```

---

## Checklist publish (B2B SEO)

- Intent khớp (informational / commercial).
- Có thông tin sản phẩm & ứng dụng ngành; không copy nguyên văn từ domain khác.
- CTA B2B rõ: báo giá, mẫu thử, tư vấn kỹ thuật.
- Internal link về danh mục / sản phẩm liên quan.
- Slug, title, meta, schema tối thiểu đã chỉnh.
- Ghi log ngày publish / URL / keyword mục tiêu.

---

## Bảng theo dõi triển khai (gợi ý)

| Nhóm việc        | Nhịp       | KPI gợi ý                        |
| ---------------- | ---------- | -------------------------------- |
| Research + viết  | Hàng ngày  | 3–4 bài chất/tuần                |
| Kỹ thuật + audit | Tuần/tháng | Giảm lỗi P1, index hợp lệ        |
| CRO + lead       | Tuần       | Tăng submit form / lead chất     |
| Analytics        | Tuần       | Ưu tiên đúng chủ đề theo dữ liệu |

---

## Flow một trang (nhớ nhanh)

```text
SETUP (1 lần): context + brand + audit baseline + schema/sitemap
TUẦN: priority → /research → /write → /optimize → publish → /repurpose (tuỳ)
THÁNG: audit + drift + rewrite bài tụt + cập nhật local nếu có
```

---

_Cập nhật: 2026-05. Nguồn tổng hợp: marketingskills, claude-seo, seomachine._
