# SKILLS-GUIDE (Claude SEO + SEO Machine)

Tài liệu này tổng hợp cách dùng skills từ các nguồn cộng đồng:

- [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo)
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)
- [TheCraigHewitt/seomachine](https://github.com/TheCraigHewitt/seomachine)

Mục tiêu: dùng đúng skill, đúng ngữ cảnh, đúng input để output chính xác và tối ưu.

---

## 0) Danh Mục Skill Từ Repo Cộng Đồng

## 0.1 Claude SEO (repo gốc)

### Skills

`seo`, `seo-audit`, `seo-backlinks`, `seo-cluster`, `seo-competitor-pages`, `seo-content`, `seo-dataforseo`, `seo-drift`, `seo-ecommerce`, `seo-flow`, `seo-geo`, `seo-google`, `seo-hreflang`, `seo-image-gen`, `seo-images`, `seo-local`, `seo-maps`, `seo-page`, `seo-plan`, `seo-programmatic`, `seo-schema`, `seo-sitemap`, `seo-sxo`, `seo-technical`

### Extensions (3)

`banana`, `dataforseo`, `firecrawl`

## 0.2 MarketingSkills (repo gốc)

### Full skills inventory

`ab-test-setup`, `ad-creative`, `ai-seo`, `analytics-tracking`, `aso-audit`, `churn-prevention`, `co-marketing`, `cold-email`, `community-marketing`, `competitor-alternatives`, `competitor-profiling`, `content-strategy`, `copy-editing`, `copywriting`, `customer-research`, `directory-submissions`, `email-sequence`, `form-cro`, `free-tool-strategy`, `image`, `launch-strategy`, `lead-magnets`, `marketing-ideas`, `marketing-psychology`, `onboarding-cro`, `page-cro`, `paid-ads`, `paywall-upgrade-cro`, `popup-cro`, `pricing-strategy`, `product-marketing-context`, `programmatic-seo`, `referral-program`, `revops`, `sales-enablement`, `schema-markup`, `seo-audit`, `signup-flow-cro`, `site-architecture`, `social-content`, `video`

## 1) Cách Chọn Skill Nhanh

- Nếu cần **SEO audit kỹ thuật/toàn site/AI search/schema/maps** -> ưu tiên nhóm `claude-seo`.
- Nếu cần **marketing execution** (copy, CRO, email, pricing, ads, content strategy) -> ưu tiên nhóm `marketingskills`.
- Nếu cần viết bài SEO end-to-end theo workflow dự án -> dùng `seomachine` commands + agents.

---

## 2) Claude SEO: Công Dụng Và Cách Dùng Tối Ưu

## 2.1 Core commands

- `/seo audit <url>`: audit tổng thể site.
- `/seo page <url>`: audit sâu 1 trang.
- `/seo technical <url>`: technical SEO theo checklist.
- `/seo content <url>`: E-E-A-T + content quality.
- `/seo schema <url>`: detect/validate/generate schema.
- `/seo images <url>`: image SEO + tối ưu hiệu năng ảnh.
- `/seo geo <url>`: tối ưu AI Overviews/LLM search.
- `/seo local <url>`: local SEO (GBP, citations, reviews).
- `/seo maps ...`: maps intelligence (geo-grid, competitors).
- `/seo cluster ...`: semantic clustering theo SERP.
- `/seo sxo ...`: Search Experience Optimization.
- `/seo hreflang <url>`: i18n/hreflang audit.
- `/seo plan <url|ngành>`: chiến lược SEO dài hạn.
- `/seo programmatic <url|plan>`: pages at scale.
- `/seo competitor-pages ...`: tạo trang so sánh đối thủ.
- `/seo google ...`: dữ liệu Google APIs (GSC/PageSpeed/CrUX/GA4...).

## 2.2 Dùng với nội dung gì để chuẩn nhất

- **Audit tổng**: domain thật + mục tiêu kinh doanh + thị trường + top 3 đối thủ.
- **Page audit**: URL cụ thể + keyword chính + conversion goal của trang.
- **Schema**: loại trang (Article/Product/FAQ/LocalBusiness) + entity chính + dữ liệu có thật.
- **GEO/AI search**: câu hỏi người dùng mục tiêu, ý định tìm kiếm, nguồn trích dẫn mong muốn.
- **Local SEO**: NAP chuẩn, khu vực phục vụ, URL GBP, danh mục dịch vụ.
- **Cluster/SXO**: danh sách keyword seed + trang hiện có + trang cần tạo mới.

## 2.3 Prompt template khuyến nghị

```text
Audit URL: <url>
Business: <ngành + ICP>
Primary keyword: <keyword>
Goal: <traffic/leads/sales>
Competitors: <3 domain>
Constraints: <nguồn lực, deadline, thị trường>
Output required:
1) Top issues theo severity
2) Quick wins 7 ngày
3) Plan 30-60-90 ngày
```

---

## 3) MarketingSkills: Công Dụng Từng Skill

Danh sách dưới đây lấy từ repo `coreyhaines31/marketingskills`.

## 3.1 SEO + Strategy

- `seo-audit`: audit SEO tổng quát khi site không rank, lỗi on-page/technical.
- `schema-markup`: thêm/sửa structured data (`JSON-LD`, rich snippets).
- `programmatic-seo`: thiết kế trang SEO scale lớn từ template + data.
- `content-strategy`: lập kế hoạch nội dung theo chủ đề/cluster.
- `competitor-alternatives`: làm trang so sánh, vs pages, alternatives pages.

## 3.2 Copy + Content Execution

- `copywriting`: viết/rewrite landing/home/pricing/feature copy.
- `copy-editing`: biên tập copy hiện có (polish, clarity, persuasion).
- `cold-email`: viết chuỗi cold outreach B2B.
- `email-sequence`: thiết kế chuỗi email lifecycle/drip.
- `social-content`: kế hoạch + nội dung social đa nền tảng.
- `image`: tạo/tối ưu visual marketing.
- `video`: kế hoạch và sản xuất video marketing.

## 3.3 CRO (Conversion)

- `page-cro`: tối ưu conversion cho trang marketing.
- `form-cro`: tối ưu form lead/contact/demo/checkout.
- `signup-flow-cro`: tối ưu luồng đăng ký/trial activation.
- `onboarding-cro`: tối ưu activation sau đăng ký.
- `popup-cro`: tối ưu popup/modal/banner.
- `paywall-upgrade-cro`: tối ưu màn upgrade/paywall trong app.

## 3.4 Growth + Monetization

- `ad-creative`: tạo biến thể ad creative ở quy mô lớn.
- `pricing-strategy`: định giá, packaging, tiering.
- `paid-ads`: chiến lược paid media + targeting + optimization.
- `analytics-tracking`: setup/audit tracking (GA4/GTM/events/UTM).
- `ab-test-setup`: thiết kế A/B test từ giả thuyết đến measurement.
- `launch-strategy`: kế hoạch launch theo phase.
- `referral-program`: referral/affiliate/word-of-mouth loop.
- `free-tool-strategy`: free tool như kênh SEO/lead gen.
- `lead-magnets`: thiết kế lead magnet để tăng opt-in.
- `marketing-ideas`: thư viện ý tưởng tăng trưởng.
- `marketing-psychology`: áp dụng mental models vào marketing.
- `product-marketing-context`: chuẩn hóa tài liệu context nền tảng.
- `customer-research`: nghiên cứu VOC/ICP/JTBD.
- `community-marketing`: xây cộng đồng làm growth channel.
- `churn-prevention`: giảm churn và tối ưu retention.
- `co-marketing`: thiết kế chiến dịch hợp tác.
- `revops`: chuẩn hóa luồng MQL/SQL/pipeline.
- `sales-enablement`: tài liệu hỗ trợ đội sales.
- `directory-submissions`: chiến lược submit directory để lấy discovery/backlinks.

---

## 4) Dùng Skill Với Nội Dung Gì Để Tối Ưu Và Chính Xác

## 4.1 Input bắt buộc (nên có)

- `Business context`: ICP, sản phẩm, thị trường, ưu thế cạnh tranh.
- `Objective`: KPI rõ (traffic, leads, CVR, CAC, ROAS...).
- `Current baseline`: số liệu hiện tại (nếu có).
- `Constraints`: ngân sách, timeline, nguồn lực.
- `Assets`: URL trang, screenshots, dữ liệu GA4/GSC, brand voice.

## 4.2 Mapping goal -> skill

- Không biết site lỗi SEO gì -> `seo-audit`
- Cần rich results -> `schema-markup`
- Muốn scale landing/location pages -> `programmatic-seo`
- Trang không chuyển đổi -> `page-cro` + `copywriting`
- Signup drop cao -> `signup-flow-cro`
- Trial không activation -> `onboarding-cro`
- Muốn đo chính xác funnel -> `analytics-tracking`
- Muốn test biến thể copy/UI -> `ab-test-setup`

---

## 5) Workflow Đề Xuất (Kết Hợp 2 Hệ)

1. `claude-seo`: `/seo audit <domain>` -> lấy vấn đề SEO theo severity.
2. `seomachine skills`: chọn skill xử lý đúng lớp vấn đề:
   - SEO structure/schema -> `schema-markup`
   - Nội dung/copy -> `copywriting`, `copy-editing`
   - Conversion -> nhóm `*-cro`
3. Đo lường: `analytics-tracking` + `ab-test-setup`.
4. Lặp tối ưu theo chu kỳ tuần/tháng.

---

## 6) Các Lỗi Dùng Skill Thường Gặp

- Gọi skill quá chung chung, thiếu URL và KPI cụ thể.
- Trộn nhiều mục tiêu trong 1 prompt (vừa SEO audit, vừa viết ads, vừa pricing).
- Không cung cấp baseline nên output khó ưu tiên đúng.
- Không định nghĩa audience/intent nên copy bị generic.

---

## 7) Checklist Trước Khi Chạy Skill

- Đã có mục tiêu đo được chưa?
- Đã cung cấp URL/dữ liệu liên quan chưa?
- Đã xác định đúng skill theo loại bài toán chưa?
- Đầu ra mong muốn đã ghi rõ format chưa (table/checklist/plan)?

---

## 8) Ghi Chú

- `claude-seo` mạnh ở SEO diagnosis + technical depth + ecosystem commands.
- `seomachine` mạnh ở marketing execution theo workflow content/CRO.
- Kết hợp 2 hệ sẽ cho hiệu quả tốt nhất: chuẩn đoán đúng + triển khai nhanh.

---

## 9) Cheat Sheet: Mô Tả Và Cách Dùng Từng Skill

Format đọc nhanh:
- **Mục đích**: skill dùng để làm gì
- **Input nên có**: nội dung cần đưa vào để kết quả chính xác

## 9.1 Claude SEO Skills

- `seo`: orchestrator tổng SEO đa tác vụ. **Input nên có**: domain + mục tiêu kinh doanh + thị trường + đối thủ.
- `seo-audit`: audit tổng thể site. **Input nên có**: URL site + keyword mục tiêu + KPI.
- `seo-page`: audit sâu 1 trang cụ thể. **Input nên có**: URL trang + primary keyword + conversion goal.
- `seo-technical`: audit technical SEO (crawl/index/CWV/security/JS). **Input nên có**: domain + sitemap + robots.
- `seo-content`: đánh giá content quality + E-E-A-T. **Input nên có**: URL bài viết + intent + persona.
- `seo-schema`: detect/validate/generate schema. **Input nên có**: URL + loại schema mong muốn.
- `seo-images`: tối ưu image SEO + hiệu năng ảnh. **Input nên có**: URL + danh sách ảnh quan trọng.
- `seo-geo`: tối ưu AI search (AEO/GEO). **Input nên có**: entity thương hiệu + câu hỏi người dùng.
- `seo-plan`: lập kế hoạch SEO chiến lược. **Input nên có**: domain + ngành + nguồn lực + timeframe.
- `seo-programmatic`: chiến lược pages at scale. **Input nên có**: mẫu URL + data source + guardrails chất lượng.
- `seo-competitor-pages`: tạo trang so sánh đối thủ/alternatives. **Input nên có**: brand của bạn + competitor + CTA goal.
- `seo-local`: local SEO (GBP/citation/review/map pack). **Input nên có**: NAP + service area + business type.
- `seo-maps`: maps intelligence (geo-grid/radius/review). **Input nên có**: tọa độ/khu vực + keyword local.
- `seo-hreflang`: audit/generate hreflang cho đa ngôn ngữ. **Input nên có**: danh sách locale + URL mapping.
- `seo-google`: dùng Google APIs (GSC/PSI/CrUX/GA4). **Input nên có**: credentials + property/site URL.
- `seo-backlinks`: phân tích backlink profile và link gap. **Input nên có**: domain bạn + domain đối thủ.
- `seo-cluster`: semantic topic clustering theo SERP. **Input nên có**: seed keywords + mục tiêu cluster.
- `seo-sxo`: Search Experience Optimization (intent/page-type mismatch). **Input nên có**: keyword + URL hiện tại.
- `seo-drift`: theo dõi SEO regression theo baseline. **Input nên có**: baseline snapshot + URL scope.
- `seo-ecommerce`: SEO cho e-commerce/product pages. **Input nên có**: category/product URLs + feed/schema hiện tại.
- `seo-flow`: áp dụng framework FLOW theo stage. **Input nên có**: stage hiện tại + mục tiêu cụ thể.
- `seo-sitemap`: phân tích hoặc generate XML sitemap. **Input nên có**: domain + cấu trúc trang.
- `seo-dataforseo`: khai thác live SEO data qua DataForSEO extension. **Input nên có**: query/domain + mục tiêu phân tích.
- `seo-image-gen`: tạo ảnh SEO assets (OG/hero/schema image). **Input nên có**: use-case + style + kích thước.

### Claude SEO Extensions

- `banana`: extension image generation. **Input nên có**: prompt hình ảnh + use-case marketing.
- `dataforseo`: extension live SEO data APIs. **Input nên có**: endpoint intent + keyword/domain.
- `firecrawl`: extension crawl/map website. **Input nên có**: domain + phạm vi crawl.

## 9.2 MarketingSkills (coreyhaines31/marketingskills)

- `ab-test-setup`: thiết kế A/B test. **Input nên có**: giả thuyết + metric chính + baseline.
- `ad-creative`: tạo biến thể ad creative. **Input nên có**: offer + audience + platform.
- `ai-seo`: tối ưu hiển thị trong AI answers/LLM citations. **Input nên có**: URL + entity + câu hỏi mục tiêu.
- `analytics-tracking`: setup/audit tracking plan. **Input nên có**: funnel + events + tools (GA4/GTM).
- `aso-audit`: audit App Store/Google Play listing. **Input nên có**: app URL + category + competitors.
- `churn-prevention`: giảm churn trong subscription flow. **Input nên có**: lý do churn + lifecycle data.
- `co-marketing`: xây chiến lược hợp tác đối tác. **Input nên có**: ICP + partner criteria + campaign goal.
- `cold-email`: viết cold outreach sequence. **Input nên có**: ICP + offer + social proof.
- `community-marketing`: xây và phát triển community channel. **Input nên có**: platform + mục tiêu engagement.
- `competitor-alternatives`: tạo trang alternatives/vs. **Input nên có**: brand bạn + competitor list.
- `competitor-profiling`: hồ sơ đối thủ chi tiết. **Input nên có**: competitor URLs + tiêu chí phân tích.
- `content-strategy`: chiến lược nội dung tổng thể. **Input nên có**: ICP + topic clusters + business goals.
- `copy-editing`: chỉnh sửa copy hiện có. **Input nên có**: bản nháp + tone mong muốn + mục tiêu.
- `copywriting`: viết mới copy marketing page. **Input nên có**: audience + promise + CTA.
- `customer-research`: nghiên cứu VOC/ICP/JTBD. **Input nên có**: nguồn dữ liệu (reviews/tickets/interviews).
- `directory-submissions`: submit sản phẩm lên directories. **Input nên có**: product positioning + asset list.
- `email-sequence`: thiết kế email lifecycle/drip. **Input nên có**: trigger + segment + mục tiêu từng email.
- `form-cro`: tối ưu form ngoài signup. **Input nên có**: current form + conversion data.
- `free-tool-strategy`: chiến lược free tool để tăng lead/SEO. **Input nên có**: ICP pain points + data inputs.
- `image`: tạo/sửa/tối ưu ảnh marketing. **Input nên có**: use-case + style + dimensions.
- `launch-strategy`: kế hoạch launch feature/product. **Input nên có**: timeline + channels + mục tiêu.
- `lead-magnets`: thiết kế lead magnet. **Input nên có**: target persona + opt-in promise.
- `marketing-ideas`: ideation growth tactics. **Input nên có**: stage + constraints + channel ưu tiên.
- `marketing-psychology`: áp dụng behavioral models vào messaging. **Input nên có**: proposition + objections.
- `onboarding-cro`: tối ưu activation sau signup. **Input nên có**: activation event + drop-off points.
- `page-cro`: tối ưu conversion page bất kỳ. **Input nên có**: URL + primary conversion goal.
- `paid-ads`: chiến lược paid media. **Input nên có**: budget + target CPA/ROAS + audience.
- `paywall-upgrade-cro`: tối ưu paywall/upgrade screen. **Input nên có**: plan tiers + trigger moments.
- `popup-cro`: tối ưu popup/modal/banner. **Input nên có**: trigger + offer + frequency rules.
- `pricing-strategy`: định giá và packaging. **Input nên có**: value metric + competitor pricing.
- `product-marketing-context`: tạo tài liệu context nền. **Input nên có**: ICP + value prop + positioning.
- `programmatic-seo`: xây pSEO template pages. **Input nên có**: pattern + data model + QA checklist.
- `referral-program`: thiết kế referral/affiliate engine. **Input nên có**: incentive model + fraud guardrails.
- `revops`: tối ưu lead lifecycle và handoff. **Input nên có**: CRM stages + scoring + routing rules.
- `sales-enablement`: tạo tài liệu hỗ trợ sales. **Input nên có**: objections + use cases + proof points.
- `schema-markup`: thêm structured data cho rich results. **Input nên có**: page type + required properties.
- `seo-audit`: audit SEO tổng quan. **Input nên có**: domain + keyword clusters + KPI.
- `signup-flow-cro`: tối ưu signup/registration flow. **Input nên có**: funnel step data + friction points.
- `site-architecture`: thiết kế IA/navigation/URL structure. **Input nên có**: page inventory + mục tiêu SEO/CRO.
- `social-content`: chiến lược + lịch social posts. **Input nên có**: platform mix + content pillars.
- `video`: chiến lược/production workflow video. **Input nên có**: format + channel + CTA.
