# Copy deck: 技術觀點 (hub)

Preview paths: zh `/new/ai-search/` · en `/en/new/ai-search/`
Spec: §3 nav 「技術觀點 / Insights」, §4 S08, §5 row 技術觀點 (keep the existing knowledge base route, adjust nav name and categories, protect article URLs), §7 (categories; empty categories don't go live).

Source tags: `[L:/ai-search/]` = https://www.shiptolive.com/ai-search/ (hub, hand-built `ai-search/index.html`), `[L:/new/#insights]`, `[S§x]`, `[NEW]`. en = `/en/ai-search/`.

Rules: every article card links to the EXISTING article URL (`/ai-search/<slug>/`, `/line-ai/<slug>/`, `/website/<slug>/`). No new articles, no placeholder cards, no empty categories. Article titles and summaries are copied from the live hub, not rewritten.

---

## zh-TW

**Title tag:** 技術觀點｜AI SEO 知識庫、網站與 AI 客服文章｜夏裕科技 `[REVIEW rec.: keeps the ranking phrase 「AI SEO 知識庫」; live title 「AI SEO 知識庫：GEO、AEO 教學與實作｜夏裕科技」]`
**Meta description:** 夏裕科技整理給台灣企業的實用文章：AI SEO（GEO、AEO）觀念與做法、網站頁面設計與挑選廠商、LINE AI 客服導入。每篇都先給答案，再說明怎麼做。 `[facts: L:/ai-search/ intro 「每篇都先給答案，再說明怎麼做」 + live article list]`

### Hero
- **H1:** 技術觀點 `[S§4 S08]`
- Value line: 給企業的實用文章，每篇都先給答案，再說明怎麼做。 `[L:/ai-search/ intro]`
- Category chips (anchor links): AI 搜尋與數位成長 `#ai-search`・網站與數位平台 `#web`・AI 技術應用 `#ai-apps` `[S§7 names; only categories that have articles]`

### 精選 (id `featured`, 3 cards, same as home S08)
`[L:/new/#insights]` VERBATIM: AI SEO 是什麼？兩種意思一次說清楚，以及怎麼開始 (`/ai-search/what-is-ai-seo/`, 2026 年 12 月 5 日)・網站設計公司怎麼選？簽約前先看這 7 件事 (`/website/web-design-company/`, 2026 年 12 月 11 日)・LINE AI 客服的 Q&A 怎麼寫？讓 AI 答對客人的 7 個寫法 (`/line-ai/qa-writing/`, 2026 年 12 月 19 日). Images: `/assets/v2/img/ai-search/*-sm.webp` as on /new/.

### 分類 1：AI 搜尋與數位成長 (id `ai-search`)
- H2: AI 搜尋與數位成長 `[S§7]`
- Sub: 客戶開始問 AI 找廠商了。這裡整理讓 AI 找得到、也願意推薦您的方法。 `[L:/ai-search/ hero VERBATIM]`
- Start-here block `[L:/ai-search/ 「第一次接觸 AI SEO，該先讀哪 3 篇？」 VERBATIM]`: 1 先懂觀念 what-is-geo・2 再看現況 check-ai-visibility・3 開始動手 sme-30-day-plan
- Sub-groups VERBATIM from the live hub, same order, same card titles + one-line summaries, same URLs:
  - 入門: what-is-ai-seo, what-is-geo, what-is-aeo, google-ai-overviews, get-recommended-by-chatgpt, how-ai-chooses
  - 實作: faq-for-ai, structured-data, llms-txt, google-business-profile, check-ai-visibility, sme-30-day-plan
  - 選擇服務商: ai-search-recommend, choose-geo-agency, taiwan-geo-companies, chatgpt-not-mentioning-my-company, seo-company-ai, seo-company-services
  - 產業應用: clinics, law-accounting-firms, education, local-restaurants-retail, b2b-manufacturing, interior-design, study-abroad-immigration, long-term-care, agency-partners
  - 成效與費用: geo-cost, geo-results-timeline
  (all under `/ai-search/<slug>/`)
- Short FAQ block (5 Q&A) VERBATIM `[L:/ai-search/#faq]`, with 「閱讀全文」 links unchanged.
- Inline CTA: 免費 AI 曝光檢測 → `/new/ai-visibility-engine/#check` · AI SEO 服務 → `/new/seo-aeo-geo/` `[L:/ai-search/ hero buttons]`

### 分類 2：網站與數位平台 (id `web`)
- H2: 網站與數位平台 `[S§7]`
- Cards `[L:/ai-search/ 「網站設計」 group + L:/website/#process links]`:
  - 網站頁面設計怎麼做？企業網站每一頁該放什麼 → `/website/page-design/` (summary VERBATIM from live hub)
  - 網站設計公司怎麼選？簽約前先看這 7 件事 → `/website/web-design-company/` (title as on /new/ S08; check the live article H1 for the exact summary)
- Link: 了解網站設計與數位平台 → `/new/website/`

### 分類 3：AI 技術應用 (id `ai-apps`)
- H2: AI 技術應用 `[S§7]`
- Sub: LINE AI 客服怎麼選、怎麼導入，以及各行業的設定方式。 `[NEW summary of the group below]`
- Cards VERBATIM from live hub group 「LINE AI 客服導入」: `/line-ai/guide/`, `/line-ai/small-shops/`, `/line-ai/restaurants/`, `/line-ai/tutoring/`, `/line-ai/qa-writing/`
- Link: 了解 AI 應用與智慧客服 → `/new/ai-solutions/`

### Not shown (spec §7: empty categories don't go live)
軟體開發、企業數位轉型、系統整合與自動化、產品及公司動態: no articles yet, so no tab, no empty state. Add a category the day its first reviewed article is published.

### Counts
Don't print an article count on the new hub (FACTS O4: live says 「35 篇」, the real linked list is larger). If a count is wanted, compute it from the cards on the page.

### CTA (bottom, two blocks as home S09)
- A: 有新的科技專案構想？ → 預約專案諮詢 → `CONTACT` (project-contact target, today `/#contact`) `[S§4 S09-A]`
- B: 想知道 AI 會不會推薦您？ → 免費 AI 曝光檢測 → `/new/ai-visibility-engine/#check` `[S§4 S09-B]`

---

## en

**Title tag:** Technology Insights: AI SEO, Websites and AI Customer Service | Ship to Live `[NEW]`
**Meta description:** Practical guides for businesses: getting found by ChatGPT, Gemini and Google AI Overviews, choosing a web design company, and setting up LINE AI customer service. `[facts: en article list]`

- **H1:** Technology Insights `[S§4 S08 en]`
- Value line: Practical guides for businesses. Each one gives the answer first, then shows how. `[NEW, mirrors zh]`
- Chips: AI Search & Digital Growth · Web & Digital Platforms · AI Applications
- Featured: the 3 cards from `/en/new/#insights` VERBATIM (`/en/ai-search/what-is-ai-seo/`, `/en/website/web-design-company/`, `/en/line-ai/qa-writing/`).
- **AI Search & Digital Growth**: sub-groups VERBATIM from `/en/ai-search/`: "How do small businesses get found by AI?" (15 articles, incl. `/en/ai-search/geo-for-small-business/`) and "How does AI search work in my industry?" (9 articles). FAQ block VERBATIM from `/en/ai-search/#faq`. Inline CTAs → `/en/new/ai-visibility-engine/#check`, `/en/new/seo-aeo-geo/`.
- **Web & Digital Platforms**: `/en/website/page-design/`, `/en/website/web-design-company/` (titles from the live English articles).
- **AI Applications**: "How does LINE AI customer service work?" group VERBATIM (5 articles under `/en/line-ai/`).
- English has fewer articles than zh (no llms-txt, google-business-profile, taiwan-geo-companies, ai-search-recommend, chatgpt-not-mentioning-my-company, seo-company-ai in English). Show only what exists; no links to zh-only articles from the English hub.
- CTA: S09 A + B English.

---

## Open questions for Yufan
1. The hub URL stays `/ai-search/`. Title becomes 「技術觀點｜AI SEO 知識庫、網站與 AI 客服文章｜夏裕科技」 (keeps 「AI SEO 知識庫」). OK?
2. The 選擇服務商 group links the 「台灣 GEO 公司…13 家業者比較表」 article, which names competitors. Keep it in the hub as live?
3. Any non-AI article planned (軟體開發, 系統整合)? Until one exists, the hub reads as mostly AI SEO, which the spec accepts.
