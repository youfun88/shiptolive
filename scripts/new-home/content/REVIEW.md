# REVIEW.md: content review of the /new/ redesign

Content manager. Facts checked against FACTS.md (same folder). Each page: **Must-fix** (blocks cutover), **Nice-to-have**, **5-second test** (does a Taiwanese SME owner get it?), **zh/en parity**.

Rules checked on every page: 「AI SEO」 not 「AI 搜尋優化」 in visible zh copy · no client counts / low mention rates / 「前 N 名」 · never WU LAW, Queenie, gohike/山行接駁, Travis (incl. TalentSmartEQ, LEADx) · founded 2022 · no em dashes · no 「免費試用」 for LINE AI · no invented numbers/cases/features · demo data labeled.

Status log
- Pass 1 (2026-12-22): home zh+en. No inner decks or pages yet.
- Pass 1b: decks ai-visibility-engine, seo-aeo-geo, ai-solutions, about.
- Pass 2: decks software, website, crm, system-integration, products, case-studies, ai-search (all 11 decks reviewed) + built /new/software/, /new/website/, /new/crm/ zh+en. Creator already applied pass-1 fixes to engine (free check vs paid loop, no 「6 個月合約」), seo (kept 「GEO 公司、AEO 公司」), ai-solutions (no 699 line), about.

---

## Summary after pass 2 (all 11 decks reviewed; 3 pages built)

Blocking before cutover
1. Contact target: new home has no project form; `/#contact` is used across decks and built pages. Build home `#contact` (or /contact/) with the shared six-service form.
2. Load `assets/booking.js` on every new page (lead attribution + booking tracking).
3. JSON-LD on the new home (Organization etc.) and move the 7 old home FAQs to about/service pages with FAQPage markup.
4. Keep live `<title>`s on /software/ and /website/ (built pages dropped 「台北」).
5. Engine deck: free check vs paid loop separated (applied by creator); system-integration H2 「我們做過的整合」 overclaims; case-studies FAQ 2 drop; products FAQ 3 「試用」 wording.

Waiting on Yufan: FACTS C1 (10 vs 20 min), C2 (「6 個月合約」), C3 (Travis portfolio + llms.txt TalentSmartEQ line), C5 (NT$699 end date vs cutover date), Azure Waves / SHX client-or-related label, logo permissions, seo H1 eyebrow, /ai-search/ hub title.

---

## Cross-page consistency sheet (use these exact terms)

| Thing | zh | en |
|---|---|---|
| Company | 夏裕科技（first mention may add Ship to Live） | Ship to Live |
| Service 1 | 客製化軟體開發 | Custom Software Development |
| Service 2 | 網站設計與數位平台 | Web & Digital Platforms |
| Service 3 | 企業系統與 CRM | Business Systems & CRM |
| Service 4 | 系統整合與流程自動化 | System Integration & Automation |
| Service 5 | AI 應用與智慧客服 | AI Solutions & Intelligent Support |
| Service 6 | AI SEO 與數位成長 | AI SEO & Digital Growth |
| Flagship | 夏裕 AI 曝光引擎 | Ship to Live AI Visibility Engine (short: AI Visibility Engine) |
| Free check | 免費 AI 曝光檢測 | Free AI Visibility Check |
| Consult | 預約免費諮詢 (or 「10 分鐘」 once C1 is decided; never 20) | Book a free consultation |
| Project CTA | 討論您的專案 / 預約專案諮詢 | Discuss Your Project |
| Demo label | 示意資料 | Sample data |
| Reply time | 1–2 個工作天內回覆 | within 1–2 business days |
| LINE AI | LINE 官方帳號＋AI 客服 | LINE AI customer service |
| FB / IG AI | Facebook 粉專＋AI 客服 / Instagram＋AI 客服（目前開放預約） | Facebook Page / Instagram AI customer service (reservations open) |
| Own product label | 自有產品 / 內部系統 | Own product / Internal system |
| Client label | 客戶專案 | Client project |

---

## /new/ (home), zh + en

Pass 1. Built file `new/index.html`, `en/new/index.html` (commit 5379a838).

5-second test: **pass.** Dark hero 「以科技驅動企業成長。」 + four entry tiles says "software/tech company" before AI. Flagship engine block second. Clear.

Rules: pass. No banned names (Travis logos dropped from the wall, good), no em dashes, no 「AI 搜尋優化」, demo images labeled 示意資料, founded year not stated. Footer QY LLC line without the 2016 year: fine.

Must-fix
1. **Contact target.** 「討論您的專案」 (hero), 「預約專案諮詢」 (S09) and footer 「聯絡我們」 all go to `/#contact`, the OLD home's form. When this page replaces `/`, that anchor no longer exists and the main conversion path breaks. Needs a project form section `id="contact"` on the new home (same `form[data-form="project"]` markup/endpoint as today, six-service options) or a `/new/contact/` page. Coordinate with UI agents.
2. **No JSON-LD.** Old home carries Organization (legal name, foundingDate 2022, 統編, parent QY LLC), WebSite, FAQPage (7 Q&A), Service/OfferCatalog. /new/ has none. Must be ported before cutover (see CUTOVER §3), otherwise AI engines lose the structured company facts.
3. **Old home FAQ disappears.** 7 FAQ answers (services list, free-check requirements, 合作流程/付款, 網站改版, 多語言, 軟體報價, 維護) are quoted by AI engines. Move them to /about/ or the matching service pages (with FAQPage markup) so they still exist after cutover.

Nice-to-have
- Hero tile 「AI 應用與搜尋優化」 (spec 定稿) is close to the banned 「AI 搜尋優化」. Consider 「AI 應用與 AI SEO」 so the home matches service 6 「AI SEO 與數位成長」. Yufan call (spec wording vs house rule).
- Work card Jeanify: 「房源、社區介紹與聯絡入口集中在一個品牌網站」. soldbyjean.com has listings, articles, videos, 1031 exchange, estimator, zh version; "社區介紹" not obvious. Safer: 「中英雙語房地產經紀人網站：房源、文章與聯絡入口」 or keep the live line 「聖地牙哥房地產經紀人網站」.
- SHX card: 「課程與顧問服務清楚分類」 is a soft claim; fine, or reuse live 「ESG 企業訓練網站」.
- Azure Waves Realty is on live /website/ but not in the home work row; fine (3–4 cards), but case-studies page should include it.
- Footer 「預約免費諮詢」 goes to Calendly `/20min`; label has no minutes, so OK with C1 whatever the decision.
- S08 article dates (2026-12-05/11/19): confirm they match article front-matter (low risk).

zh/en parity: pass. EN copy is the spec 定稿 translation. EN hero tile "AI & Search Optimization" fine (rule is zh-only). EN footer "Parent company: QY LLC, San Diego, California" matches.

---

## /new/ai-visibility-engine/ deck (content/ai-visibility-engine.md)

Pass 1 (deck only, page not built yet). Deck quality: strong. Every line is source-tagged, the #check form and FAQ are VERBATIM, no new prices, `engine-compare.jpg` (low mention %) correctly excluded. Anchors referenced exist live (`/seo-aeo-geo/#pricing`, `#plan-monitor`).

5-second test: pass. H1 「當客戶開始問 AI，您的品牌會被推薦嗎？」 + 「免費 AI 曝光檢測」 button is instantly clear.

Must-fix
1. **Free check vs paid monitoring is blurred in §3–§4.** 「檢測流程」 describes monthly AI checks, daily site checks, review page, auto-publish. Those are the paid AI SEO service, not the free check (the free check is a one-time report in 1–2 business days). An owner will read 「檢測流程」 right after the 「免費 AI 曝光檢測」 button and assume the free check includes monthly tracking. Fix: title §4 as e.g. 「AI SEO 方案怎麼運作」 / "How ongoing monitoring works", and add one line at the top: 「免費檢測是一次性的報告；以下每月檢測與追蹤屬於 AI SEO 方案。」 (EN equivalent). Keep the hero secondary CTA 「了解檢測流程」 pointing at a section that first explains the free check (what you send, what you get, 1–2 business days), then the ongoing loop. Spec §6.4 explicitly asks frequency claims to match the actual plan.
2. **§6 price line carries 「6 個月合約」** (FACTS C2). Live engine page says it, but /seo-aeo-geo/ says Monitor can be paid monthly and the 12-17 rule is 「NT$3,900 起」 only. Until Yufan decides, use 「AI SEO 每月 NT$3,900 起（未稅）」 and link to the pricing section. (Deck Q1 asks the same; mark as Yufan decision.)
3. **`/#contact` links** (FAQ 「直接問我們」, #check 「聯絡表單」): same cutover problem as the home. Point them at whatever contact target the team builds (home `#contact` section or `/new/contact/`).

Nice-to-have
- §2 card 1 text 「AI 通常只列出少數幾家」: fine. Consider ending with the reader's question 「您在裡面嗎？」 for punch.
- §5: pick one visual (eng-trend.webp). The HTML 成效後台 mock has 「網站問題 0 ▼ 9 全部修好了」 and 「AI 搜尋健康分數 95/100」: labeled demo, OK, but two dashboards in a row read like "fake results". One is enough (spec §6.5 says the same).
- §9 secondary CTA 「認識夏裕科技 → /new/」: good (spec §6.9).
- EN §6: keep price-free as live (deck Q2). Agree.

zh/en parity: good. EN H1 uses the approved S02 English. EN §1 sub is the live EN text (not a translation of the zh spec sub); acceptable, same facts.

---

## /new/seo-aeo-geo/ deck (content/seo-aeo-geo.md)

Pass 1 (deck only). Deck quality: strong. Pricing block, FAQ, process kept VERBATIM; 「AI 搜尋優化」 removed from visible intro and title; the 5-step loop moved to the engine page with a link (good split per spec §6: service page = method + fees, product page = product + check). Industry list in 適用情境 checked: all 8 industries have real articles under /ai-search/ (clinics, law-accounting-firms, local-restaurants-retail, b2b-manufacturing, education, interior-design, study-abroad-immigration, long-term-care).

5-second test: borderline. H1 「AI SEO 與數位成長」 is the service name, but an owner who doesn't know "AI SEO" gets the meaning only from the value line 「當客戶問 AI，會提到您的公司嗎？」. Keep that line big, directly under H1 (as the deck has it).

Must-fix
- None blocking in the deck itself. Decisions needed (see below) before the page is final.

Decisions for Yufan (deck Q1–Q5, with my recommendation)
1. Title tag without 「AI 搜尋優化」: **agree** (house rule). Keep "AI SEO", "AEO／GEO", "ChatGPT" in the title; those carry the queries.
2. H1: recommend H1 「AI SEO 與數位成長」 with eyebrow 「AI SEO（AEO／GEO）」 instead of 「SEO・AEO・GEO」, so AEO/GEO stays in the hero for search and AI engines. Same in EN ("AI SEO (AEO/GEO)").
3. FAQ 「除了 AI SEO，夏裕科技還做什麼？」 six-service rewrite: **agree**; wording is all from FACTS §3. Update FAQPage JSON-LD to match.
4. NT$699 FAQ: keep only while the offer runs; remove 2027-01-01 (FACTS C5).
5. 13 家業者比較表 / 「十多家公司」: these are competitor counts, not client counts; allowed. Keep as live.

Nice-to-have
- Hero p2 drops 「也就是一般說的 GEO 公司、AEO 公司」. Recommend **keeping it**: people literally ask AI 「台北 GEO 公司」, and this sentence is what gets quoted. Length cost is one line.
- Hero secondary CTA 「預約 10 分鐘免費諮詢」 and step 2 「10 分鐘線上諮詢」 depend on C1 (keep 10, never 20).
- `#proof` uses the 範例法律事務所 chart: labeled 「示範畫面（數字與公司名稱皆為虛構）」. The same chart also appears on the engine page deck? (engine deck uses eng-trend.webp instead.) Good, no duplication.
- Consider one line under H1 or in 服務項目 that explains 「數位成長」 (SEO 基本功＋AI 曝光＋成效追蹤), since the H1 promises more than AI.

zh/en parity: OK. EN keeps "AI search optimization" (EN rule-free). EN page has no plan table, as live: fine, but the EN FAQ "See the plans (Chinese page)" link sends English readers to a zh page; acceptable as live.

---

## /new/ai-solutions/ deck (content/ai-solutions.md)

Pass 1 (deck only). Deck quality: good. All prices/status verified against live bodies: LINE NT$1,190 起 + plan prices, FB/IG NT$790 + 「目前開放預約，預約不收費」, EN "about US$25", EN "Paid in Taiwan dollars, plans start at NT$1,190", read-only add-on wording (zh 「只做唯讀查詢…不碰客人資料，也不自己下單或收款」, en "never touches customer records…"). Uses 「免費示範」, never 「免費試用」. Chat visuals labeled 示意畫面.

5-second test: pass. H1 + three channel cards with prices tell an owner exactly what is sold.

Must-fix
1. **Year-end NT$699 line**: deck marks it optional + "remove after 2026-12-31". Since this is a static overview and cutover date is unknown, **leave it out** (FACTS C5). The live LINE/FB/IG pages carry the offer with their own countdown.
2. **Bottom CTA 「討論 AI 專案 → /#contact」**: same contact-target problem as the home (see home must-fix 1).

Answer to deck Q1 (no Yufan needed): 「即將開放，先填表洽詢」 is only the no-JS fallback text. `assets/v2/x-line-sub.js` asks `https://admin.shiptolive.com/api/subscribe/status`, which returns `{"zh":true,"en":true,"fb":true}` today, so live visitors see 「立即訂閱」 with checkout links. Online subscription is open. The overview may say 「線上就能訂閱」 (live /line-ai/ wording), but 按月計費 alone is also fine.

Nice-to-have
- 適用情境 「補習班與長照機構」: sourced from the long-term-care article, which is mainly an AI SEO article that also mentions LINE AI. OK to keep, but don't add more industries than the live pages name (店家、診所、補習班、事務所、B2B; FB: 美業、餐飲、工作室).
- FAQ 4: add 「Instagram 不另外收費」 to make the shared plan explicit (it's in the card already; fine either way).
- Q4 (FB/IG NT$3,000 setup fee left out): acceptable for an overview **only if** the card says 「看價格與條件」 link to /facebook-ai/#pricing. Don't imply there is never a setup fee after the promo ends; suggest card price line 「月費 NT$790（未稅）起，詳見方案」 or add 「首次設定 NT$3,000」 once 699 ends.
- Q3: no AI-workflow client case exists. Keep the workflow block case-free (correct as drafted).

zh/en parity: good. EN uses USD for LINE (as live) and NT$ for FB/IG (as live). Consistent with the live pages, but a reader sees two currencies side by side; acceptable, add "(about US$25)" for FB as the deck already does.

---

## /new/about/ deck (content/about.md)

Pass 1 (deck only). Deck quality: good. Uses spec §5 定稿 intro, keeps company facts (2022, 統編, HQ, QY LLC) exactly as FACTS §1, team shown as fields (no headcount), drops 「主推服務：讓 ChatGPT…」 so AI SEO is no longer the company headline (spec §5).

5-second test: pass. 「關於夏裕科技」 + 定稿 intro + fact chips (2022 年成立・總部台北・中英雙語・可開統一發票) answer "who are you, can I trust you" fast.

Must-fix
1. `/#contact` CTAs (hero + bottom A): same contact-target issue as home.
2. FAQ 1 rewrite and the moved home FAQ: the old home FAQ 「夏裕科技提供哪些服務？」 disappears at cutover (home must-fix 3). About FAQ 1 now covers it: good. Make sure FAQPage JSON-LD on /about/ is rebuilt from the new visible answers (old JSON-LD has the old 4-service list).

Decisions for Yufan (deck Q1–Q4, my recommendation)
1. Team photo: none approved; icons only. Agree.
2. Roles → fields of expertise: agree (spec §5 團隊區).
3. Drop 「主推服務：讓 ChatGPT、Gemini 推薦您的公司」: agree (spec). AI SEO stays reachable via FAQ 3 and the six-service links.
4. QY LLC 「2016 年成立」: keep. It's correct for QY and matches Clutch/GoodFirms listings; the line clearly attaches 2016 to the parent, and 2022 appears right above it for 夏裕科技.

Nice-to-have
- FAQ 3 「夏裕科技是 GEO 公司嗎？」 live answer starts 「是。夏裕科技是台北的 AI SEO 公司。」 which now contradicts FAQ 1 (software and technology company). Suggest: 「是。AI SEO（GEO／AEO）是夏裕科技的六大服務之一，也是我們的強項：…」 and keep the rest VERBATIM (price NT$3,900 起, link). Keeps the GEO keyword, fixes the identity clash. Same for EN.
- FAQ 2 Tally/Tadapop descriptions match FACTS §6. Good.
- Fact chips EN "Taiwan uniform invoices": matches live /en/about/ exactly. OK.

zh/en parity: good; EN intro is a faithful translation of the 定稿.

---

## Cross-cutting findings (pass 2, built pages /new/software/, /new/website/, /new/crm/ zh+en)

Automated scan of the built HTML (scratch script: banned strings, robots, canonical, JSON-LD, trackers, forms, outbound links): **clean** on all six files. noindex + own preview canonical present; GA4, Clarity, stl-track.js present; one JSON-LD block each (Organization, BreadcrumbList, Service, FAQPage); no Travis/tb-*/wulaw/gohike images; no em dashes; no 「AI 搜尋優化」; no "20 分鐘".

Must-fix (all pages)
1. **`assets/booking.js` is not loaded on any /new/ page** (old pages get it inside `assets/v2/all.js`). It does three things the business relies on: (a) stores first-touch referrer/UTM/landing in `localStorage.stl_first_touch`, which the new `forms.js` reads and sends with every lead (without it every new-layout lead arrives with empty referrer/UTM/landing); (b) logs booking-link clicks to `admin.shiptolive.com/api/track`; (c) opens Calendly in a popup when 「Calendly 預約追蹤」 is on, so finished bookings are recorded. Load `/assets/booking.js` (defer) on every new page, home included.
2. **Built `<title>`s changed on ranking pages, against the decks** ("Title tag (keep live)"):
   - /software/: live 「台北客製化軟體開發、App 與系統整合｜夏裕科技」 → built 「客製化軟體開發：企業系統、App、預約與會員平台｜夏裕科技」 (drops 台北 and 系統整合).
   - /website/: live 「台北網站設計與建置、SEO 優化、多語言網站｜夏裕科技」 → built 「網站設計與建置、網站改版、SEO 與多語言網站｜夏裕科技」 (drops 台北).
   - /crm/: live 「網站後台與 CRM 建置：用 Payload CMS 自己更新網站｜夏裕科技」 → built 「企業系統與 CRM：Payload CMS 網站後台、CRM 導入與串接｜夏裕科技」 (acceptable, keeps 網站後台/CRM/Payload; Yufan call).
   Use the deck titles (= live) for software and website; 「台北」 is the local-intent keyword.
3. **One contact target.** Inner pages now have their own `form[data-form="project"]` with the 7 new `need` values (web, software, crm, integration, ai-support, ai, other). `forms.js` sends `topic` = the visible label, so the admin endpoint is unaffected by the new values: OK. But the header/hero links still say `/#contact`. Pick one: each page's own `#contact` for in-page CTAs, and for pages without a form (products, case-studies, ai-search, about) point at the new home's contact section once it exists.

Consistency (nice-to-have)
- Demo labels drift: 示意資料 (home, engine cards) vs 示範資料 (live captions reused on software/crm/case-studies: 「畫面為示範資料」). Both are honest. Pick one site-wide; 示意資料 is what the spec and the home use.
- The same three internal systems (合約簽署, Tadapop 營運後台, 曝光引擎後台) appear on software, crm, system-integration, products and case-studies. Fine as proof, but vary which one leads per page so the site doesn't feel like it has only three things.

---

## /new/software/ deck (content/software.md) + built page

Pass 2. Deck: live text VERBATIM, AI SEO upsell line removed (spec §5), five work cards correctly labeled 自有產品／內部系統. 5-second test: pass (H1 + 「讓軟體配合您的工作…」).
Must-fix: title (cross-cutting 2). Nothing else.
Nice-to-have: 適用情境 4 bullets are new but each maps to a live capability: OK. Deck Q1 (own form vs shared form): built page has its own form with all six services: good, keep. Q2: no client software project is public; keep own work only.
zh/en parity: EN built page title "Custom Software & App Development in Taipei" keeps Taipei. Good; zh should too.

## /new/website/ deck (content/website.md) + built page

Pass 2. Deck: Travis removed (C3), 5 work cards (3 client, 2 own product) labeled. CMS capability linked to /crm/. Guide article links kept.
5-second test: pass.
Must-fix: title (cross-cutting 2).
Decisions: Q1 Travis removal = FACTS C3 (Yufan). Q2 「會員平台」: the home S03 card 2 (spec 定稿) lists 「企業網站・多語系網站・會員平台」 but the website page doesn't claim member platforms. Recommend the page adds one line under 網站後台 or 服務項目: 「需要會員登入、預約等功能時，搭配客製化軟體開發 →」 so the home card tag is honored without inventing a website-specific feature. Q3: only desktop shots without Travis; a phone crop of jean/azw can be made from the real sites (a real screenshot, not a mock).
SEO: H1 changes from 「網站建置與數位行銷」 to 「網站設計與數位平台」; 「網站建置」 must stay in title/intro (it does in the intro: 「洽詢網站建置服務」 and FAQ). OK.

## /new/crm/ deck (content/crm.md) + built page

Pass 2. Deck: Payload/CRM content VERBATIM, comparison tables dated 「2026 年 11 月整理」, new 營運管理後台 block uses own systems with labels.
5-second test: borderline. H1 「企業系統與 CRM」 + value line is abstract; the live hook 「網站內容自己改，不用每次找工程師。」 is what an owner understands. Keep it as the first sentence of the intro (deck does) and make it visually prominent.
Must-fix: none.
Decisions: Q1 no client CMS/CRM case is public (namyang is a pitch demo, must not be shown). Q2 CRM table: keep the date line; recheck vendor prices only if older than 3 months at cutover. Q3 reusing internal systems: OK with labels.

## /new/system-integration/ deck (content/system-integration.md)

Pass 2 (deck only). Facts check: capabilities 1–5 all trace to live lines (software #items, crm #items/#connect, line-ai add-on incl. vendor list and read-only wording). Diagram caption 「示意圖：實際串接項目依您的系統與需求規劃。」 is good expectation-setting.
5-second test: pass (「資料不用手動搬，同一件事不用在三個系統各打一次。」 is a strong, concrete hook).
Must-fix
1. **H2 「我們做過的整合」 overclaims.** The four cards are our own systems; only some are integrations on their face. Rename to 「我們自己的系統，也是這樣串起來的」 (or 「實際運作中的系統」) and make each card say what is connected, using only live facts: LINE AI (LINE ↔ AI ↔ 負責人 Email ↔ Google 試算表); AI 曝光引擎後台 (Google 造訪、預約點擊、AI 提及 in one page); 合約簽署 (簽完自動寄出完整合約). Tadapop 營運後台 has no stated integration; drop it here or describe it only as 「資料集中在一個畫面」.
2. `/#contact` CTAs (cross-cutting 3).
Nice-to-have: FAQ 1 「多數情況可以」 is a good hedge; keep. Q2 ERP: keep ERP only as a diagram node (it is in the live /crm/ diagram) and no vendor names. Q3 Zapier/n8n/webhooks: don't mention until Yufan confirms.

## /new/products/ deck (content/products.md)

Pass 2 (deck only). Facts match FACTS §6 (Tally: iPhone、Mac 與網頁版; Tadapop: iPhone、iPad 與 Android). Internal systems labeled. No user counts or ratings.
5-second test: pass.
Must-fix
1. FAQ 3 question 「夏裕 AI 曝光引擎可以先試用嗎？」: the answer correctly says it is a free check, not a trial, but the question itself promises a trial. Change the question to 「可以先免費看看 AI 怎麼介紹我的公司嗎？」 (or 「有免費檢測嗎？」). Keeps us clear of 「試用」 wording near AI products. Same for EN FAQ 3 "Can I try the AI Visibility Engine first?" → "Can I see what AI says about my company for free?".
Decisions: Q1 Hatchy and Claude 技能商店: **keep them off this page.** In v2 build.py Hatchy is deliberately a nofollow footer-only link (kids app, beta, kept out of nav/llms/sitemap) and the skills shop has no price yet. Q2 Tally app screenshot: only tally-phone.webp (labeled demo on live) exists; use it with label. Q3: keep 「客戶登入就能看到檢測結果」 as the only dashboard mention.

## /new/case-studies/ deck (content/case-studies.md)

Pass 2 (deck only). Only live-public work used; Jeanify line reverted to the verifiable live text (good); TIVA/RealGifts/gift.me/笨蛋工作室 as logos only; own products labeled 自有產品, never 客戶.
5-second test: weak but honest. Under 「成功案例」 an owner sees 3 client websites and then mostly our own products. Put 網站 (client work) first, as drafted, and keep own products clearly labeled.
Must-fix
1. **Drop FAQ 2 「為什麼沒有成效數字？」 (and EN "Why are there no results numbers?").** It draws attention to the absence of results and reads as a small-company signal (house rule: no small-company signals). The spec only says don't show numbers you don't have; it doesn't require explaining why.
2. FAQ 1 「系統畫面因為含客戶資料，以示範資料呈現」: OK for the engine and contract system. Keep.
3. `/#contact` CTA (cross-cutting 3).
Decisions: Q1 Azure Waves Realty and SHX labels: Yufan must say whether they are clients or related companies (SHX shares the 夏裕 name). Until then use the neutral label 「網站作品」 instead of 「客戶專案」 on those two. Q2 logo permission: Yufan. Q3 detail pages: later, only with Yufan's notes. Q4: moot if FAQ 2 is dropped.
Label consistency: 「自有使用」 (LINE AI card) is a new label; use 「內部系統」 or 「自有產品」 to match the rest.

## /new/ai-search/ deck (content/ai-search.md)

Pass 2 (deck only). All 29 article slugs listed exist under /ai-search/; LINE AI and website guide groups point at real live URLs; empty spec categories are hidden (correct per §7); article count not printed (FACTS O4).
5-second test: pass.
Must-fix: none.
Decisions: Q1 hub title: recommend the combined title 「技術觀點｜AI SEO 知識庫、網站與 AI 客服文章｜夏裕科技」 (keeps the ranking phrase). Q2 13 家業者比較表: keep (competitor comparison, not a client count). Q3: Yufan.
Cutover note: articles.py writes the live hub today; see CUTOVER §2.
