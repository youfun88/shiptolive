# FACTS.md: what the new shiptolive.com may say

Content manager, 2026-12-22. Source of truth = the live site today (checked by curl on 2026-12-22, matches `scripts/v2/bodies/` on main at 5379a838) plus Yufan's standing decisions (memory notes). If a fact is not on this sheet, the new pages must not state it. When a deck needs something not listed here, use neutral copy and add it to "Open questions" at the bottom.

Legend for sources: `/x/` = https://www.shiptolive.com/x/ (zh) and `/en/x/` (en). `bodies` = `scripts/v2/bodies/<lang>/<slug>.html`.

---

## 1. Company

| Fact | Exact wording to reuse | Source |
|---|---|---|
| Brand | 夏裕科技（Ship to Live）; EN: Ship to Live (夏裕科技) | every page |
| Legal name | 夏裕科技股份有限公司 | /about/ FAQ, footer |
| Tax ID | 統一編號 90173045・可開統一發票 | /about/ FAQ, footer (scripts/v2/build.py) |
| Founded | 2022（「公司成立於 2022 年」 / "founded in 2022"). Never 2026. | /about/, /en/about/, llms.txt |
| HQ / market | 總部在台北，服務台灣與歐美 / Headquartered in Taipei, serving Taiwan, Europe and North America | /about/, footer |
| Parent | 母公司：QY LLC（美國加州聖地牙哥，2016 年成立） / Parent company: QY LLC, San Diego, California (founded 2016). 2016 belongs to QY only, never to 夏裕科技. | scripts/v2/build.py footer + JSON-LD |
| Slogan | 敢想。敢作。敢創新。 / Dare to think. Dare to build. Dare to innovate. | footer, llms.txt |
| Languages | 中英雙語 / Chinese and English | /about/ |
| Founder | Yufan Chen，創辦人兼技術長 / Founder & CTO. 「全端工程師，親自設計並開發夏裕 AI 曝光引擎與 LINE AI 客服系統，負責每個專案的技術架構與上線。中英雙語，服務台灣與美國客戶。」 | /about/ |
| Team | Shown as roles / disciplines only: 軟體開發工程師、AI 工程師、系統工程師、系統架構師、視覺與 UI／UX 設計、內容與數位行銷. Wording used live: 「依照專案需求整合…專業與合作團隊」 (team + long-term partners). No headcount anywhere. | /about/ 團隊與技術 |
| Approved "about" text (spec §5 定稿) | 「夏裕科技（Ship to Live）是一間具備自主研發能力的資訊軟體及數位科技公司。…運用於企業專案。」 | spec §5 |

## 2. Contact routes and response promises

| Fact | Value | Source |
|---|---|---|
| Email | yufan@shiptolive.com | every contact block |
| LINE | LINE 官方帳號 @shiptolive, https://line.me/R/ti/p/@shiptolive (「加 LINE 好友直接問我們最快」) | home, /about/ FAQ |
| Facebook Messenger | NOT a contact route for now: button removed 2026-12-30 until Meta app review passes. Do not link it. | Yufan |
| Phone | NOT published on the site (llms.txt: "phone is not published"). Do not add 02-25773056. | llms.txt |
| Consult booking | https://calendly.com/yufansapp/20min | every page |
| Consult length (visible copy) | **10 分鐘** / 10-minute, everywhere on live zh+en. See conflict C1. | all pages |
| Form reply time | 1–2 個工作天內回覆 / within 1–2 business days | home, /about/, /software/, /website/, /crm/ |
| Free AI check reply | 1–2 個工作天內回覆報告 | /ai-visibility-engine/, /seo-aeo-geo/ |
| Project form endpoint | `https://admin.shiptolive.com/api/contact` via `assets/v2/site.js`, `form[data-form="project"]` | assets/v2/site.js:222 |
| Free check form | `form[data-form="check"]` inside `id="check"` on /ai-visibility-engine/, same endpoint. Fields: 姓名, Email, 網站網址, 主要服務城市, 客戶最常問的 3 個問題（選填）, 競爭同業（選填，最多 3 家）, 您是怎麼找到我們的？（選填） | /ai-visibility-engine/ |
| Project form fields (live) | 姓名, Email, 公司名稱（選填）, 服務需求 (radio), 需求說明, 您是怎麼找到我們的？（選填） | home |
| Project form "need" values (live home) | AI SEO（AEO／GEO）／網站建置與數位行銷／客製化軟體開發／LINE 官方帳號＋AI 客服／Facebook 粉專＋AI 客服／網站後台與 CRM 建置／其他需求 | home |

## 3. The six services (spec §4 S03 names) and what we can claim

Names on the new site: 1 客製化軟體開發 · 2 網站設計與數位平台 · 3 企業系統與 CRM · 4 系統整合與流程自動化 · 5 AI 應用與智慧客服 · 6 **AI SEO 與數位成長** (house rule; spec's 「AI 搜尋優化與數位成長」 is overridden).

| # | Confirmed capabilities (live wording) | Price wording | Source |
|---|---|---|---|
| 1 Software | 企業系統開發、App 開發（同一套程式開發 iPhone 與 Android，並協助上架）、預約與會員平台、系統整合（串接現有軟體、資料庫及 API）、既有系統維護、AI 流程自動化（文件處理、資料整理、日常工作流程）. Way of working: 先把需求談清楚、分階段交付可操作版本、能沿用的就不重做、AI 工具＋工程師程式審查與功能測試. | 依專案報價 | /software/ |
| 2 Website | 企業網站建置、網站改版、SEO 搜尋優化、多語言網站、網站維護. Process: 需求與內容 → 設計稿確認 → 開發與 SEO 設定（標題、描述、網站地圖、結構化資料）→ 測試與上線（手機與電腦、PageSpeed、sitemap + Search Console）→ 上線後維護. | 依專案報價 | /website/ |
| 3 CRM | Payload CMS（MIT 開源）網站後台；舊網站資料搬家；員工帳號與權限；CRM 挑選與導入 (HubSpot, Zoho, 漸強 CRESCLAB, Omnichat compared); 系統串接（網站表單、LINE、CRM、AI 曝光引擎）; 教育訓練與維護（主機、備份、更新）. Security claims allowed: PBKDF2 加鹽雜湊, 5 次錯誤鎖 10 分鐘, 欄位級權限. "CRM 訂閱費由您直接付給廠商，我們不從中加價，只收導入與串接費用". | 依專案報價; 上線後另有主機與維護月費 | /crm/ |
| 4 Integration | NO live page. Confirmed bits only: 串接現有軟體、資料庫及 API (/software/); 網站表單、LINE 官方帳號、CRM 與夏裕 AI 曝光引擎互相串接 (/crm/); Payload 內建 API，可串 LINE、CRM、ERP (/crm/); LINE AI 加購串接 Shopline、Shopify、91APP、WooCommerce、iCHEF、Google 日曆 (/line-ai/); Google 試算表即時資料 (/line-ai/); 「API 串接、資料交換、工作流程整合」 (home 技術能力). Anything else (e.g. ERP integration delivered, RPA, specific SaaS) = not confirmed. | 依專案報價 | as listed |
| 5 AI Solutions | LINE AI, Facebook AI, Instagram AI (see §5 below) + AI 流程自動化 (/software/). | see §5 | /line-ai/ /facebook-ai/ /instagram-ai/ |
| 6 AI SEO | See §4. | NT$3,900 起 | /seo-aeo-geo/ |

## 4. AI SEO and the AI 曝光引擎

| Fact | Value | Source |
|---|---|---|
| Product name | 夏裕 AI 曝光引擎 / Ship to Live AI Visibility Engine; 自主研發 / in-house | all |
| What it does | 用客戶會問的問題詢問 ChatGPT、Gemini、Claude、Perplexity；記錄 AI 是否提到您、推薦了哪些同業、引用了哪些網站；找出網站優先改善項目 | /ai-visibility-engine/ |
| Frequency | AI 平台每月重新檢測一次（同一組問題）；Google 搜尋與網站健康每天檢查（預設一天 1 次，可加購次數） | engine FAQ |
| Dashboard | 專屬後台 (admin.shiptolive.com): Google 造訪、預約點擊、AI 提及、網站問題、歷史紀錄、競爭同業比較 | engine page |
| Approval | 涉及網站內容發布的修改，先交由您確認，您同意才上線 | engine, seo |
| Metrics names | 提及率、引用率 | /seo-aeo-geo/ |
| 5-step loop | 監測、分析、建議、審核、線上追蹤 | /seo-aeo-geo/ |
| No-guarantee line | 「沒有人能保證特定平台一定推薦或排名一定提升」 must stay near any promise | engine, seo |
| 交付保證 | 「每月該交的檢測報告、文章與改善項目，如果因為我們的原因沒有在當月交付，當月月費不收。」 | engine, seo |
| Free check | 免費、不用先簽約；提供網址＋主要服務城市；報告含 AI 是否提到您、推薦了哪些同業、優先改善項目；1–2 個工作天回覆；不是即時線上工具 | engine |
| Price (public) | 每月 NT$3,900 起（未稅）. Plans as shown on /seo-aeo-geo/: 監測 Monitor NT$3,900 起／月；成長 Grow、進階 Scale 依需求報價；方案內容與報價在 10 分鐘通話中說明. Plan details stay off other pages (memory rule 12-17). | /seo-aeo-geo/ |
| Contract terms | 監測可月繳; 6 個月 is the recommended minimum; 成長／進階最少 3 個月; 自動按月續約 unless 30 days written notice; 需要統一發票另加 5% 營業稅; possible one-time 啟動設定費 for existing sites. Keep only on /seo-aeo-geo/. See conflict C2. | /seo-aeo-geo/ FAQ |
| Onboarding | 線上簽約 → 請款單（匯款）→ 入帳後 1–2 個工作天開通後台 → 3–5 天內第一份診斷報告 | /seo-aeo-geo/ |
| NT$699 offer | Does NOT apply to AI SEO | /seo-aeo-geo/ FAQ |
| Partners | 轉介與白牌 partner program for 網頁設計公司／行銷工作室 | /seo-aeo-geo/ FAQ |
| Knowledge base | 「35 篇」 AI SEO 教學 (count used live; verify before reuse, see O4) | home, /ai-search/ |

## 5. AI customer service (service 5)

| Fact | Value | Source |
|---|---|---|
| LINE AI name | LINE 官方帳號＋AI 24 小時客服 | /line-ai/ |
| LINE AI prices (NT$, 未稅) | 入門 NT$1,190／月，免設定費（自己設定）；輕量 NT$2,490／月 + 首次設定 NT$9,900；標準 NT$4,900／月 + 首次設定 NT$19,900；企業 NT$9,900／月起（12 個月合約）. 「月費 NT$1,190 起」. All monthly, 隨時可以取消. | /line-ai/ |
| LINE AI USD (en pages) | Starter US$39; Light US$79 + US$299 setup; Standard US$159 + US$599; Enterprise from US$319. "From $39 a month". | /en/line-ai/ |
| Limited-time offer (限時優惠; was 年底限時優惠, extended 2026-12-26) | 2027/1/31 23:59（台灣時間）前訂閱入門／輕量／標準 or 預約 FB/IG：前 12 個月 NT$699、免設定費，第 13 個月起原價. **Ends 2027-01-31.** New pages should not hard-code it (see C5). | /line-ai/, /facebook-ai/ |
| LINE AI demo | 免費示範 at /line-ai/demo/ (選行業、體驗碼、不用留資料). Never call it 「免費試用」. | /line-ai/ |
| LINE AI setup | 客人最常問的約 10 題 Q&A；收到後 2 天內完成設定和測試 | /line-ai/ |
| FB AI | Facebook 粉專＋AI 24 小時客服. NT$790／月（未稅），含每月 300 位月活躍聯絡人；超過每 100 位 +NT$450；首次設定 NT$3,000（只收一次, waived in offer). Status: **目前開放預約**，Meta 審核通過後依預約順序開通，開通後下個月 1 日才計費. | /facebook-ai/ |
| IG AI | Same price/status as FB (300 contacts counted FB+IG combined). Status: 目前開放預約. | /instagram-ai/ |
| Existing AI SEO clients | LINE AI 首次設定半價、月費 9 折 | /line-ai/ |

## 6. Own products

| Product | Approved description | Link | Source |
|---|---|---|---|
| 夏裕 AI 曝光引擎 | AI 搜尋分析與品牌能見度管理平台 (spec) / 自主研發的 AI 搜尋分析系統 (live) | /ai-visibility-engine/ | spec S04, /about/ |
| Tally | 給律師與顧問的工時記錄與請款 App（iPhone、Mac 與網頁版） | https://www.tallybillable.com/ | /software/ |
| Tadapop | 和朋友一起養成習慣的 App（iPhone、iPad 與 Android）; spec line 「結合社群互動與目標管理的習慣養成 App」 | https://tadapop.app/ | /software/ |
| Internal: 線上合約簽署系統 | 線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約（畫面為示範資料） | none (internal) | /software/ |
| Internal: Tadapop 營運後台 | App 的即時營運後台：用戶、挑戰、回報與閃退 | none (internal) | /software/ |
| LINE AI 客服系統 | built by Yufan (about bio); product page /line-ai/ | /line-ai/ | /about/ |

Do NOT claim user counts, ratings, downloads or App Store rankings for Tally/Tadapop. One exception, asked for by Yufan 2026-12-30: Tadapop has 近 400 個帳號 and 一週 120 多人在用 (396 accounts, 127 active in the last 7 days, Yufan's own left out). Always show the month beside it; never write 超過 400.

## 7. Client work shown publicly on the live site today

| Work | Where live | Allowed on new site? |
|---|---|---|
| Jeanify (Jean Riley), soldbyjean.com, 聖地牙哥房地產經紀人網站 | /website/ work grid, home logo wall | Yes |
| Azure Waves Realty, azwrealty.com, 聖地牙哥物業管理公司網站 | /website/ | Yes |
| SHX 夏裕企業顧問, shxtraining.com, ESG 企業訓練網站 | /website/, logo wall | Yes |
| Tadapop / Tally marketing sites | /website/ | Yes, but label 自有產品 (own product), never 客戶 |
| Logos: 台灣智匯願景協會 TIVA, RealGifts, gift.me, 笨蛋工作室 Stupid Particle | home logo wall | Yes as logos (no project detail exists on the site, so no case cards) |
| Travis Bradberry site (travisbradberry.com), logos Travis Bradberry, TalentSmartEQ, LEADx | /website/ hero + grid, home logo wall | **No** per rules (brief + Travis confidentiality). See C3. |
| namyang demo (/namyang/, /crm/namyang/) | noindex pitch demo | No (not a client; pitch) |
| WU LAW / Queenie, gohike / 山行接駁 | not on site | Never |

No case study on the live site has metrics. The only numbers in result-style blocks are labeled demo (範例法律事務所, 0→26 etc.). They must stay labeled 示範資料 and must never appear on /case-studies/.

## 8. Known conflicts (need Yufan)

- **C1 Consult length.** All visible copy says 10 分鐘; the Calendly URL is `/20min` (event length changed to 10 min on 12-17 per memory, slug unchanged). Spec §8 asks to unify. Recommendation: keep "10 分鐘" in copy, or use neutral 「預約免費諮詢」 (what /new/ uses). Either way never say 20.
- **C2 AI SEO price wording differs by page.** Home + engine: 「6 個月合約每月 NT$3,900 起（未稅）」. /seo-aeo-geo/: 「每月 NT$3,900 起（未稅）」 and FAQ says Monitor can be paid monthly (6 months recommended; Grow/Scale min 3 months). Memory rule (12-17): AI SEO shows only 「NT$3,900 起」. Recommendation: everywhere except /seo-aeo-geo/ say 「每月 NT$3,900 起（未稅）」 and drop "6 個月合約"; confirm.
- **C3 Travis portfolio.** Live /website/ uses travisbradberry.com as its hero work and the home logo wall shows Travis Bradberry, TalentSmartEQ, LEADx. llms.txt says founder is "former CTO of TalentSmartEQ". The house rule says never show Travis. New pages must drop them; cutover then removes them from the live site. Confirm Yufan is OK losing that portfolio item and whether the llms.txt bio line stays.
- **C4 Spec name vs house rule.** Spec service 6 = 「AI 搜尋優化與數位成長」; house rule = 「AI SEO 與數位成長」. House rule wins. Live /seo-aeo-geo/ itself still says 「AI SEO，也叫 AI 搜尋優化（AEO／GEO）」 and its H1 kicker is 「AI SEO（AEO／GEO 優化）」; the new version should drop 「AI 搜尋優化」.
- **C5 NT$699 offer ends 2026-12-31.** If cutover is after 12-31, any copied 699 text is stale. If before, the live countdown JS on /line-ai/ handles it, but static text on new pages won't. Keep 699 only on the existing live LINE/FB/IG pages; new overview pages show regular prices + "see current offer" link.
- **C6 Spec S06 claim 「支援台灣及歐美市場的客戶」** matches live 「服務台灣與歐美」. OK. Founder bio says 「服務台灣與美國客戶」. Minor; fine.
- **C7 Engine description.** Spec: 「AI 搜尋分析與品牌能見度管理平台」 vs live 「AI 搜尋分析系統」. Both acceptable; pick one per language and use it on every page.
- **C8 Logo wall mixed roles.** Live wall mixes own products (Tally, Tadapop) with clients. Spec §S05 says separate. /new/ already removed them from the wall. Good; keep.

## 9. Open questions (no answer on the site; use neutral copy until Yufan says)

- O1 Which logo-wall clients (TIVA, RealGifts, gift.me, 笨蛋工作室) actually had what work done? No public detail exists, so they can only be logos, not case cards.
- O2 Any CRM / integration client project that can be shown? Only /crm/namyang/ (a pitch demo) exists; do not present it as a client case.
- O3 Phone number on the site: currently not published. Keep it that way unless Yufan says.
- O4 "35 篇" article count: /ai-search/ has 29 article folders + LINE AI and website guides under other paths (37 linked from the hub). If the new hub shows a count, compute it from the real list.
- O5 Budget ranges / timeline options for the spec §8 project form: none approved. Use 選填 free text, no NT$ ranges.
