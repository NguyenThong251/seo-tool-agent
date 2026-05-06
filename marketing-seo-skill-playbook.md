# Marketing SEO Skill Playbook
> Tận dụng tối đa 3 repo: `marketingskills` · `claude-seo` · `seomachine`  
> Mục tiêu: có được kỹ năng marketing chuyên nghiệp, vận dụng đúng skill đúng lúc đúng mục đích

---

## Tổng quan Flow

```
[Phase 1] Nghiên cứu & Strategy     →  marketingskills
[Phase 2] SEO Audit kỹ thuật        →  claude-seo
[Phase 3] Sản xuất content / scale  →  seomachine + marketingskills
[Phase 4] Growth & Conversion loop  →  marketingskills (nâng cao)
[Phase 5] Monitor & lặp lại         →  claude-seo drift + seomachine priorities
```

---

## Bước 0 — Cài đặt môi trường (1 lần duy nhất)

### Yêu cầu
- Node.js ≥ 18
- Python ≥ 3.10
- Claude Code đã cài: `npm install -g @anthropic-ai/claude-code`
- Anthropic API key đã set: `export ANTHROPIC_API_KEY=sk-...`

### Cài marketingskills (dùng toàn cục ở mọi project)

```bash
# Cài tất cả 32 marketing skills
npx skills add coreyhaines31/marketingskills

# Hoặc cài từng skill cụ thể
npx skills add coreyhaines31/marketingskills --skill page-cro copywriting research

# Kiểm tra danh sách
npx skills add coreyhaines31/marketingskills --list
```

Skills sẽ cài vào `.agents/skills/` và symlink vào `.claude/skills/` cho Claude Code.

### Cài claude-seo (dùng cho mọi site, cài global)

```bash
# macOS / Linux
git clone --depth 1 https://github.com/AgriciDaniel/claude-seo.git
bash claude-seo/install.sh

# Windows (PowerShell)
git clone --depth 1 https://github.com/AgriciDaniel/claude-seo.git
powershell -ExecutionPolicy Bypass -File claude-seo\install.ps1

# Hoặc qua Claude Code plugin
/plugin marketplace add AgriciDaniel/claude-seo
/plugin install claude-seo@AgriciDaniel-claude-seo
```

Sau khi cài: skills sẽ ở `~/.claude/skills/seo/` và `~/.claude/skills/seo-*/`

### Cài seomachine (tạo workspace riêng cho từng business)

```bash
# Clone về thư mục riêng theo tên business
git clone https://github.com/TheCraigHewitt/seomachine.git my-business-content
cd my-business-content

# Cài Python dependencies (GA4, Search Console, DataForSEO)
pip install -r data_sources/requirements.txt
```

### Setup context cho seomachine (BẮT BUỘC trước khi dùng)

Điền đầy đủ 7 file trong `context/`:

| File | Nội dung cần điền |
|---|---|
| `product-overview.md` | Mô tả sản phẩm, tính năng, lợi ích |
| `target-audience.md` | ICP, demographics, pain points |
| `brand-voice.md` | Giọng văn, tone, style |
| `target-keywords.md` | Từ khoá chính, secondary, cluster |
| `competitor-analysis.md` | Đối thủ, điểm mạnh yếu |
| `content-examples.md` | Mẫu bài viết tốt của bạn |
| `seo-guidelines.md` | Đã có sẵn best practices, review lại |

---

## Phase 1 — Nghiên cứu thị trường & Strategy

**Tool:** `marketingskills` · Chạy trong: Claude Code hoặc Claude.ai  
**Mục đích:** Xây nền tảng — ICP, messaging, landing page, conversion baseline

### 1.1 Nghiên cứu ICP & thị trường

```
Prompt Claude Code:
"Help me research and define my ICP for [mô tả sản phẩm/dịch vụ]"
"Analyze my target market for [business category]"
"Who are my best customers and what do they care about?"
```

Skill kích hoạt: `research` → output: ICP document, market segments, pain points

### 1.2 Xây dựng messaging & value proposition

```
"Define the core value proposition for [sản phẩm]"
"Write a messaging framework: headline, subheadline, 3 key benefits"
"What makes us different from [competitor A] and [competitor B]?"
```

Skill kích hoạt: `messaging` → output: messaging doc dùng xuyên suốt mọi content

### 1.3 Viết copy landing page

```
"Write homepage copy for my SaaS [mô tả]"
"Write a landing page for [sản phẩm] targeting [ICP]"
"Write hero section: headline, subheadline, CTA, social proof"
```

Skill kích hoạt: `copywriting` → output: draft landing page copy

### 1.4 Tối ưu conversion (CRO baseline)

```
"Help me optimize this landing page for conversions"
"Review this page copy and suggest CRO improvements"
"Create an A/B test plan for my homepage hero section"
```

Skill kích hoạt: `page-cro` → output: CRO audit + A/B test plan

### ✅ Checklist Phase 1

- [ ] ICP document hoàn chỉnh (demographics, pain points, goals)
- [ ] Messaging framework nhất quán (headline, USP, 3 benefits)
- [ ] Draft landing page copy xong
- [ ] Brand voice document đã có
- [ ] A/B test plan cho hero section
- [ ] Lưu tất cả vào `seomachine/context/`

---

## Phase 2 — SEO Audit kỹ thuật toàn diện

**Tool:** `claude-seo` · Chạy trong: Claude Code  
**Mục đích:** Biết chính xác website đang ở đâu, fix gì trước, cơ hội ở đâu

### 2.1 Full audit (chạy đầu tiên, bao giờ cũng vậy)

```bash
claude  # mở Claude Code

/seo audit https://yourdomain.com
```

9 subagents chạy song song: technical + content + schema + sitemap + performance + visual + geo + local (nếu có) + backlinks (nếu config)

Output: SEO Health Score (0–100) + action plan theo priority (Critical → High → Medium → Low)

### 2.2 Phân tích chi tiết theo từng mảng

```bash
# Kỹ thuật (crawl, indexing, Core Web Vitals, INP, LCP, CLS)
/seo technical https://yourdomain.com

# On-page & E-E-A-T (Experience, Expertise, Authoritativeness, Trust)
/seo content https://yourdomain.com

# Structured data (JSON-LD, rich results, FAQ, HowTo, Product...)
/seo schema https://yourdomain.com

# Sitemap & internal linking architecture
/seo sitemap https://yourdomain.com

# Tối ưu cho AI Search (Google AI Overviews, ChatGPT, Perplexity, Claude)
/seo geo https://yourdomain.com

# Local SEO (Google Business Profile, map pack, citations, reviews)
/seo local https://yourdomain.com

# Backlinks (nếu đã config backlink API)
/seo backlinks https://yourdomain.com

# Phân tích 1 trang cụ thể
/seo page https://yourdomain.com/your-page
```

### 2.3 Xuất báo cáo chuyên nghiệp

```bash
# PDF report đầy đủ (dùng Google APIs nếu đã setup)
/seo google report full

# Excel report để track theo thời gian
/seo excel report
```

### 2.4 Fix ưu tiên theo thứ tự

Sau khi có action plan, fix theo đúng thứ tự:

1. **Critical** — crawl errors, indexing block, broken canonical, missing SSL
2. **High** — page speed (LCP >2.5s, INP >200ms), missing schema, thin content
3. **Medium** — meta optimization, image alt text, internal linking
4. **Low** — nice-to-have improvements

### ✅ Checklist Phase 2

- [ ] SEO health score đã biết (target ≥ 60 để tiếp tục)
- [ ] Critical issues = 0
- [ ] Core Web Vitals: LCP <2.5s, INP <200ms, CLS <0.1
- [ ] Schema markup đã có (ít nhất Organization + WebPage)
- [ ] AI Search (GEO) optimization plan có
- [ ] PDF report đã lưu làm baseline
- [ ] Action plan đã tạo ticket / task

---

## Phase 3 — Sản xuất content theo scale

**Tool:** `seomachine` + `marketingskills` · Chạy trong: Claude Code (seomachine workspace)  
**Mục đích:** Tạo content ranking đều đặn, đúng từ khoá, đúng search intent

### 3.1 Mở seomachine workspace

```bash
cd my-business-content
claude
```

Claude Code sẽ đọc CLAUDE.md và load toàn bộ context của business bạn.

### 3.2 Nghiên cứu trước khi viết

```bash
# Nghiên cứu SERP + gaps + search intent
/research "chủ đề bạn muốn viết"

# Nghiên cứu SERP trực tiếp
/research-serp "keyword chính"

# Tìm content gaps so với đối thủ
/research-gaps

# Trending topics trong niche của bạn
/research-topics

# Performance của content hiện tại (cần GA4/GSC config)
/research-performance
```

Output: Research brief lưu trong `/research/` — đọc kỹ trước khi viết

### 3.3 Viết bài

```bash
# Viết từ research brief có sẵn
/write "topic từ research"

# Viết toàn bộ article pipeline (research → write → meta → SEO check)
/article "topic"

# Viết landing page CRO-optimized
/landing-write "keyword/offer"
```

Bài draft lưu trong `/drafts/` — kiểm tra lại trước khi optimize

### 3.4 Optimize SEO

```bash
# Optimize on-page SEO (keyword density, readability, SEO score)
/optimize

# Tạo meta title + description + OG tags
# (agent meta-creator tự động chạy khi /optimize)

# Kiểm tra internal linking
# (agent internal-linker tự động suggest)
```

Target: SEO quality rating ≥ 70/100

### 3.5 Publish

```bash
# Publish draft lên WordPress (nếu đã config WP credentials)
/publish-draft

# Xem priorities — bài nào cần viết tiếp theo
/priorities
```

### 3.6 Rewrite & refresh content cũ

```bash
# Rewrite bài cũ với data mới + SEO mới
/rewrite "tên file hoặc URL"

# Audit landing page có sẵn
/landing-audit https://yourdomain.com/landing-page

# Competitor research cho landing page
/landing-competitor https://competitor.com/page
```

### 3.7 Kết hợp marketingskills trong seomachine

Trong quá trình viết, gọi thêm marketing skills:

```
"Apply the copywriting skill to improve the hero section of this draft"
"Use the page-cro skill to add conversion elements to this landing page"
"Apply A/B testing framework to the CTA section"
```

### ✅ Checklist Phase 3

- [ ] Research brief hoàn chỉnh trước khi viết
- [ ] SEO quality score ≥ 70
- [ ] Meta title/description tối ưu (title ≤ 60 ký tự, description ≤ 160)
- [ ] Internal links ≥ 3 bài liên quan
- [ ] Images có alt text
- [ ] Schema markup (Article/BlogPosting) đã có
- [ ] Bài lưu trong `/published/` sau khi publish
- [ ] /priorities chạy để biết bài tiếp theo

---

## Phase 4 — Growth & Conversion Loop

**Tool:** `marketingskills` (advanced skills) · Chạy trong: Claude Code  
**Mục đích:** Tăng doanh thu từ traffic đã có — email, ads, giữ chân khách

### 4.1 Email marketing sequences

```
"Create a welcome email sequence for new users of [sản phẩm]"
"Write a 5-email nurture sequence for leads who downloaded [lead magnet]"
"Create a re-engagement campaign for inactive users"
"Write a product announcement email for [feature mới]"
```

Skill kích hoạt: `email-sequences` → output: full email series với subject lines + copy

### 4.2 Paid ads creative

```
"Create Facebook ad copy for [sản phẩm] targeting [audience]"
"Write 5 variations of Google Search ads for keyword [keyword]"
"Generate bulk ad creatives for [campaign] with different angles"
"Create retargeting ad copy for users who visited [page] but didn't convert"
```

Skill kích hoạt: `ad-creative` → output: ad copy variants + performance framework

### 4.3 Giữ chân khách & chống churn

```
"Write a cancel flow for users trying to cancel [subscription]"
"Create save offers and discount tiers for at-risk customers"
"Write dunning email sequence for failed payments"
"Create a win-back campaign for churned customers"
```

Skill kích hoạt: `churn-prevention` → output: cancel flow + save offer scripts

### 4.4 Revenue operations

```
"Create a lead scoring model for [business type]"
"Design a sales enablement one-pager for [sản phẩm]"
"Write objection handling scripts for [top 5 objections]"
"Create a competitive battlecard vs [competitor]"
```

Skills kích hoạt: `revops`, `sales-enablement`

### 4.5 Pricing strategy

```
"Analyze my current pricing and suggest optimization"
"Write copy for 3 pricing tiers: Starter, Pro, Enterprise"
"Create a pricing page that maximizes conversions"
```

### ✅ Checklist Phase 4

- [ ] Welcome email sequence live
- [ ] Ít nhất 1 paid channel đang chạy với ad creative đã optimize
- [ ] Cancel flow active (đo save rate)
- [ ] Dunning sequence cho failed payments
- [ ] Lead scoring model có
- [ ] Conversion rate landing page ≥ industry benchmark

---

## Phase 5 — Monitor, Drift & Lặp lại

**Tool:** `claude-seo` + `seomachine` · Chạy: hàng tuần / hàng tháng  
**Mục đích:** Giữ ranking, phát hiện regression sớm, tìm cơ hội mới

### 5.1 SEO drift monitoring (hàng tuần)

```bash
# Phát hiện thay đổi ranking, content decay
/seo drift https://yourdomain.com

# Performance từ Search Console + GA4
/seo google analytics
```

### 5.2 Content priorities (hàng tuần trong seomachine)

```bash
/priorities
# → Cho biết bài nào cần viết mới / rewrite / optimize tiếp theo
# Dựa trên GSC performance data

/performance-review
# → Full analytics review: traffic, conversions, top pages, opportunities
```

### 5.3 Vòng lặp tăng trưởng chuẩn

```
Mỗi tuần:
  /seo drift → fix regression
  /priorities → viết/rewrite theo data
  /performance-review → báo cáo

Mỗi tháng:
  /seo audit full → so sánh với baseline
  /seo geo → check AI search visibility
  /research-gaps → tìm cơ hội mới
  marketing: review ad performance, email metrics, churn rate
```

---

## Skill Reference Map đầy đủ

### marketingskills — 32 skills / 7 categories

| Category | Skills |
|---|---|
| Research | `research`, `competitive-analysis`, `market-segmentation` |
| Messaging | `messaging`, `positioning`, `brand-voice` |
| Copy | `copywriting`, `headline-generator`, `ad-creative` |
| CRO | `page-cro`, `ab-testing`, `pricing` |
| Content | `content-strategy`, `blog-post`, `seo-content`, `ai-seo` |
| Email | `email-sequences`, `newsletter`, `drip-campaigns` |
| Growth | `churn-prevention`, `revops`, `sales-enablement`, `referral` |
| Architecture | `site-architecture` |

### claude-seo — 23 sub-skills / 17 subagents

| Lệnh | Mục đích |
|---|---|
| `/seo audit` | Full audit, 9 agents song song |
| `/seo technical` | Crawl, indexing, CWV |
| `/seo content` | E-E-A-T, content quality |
| `/seo schema` | Structured data, JSON-LD |
| `/seo sitemap` | Sitemap architecture |
| `/seo geo` | AI Overviews, GEO/AEO |
| `/seo local` | Local SEO, GBP, map pack |
| `/seo backlinks` | Backlink analysis |
| `/seo page [url]` | Single page deep dive |
| `/seo drift` | Monitor ranking changes |
| `/seo google report` | PDF/Excel report |

### seomachine — commands & agents

| Command | Mục đích |
|---|---|
| `/research` | SERP research + brief |
| `/research-serp` | Direct SERP analysis |
| `/research-gaps` | Content gap analysis |
| `/research-topics` | Trending topics |
| `/research-performance` | GSC/GA4 performance |
| `/write` | Write long-form article |
| `/article` | Full pipeline: research→write→meta |
| `/optimize` | On-page SEO optimization |
| `/rewrite` | Refresh existing content |
| `/analyze-existing` | Audit existing content |
| `/priorities` | Next content to create |
| `/performance-review` | Analytics review |
| `/publish-draft` | Publish to WordPress |
| `/landing-write` | CRO landing page |
| `/landing-audit` | Audit landing page |
| `/landing-research` | Landing page research |
| `/landing-competitor` | Competitor landing analysis |

---

## Tip quan trọng khi dùng seomachine

seomachine **chạy khác** với marketingskills và claude-seo — nó là một **Claude Code workspace** có cấu trúc thư mục riêng, không phải skill install toàn cục:

```
my-business-content/
├── context/          ← BẮT BUỘC điền đủ trước khi dùng
├── .claude/
│   ├── commands/     ← /research, /write, /optimize...
│   ├── agents/       ← 10 specialized agents
│   └── skills/       ← 26 marketing skills (tích hợp từ marketingskills)
├── topics/           ← Lưu topic ideas
├── research/         ← Research briefs
├── drafts/           ← Bài đang viết
├── published/        ← Bài đã publish
└── rewrites/         ← Bài đã rewrite
```

Để chạy seomachine: **phải vào đúng thư mục** rồi gọi `claude`, không phải từ terminal bất kỳ đâu.

---

## Tích hợp MCP (nâng cao)

Để lấy data thật thay vì phân tích tĩnh:

```bash
# Google Search Console + GA4 (claude-seo & seomachine)
python scripts/google_auth.py

# DataForSEO (live SERP data, backlinks, keyword research)
# Setup trong claude-seo: thêm DataForSEO MCP server

# Firecrawl (crawl toàn site thật sự)
# Giúp /seo audit chạy chính xác hơn với large sites
```

---

## KPIs cần track

| Metric | Tool đo | Target |
|---|---|---|
| SEO health score | claude-seo | ≥ 70 |
| Organic traffic | GSC + GA4 | +10% MoM |
| Keyword rankings (top 3) | /seo drift | Tăng đều |
| Content SEO score | seomachine /optimize | ≥ 70/100 |
| Conversion rate | page-cro skill | ≥ industry avg |
| Email open rate | email-sequences | ≥ 25% |
| Churn rate | churn-prevention | Giảm MoM |
| AI Search visibility | /seo geo | Có citation |

---

*Playbook này tận dụng: [marketingskills](https://github.com/coreyhaines31/marketingskills) · [claude-seo](https://github.com/AgriciDaniel/claude-seo) · [seomachine](https://github.com/TheCraigHewitt/seomachine)*
