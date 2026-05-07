# ENGINE-STRUCTURE (Seomachine)

Tài liệu này mô tả cách engine trong `seomachine` được tổ chức, chạy và vận hành thực tế.

Trọng tâm:
- Mỗi thư mục dùng để làm gì
- Chạy command/prompt nào thì file `.md` rơi vào đâu
- Luồng vận hành end-to-end
- Sơ đồ flow chi tiết
- Cấu trúc file/tree rõ ràng
- Các file Python đang phục vụ nhiệm vụ gì

---

## 1) Cấu Trúc Thư Mục Và Vai Trò

- `./.claude/commands/`: định nghĩa slash commands (workflow chính như `/research`, `/write`, `/optimize`, `/publish-draft`).
- `./.claude/agents/`: các agent chuyên trách (SEO optimizer, content analyzer, internal linker, ...).
- `./.claude/skills/`: bộ skills marketing/SEO/CRO để agent chọn đúng framework.
- `./context/`: nguồn sự thật về brand voice, keyword map, internal links, guideline.
- `./data_sources/modules/`: các module tích hợp data (GSC, GA4, SEO provider, WordPress publisher).
- `./config/`: file cấu hình dự án (ví dụ competitor config).
- `./credentials/`: OAuth/client secrets/token (không commit).
- `./guide/`: tài liệu vận hành (setup, skills, engine structure).

### Thư mục đầu ra nội dung

- `./topics/`: nơi lưu ý tưởng/chủ đề đầu vào.
- `./research/`: nơi lưu research briefs và analysis reports.
- `./drafts/`: nơi lưu bài nháp + báo cáo tối ưu hóa.
- `./rewrites/`: nơi lưu bài viết lại/cập nhật.
- `./review-required/` (nếu dùng): bài cần review thủ công khi không đạt ngưỡng chất lượng.
- `./published/`: bản đã chốt nội dung để xuất bản.
- `./output/`: output phân tích/tài liệu trung gian theo script.
- `./audits/`: báo cáo audit kỹ thuật/SEO tổng hợp.

---

## 2) Cách Engine Chạy

Engine chạy theo 3 lớp:

1. **Command layer** (`.claude/commands`)
   - Nhận prompt dạng slash command.
2. **Agent/Skill layer** (`.claude/agents`, `.claude/skills`)
   - Phân tích, tối ưu, tạo đề xuất theo chuyên môn.
3. **Persistence layer** (các thư mục output)
   - Lưu `.md` theo naming convention để vận hành liên tục.

### Flow tổng quan (Mermaid)

```mermaid
flowchart TD
    U[User Prompt<br/>/research /write /optimize /publish-draft] --> C[Command Layer<br/>.claude/commands]
    C --> A[Agent Layer<br/>.claude/agents]
    C --> S[Skill Layer<br/>.claude/skills]
    A --> M[Python Modules<br/>data_sources/modules]
    S --> M
    M --> DS[Data Sources<br/>GSC / GA4 / SEO Provider / WordPress]
    M --> O1[research/*.md]
    M --> O2[drafts/*.md]
    M --> O3[rewrites/*.md]
    M --> O4[output/*.md]
    M --> O5[audits/*.md]
    M --> WP[WordPress Draft]
```

### Flow chi tiết theo lifecycle bài viết

```mermaid
flowchart LR
    T[topics/*.md] --> R[/research]
    R --> RB[research/brief-*.md]
    RB --> W[/write]
    W --> D[drafts/article-*.md]
    D --> CA[content-analyzer + seo-optimizer + meta/link/keyword agents]
    CA --> DR[drafts/*-report-*.md]
    D --> O[/optimize]
    O --> OR[drafts/optimization-report-*.md]
    OR --> RV[Manual Review]
    RV --> P[published/*.md]
    P --> PD[/publish-draft]
    PD --> WPD[WordPress: status=draft]
```

---

## 3) Mapping Command -> File `.md` Rơi Vào Đâu

## 3.1 Core workflow commands

- `/research [topic]`
  - Output chính: `research/brief-[topic-slug]-[YYYY-MM-DD].md`
  - Mục tiêu: tạo nền research trước khi viết.

- `/write [topic or research brief]`
  - Output chính: `drafts/[topic-slug]-[YYYY-MM-DD].md`
  - Output phụ (tùy agent auto-run): các file report trong `drafts/`, ví dụ:
    - `drafts/content-analysis-[topic-slug]-[YYYY-MM-DD].md`
    - `drafts/seo-report-[topic-slug]-[YYYY-MM-DD].md`
    - `drafts/meta-options-[topic-slug]-[YYYY-MM-DD].md`
    - `drafts/link-suggestions-[topic-slug]-[YYYY-MM-DD].md`
    - `drafts/keyword-analysis-[topic-slug]-[YYYY-MM-DD].md`

- `/optimize [article-file]`
  - Output chính: `drafts/optimization-report-[topic-slug]-[YYYY-MM-DD].md`
  - Mục tiêu: chốt trước publish.

- `/rewrite [topic]`
  - Output chính: `rewrites/[topic]-rewrite-[YYYY-MM-DD].md`

- `/analyze-existing [url|file]`
  - Output chính: `research/analysis-[topic]-[YYYY-MM-DD].md`

- `/publish-draft [file] [--type post|page|custom]`
  - Không tạo file `.md` mới trong repo.
  - Tác vụ chính: push bài sang WordPress dạng Draft qua REST API.

## 3.2 Research chuyên sâu commands

- `/research-serp [keyword]` -> thường lưu report trong `research/` hoặc `output/`
- `/research-gaps` -> `research/`
- `/research-trending` -> `research/`
- `/research-topics` -> `research/`
- `/research-performance` -> `research/` hoặc `output/`
- `/cluster` -> `research/` hoặc `output/` (tùy format command)

---

## 4) Ví Dụ Prompt Và Đầu Ra Thực Tế

## Ví dụ A: Viết bài mới chuẩn SEO

1. Chạy:
   - `/research mua hương liệu thực phẩm tại tphcm`
2. Engine tạo:
   - `research/brief-mua-huong-lieu-thuc-pham-tai-tphcm-2026-05-07.md`
3. Chạy:
   - `/write mua hương liệu thực phẩm tại tphcm`
4. Engine tạo:
   - `drafts/mua-huong-lieu-thuc-pham-tai-tphcm-2026-05-07.md`
   - và các file analysis trong `drafts/`
5. Chạy:
   - `/optimize drafts/mua-huong-lieu-thuc-pham-tai-tphcm-2026-05-07.md`
6. Engine tạo:
   - `drafts/optimization-report-mua-huong-lieu-thuc-pham-tai-tphcm-2026-05-07.md`

## Ví dụ B: Publish WordPress

1. Chạy:
   - `/publish-draft drafts/mua-huong-lieu-thuc-pham-tai-tphcm-2026-05-07.md`
2. Engine:
   - Parse metadata + convert markdown -> HTML
   - Tạo draft post trên WordPress
   - Trả URL edit trong WP Admin

---

## 5) Cấu Trúc File (Tree Mô Tả Nhanh)

```text
seomachine/
├── .claude/
│   ├── commands/              # Slash commands workflow
│   ├── agents/                # Chuyên gia phân tích/tối ưu
│   └── skills/                # Marketing/SEO skills
├── context/                   # Brand + SEO context để AI bám theo
├── credentials/               # OAuth/token/key local
├── data_sources/
│   ├── modules/               # Python engine modules
│   ├── config/                # Env/config cho data sources
│   └── README.md
├── topics/                    # Topic input
├── research/                  # Brief và research outputs
├── drafts/                    # Draft bài viết + report tối ưu
├── rewrites/                  # Bài viết lại/cập nhật
├── published/                 # Bản đã chốt nội dung
├── output/                    # Output phân tích/script trung gian
├── audits/                    # Báo cáo audit tổng hợp
├── guide/                     # Tài liệu vận hành
├── wordpress/                 # Plugin/snippet + docs publish WP
├── tests/                     # Unit tests
└── *.py                       # Script research/analysis cấp dự án
```

---

## 6) Phân Tích Sơ Lược Các File Python

## 6.1 Script Python cấp dự án (`seomachine/*.py`)

- `research_quick_wins.py`: tìm quick wins từ ranking/impression/CTR.
- `research_competitor_gaps.py`: phân tích khoảng trống nội dung so với đối thủ.
- `research_priorities_comprehensive.py`: tổng hợp ưu tiên nội dung theo điểm cơ hội.
- `research_performance_matrix.py`: ma trận ưu tiên dựa trên impact/effort/performance.
- `research_serp_analysis.py`: phân tích SERP cho keyword mục tiêu.
- `research_topic_clusters.py`: gom cụm chủ đề/keyword phục vụ pillar-cluster.
- `research_trending.py`: phát hiện chủ đề/keyword đang tăng.
- `seo_baseline_analysis.py`: baseline SEO để theo dõi cải thiện theo thời gian.
- `seo_bofu_rankings.py`: theo dõi keyword BOFU và khả năng chuyển đổi.
- `seo_competitor_analysis.py`: so sánh hiệu suất SEO với competitor set.
- `test_dataforseo.py`: smoke test SEO provider (`serpapi`/`searxng`).

## 6.2 Data source modules (`data_sources/modules/*.py`)

### A. Kết nối dữ liệu bên ngoài

- `google_auth.py`: xử lý auth mode Google (service account / OAuth).
- `google_analytics.py`: đọc dữ liệu GA4 (traffic, engagement, trends).
- `google_search_console.py`: đọc dữ liệu GSC (query, position, CTR, page performance).
- `dataforseo.py`: adapter SEO provider hiện dùng cho `serpapi`/`searxng`.
- `wordpress_publisher.py`: publish markdown lên WordPress qua REST API.
- `data_aggregator.py`: gom dữ liệu đa nguồn (GA4 + GSC + SEO provider) thành một payload.

### B. SEO/content analysis core

- `search_intent_analyzer.py`: xác định search intent.
- `keyword_analyzer.py`: mật độ keyword, phân phối keyword, tín hiệu stuffing.
- `content_length_comparator.py`: so sánh độ dài content với đối thủ SERP.
- `readability_scorer.py`: chấm readability (Flesch/FKGL...).
- `seo_quality_rater.py`: chấm điểm SEO quality tổng thể.
- `content_scorer.py`: điểm chất lượng nội dung (humanity/specificity/structure/SEO/readability).
- `content_scrubber.py`: làm sạch pattern/watermark AI trong markdown.
- `engagement_analyzer.py`: phân tích tín hiệu giữ chân/engagement trong content.
- `competitor_gap_analyzer.py`: tìm gap chủ đề/nội dung so với competitor.
- `article_planner.py`: lập dàn ý bài viết dựa trên data.
- `section_writer.py`: hỗ trợ viết section-level theo khung đã plan.
- `social_research_aggregator.py`: gom tín hiệu từ social/community để bổ sung research.
- `opportunity_scorer.py`: chấm điểm cơ hội theo nhiều yếu tố.

### C. CRO/landing modules

- `above_fold_analyzer.py`: audit phần above-the-fold.
- `cta_analyzer.py`: phân tích CTA placement/chất lượng CTA.
- `trust_signal_analyzer.py`: phân tích trust signals (social proof, guarantees, ...).
- `landing_page_scorer.py`: chấm điểm tổng thể landing page.
- `landing_performance.py`: hiệu suất landing từ dữ liệu analytics/search.
- `cro_checker.py`: checklist CRO readiness/quality gate.

---

## 7) Vận Hành Chuẩn (SOP ngắn)

1. Chuẩn bị `context/*` đầy đủ.
2. Tạo topic trong `topics/`.
3. Chạy `/research`.
4. Chạy `/write`.
5. Chạy `/optimize`.
6. Review thủ công (nếu cần), sau đó move sang `published/`.
7. Chạy `/publish-draft` để đẩy lên WordPress.

---

## 8) Naming Convention Khuyến Nghị

- Topic slug: lowercase + dấu gạch ngang.
- Có ngày trong tên file để trace lifecycle.
- Không ghi đè file cũ, giữ lịch sử theo từng ngày/chu kỳ.

Ví dụ:
- `brief-huong-lieu-ca-phe-2026-05-07.md`
- `huong-lieu-ca-phe-2026-05-07.md`
- `optimization-report-huong-lieu-ca-phe-2026-05-07.md`

---

## 9) Checklist Khi “Không Thấy File”

- Kiểm tra command đã chạy đúng format chưa.
- Kiểm tra quyền ghi file trong workspace.
- Kiểm tra path trong command có đúng thư mục không.
- Kiểm tra `.env` nếu command liên quan API (GSC/GA4/WordPress/SEO provider).
