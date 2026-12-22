# Copy deck: 網站設計與數位平台 (service 2)

Preview paths: zh `/new/website/` · en `/en/new/website/`
Spec: §4 S03 card 2, §5 row 網站設計與數位平台 (brand sites, multilingual, CMS, UX, maintenance and necessary SEO; real site screenshots; AI visibility is not the only goal of a website).

Source tags: `[L:/website/#x]` = https://www.shiptolive.com/website/ (= `scripts/v2/bodies/zh/website.html`; en `/en/website/` = `bodies/en/website.html`), `[L:/crm/]`, `[L:/new/#work]`, `[S§x]`, `[NEW]`. `CONTACT` = project-contact target the UI team builds (today `/#contact`, `/en/#contact`).

Changes vs live: Travis Bradberry site removed from hero and work grid (house rule); hero uses Jeanify / Azure Waves instead. H1 renamed to the service name. CMS added as a capability (facts from /crm/). The AI line is kept as one point under SEO, not a headline.

---

## zh-TW

**Title tag** (keep live): 台北網站設計與建置、SEO 優化、多語言網站｜夏裕科技 `[L]`
**Meta description** (keep live): 夏裕科技提供企業網站建置、網站改版、SEO 搜尋優化、多語言網站與網站維護，讓您的網站不只好看，也真正發揮效益。總部台北，服務台灣與歐美。 `[L]`

### Hero
- Eyebrow: Web & Digital Platforms `[S§3]`
- **H1:** 網站設計與數位平台 `[S§3; live H1 was 「網站建置與數位行銷」]`
- Value line: 讓您的網站不只好看，也真正發揮效益。 `[L hero]`
- Intro: 建立兼具品牌形象、使用體驗及商業效益的專業網站與數位平台。從企業網站、品牌形象網站到多語言網站，並透過 SEO 搜尋優化，讓更多有需求的客戶找到您。 `[S§4 card 2 + L hero]`
- Primary CTA: 洽詢網站建置服務 → `CONTACT` `[L]`
- Secondary CTA: 預約 10 分鐘免費諮詢 → Calendly `[L]`
- Visual: `/assets/v2/img/work/jean-desktop.webp` (desktop) + a phone crop if the UI team has one; caption 我們做的網站：Jeanify（Jean Riley）房地產經紀人網站 `[L:/website/#work + L:/new/#work]`. Alternative: `azw-desktop.webp`, caption 我們做的網站：Azure Waves Realty 物業管理公司網站. Do not use any `tb-*` image.

### 服務項目 (capabilities, id `items`, 6 cards)
1. 企業網站建置：依照品牌形象與服務需求，設計適合的企業網站，清楚呈現產品、服務及聯絡資訊。 `[L:#items VERBATIM]`
2. 網站改版：改善老舊網站的設計、速度、行動裝置體驗及管理方式。 `[L:#items]`
3. 多語言網站：建置中英文及其他語言版本，協助企業服務不同市場。 `[L:#items]`
4. 網站後台（CMS）：Banner、最新消息、商品、門市據點和 SEO 設定，員工登入就能更新，不用每次找工程師。 `[L:/crm/ hero]` → 了解企業系統與 CRM `/new/crm/`
5. SEO 搜尋優化：改善網站架構、內容與搜尋關鍵字，提升網站在 Google 等搜尋引擎的能見度。上線就讀得到：結構化資料、llms.txt、AI 爬蟲設定。 `[L:#items + L:#process AI line, shortened]`
6. 網站維護：提供網站更新、功能調整與技術維護服務。 `[L:#items]`
- Line under the cards: 需要會員登入、預約等功能時，搭配客製化軟體開發 → `/new/software/` `[REVIEW; honors home card tag 「會員平台」 via L:/software/#items 「預約與會員平台」]`

### 適用情境 (id `fit`)
- H2: 適合這些情況 `[NEW]`
- 還沒有網站，或網站太舊。 `[L home 「適合網站太舊，或還沒有網站的公司」]`
- 手機上不好讀、速度慢、自己改不動。 `[L:#items 網站改版 「設計、速度、行動裝置體驗及管理方式」]`
- 要服務海外客戶，需要中英文網站。 `[L:#items 多語言網站]`
- 網站內容常常要更新，想讓員工自己改。 `[L:/crm/ hero]`

### 網站作品 (work, id `work`)
- H2: 網站作品 `[L:#work]`
- Sub: 以下是我們設計建置、目前仍在線上的網站。點開可以直接看。 `[L:#work VERBATIM]`
- 5 cards (Travis removed), order and text from live `[L:#work]`:
  1. Jeanify (Jean Riley)・聖地牙哥房地產經紀人網站 → https://www.soldbyjean.com/ · `jean-card.webp` · label 客戶專案
  2. Azure Waves Realty・聖地牙哥物業管理公司網站 → https://www.azwrealty.com/ · `azw-card.webp` · label 客戶專案 (pending case-studies Q1)
  3. SHX 夏裕企業顧問・ESG 企業訓練網站 → https://www.shxtraining.com/ · `shx-card.webp` · label 客戶專案 (pending case-studies Q1)
  4. Tadapop・習慣挑戰 App 官網（英文） → https://www.tadapop.app/ · `tadapop-card.webp` · label 自有產品
  5. Tally・計時與請款 App 官網（英文） → https://www.tallybillable.com/ · `tally-card.webp` · label 自有產品
- Link: 看全部成功案例 → `/new/case-studies/`

### 網站怎麼做 (process, id `process`) VERBATIM `[L:#process]`
- H2: 網站怎麼做：從需求到上線
- 5 steps: 需求與內容／設計稿確認／開發與 SEO 設定／測試與上線／上線後維護 (live texts)
- Keep the two guide links VERBATIM: 網站頁面設計指南 `/website/page-design/`、網站設計公司怎麼選 `/website/web-design-company/`
- The live AI line (「網站上線就讀得到…讓 ChatGPT 能推薦 您的公司。了解 AI SEO」) moves into capability 5 above; one small link remains: 想讓 AI 也推薦您？看 AI SEO 與數位成長 → `/new/seo-aeo-geo/` `[NEW link text]`

### 常見問題 (id `faq`, 5 items) VERBATIM `[L:#faq]`
可以只做網站改版，不重新開發嗎？／網站建置怎麼報價？／做好的網站，Google 和 AI 找得到嗎？／有做中英文或多語言網站嗎？／網站上線後可以協助維護嗎？

### CTA (bottom)
- H3: 想建立新網站，或改版現有網站？ `[L:#cta]`
- Text: 告訴我們您的需求，我們將於 1–2 個工作天內回覆。 `[L:#cta]`
- Buttons: 洽詢網站建置服務 → `CONTACT` · 預約 10 分鐘免費諮詢 → Calendly
- Related: 企業系統與 CRM `/new/crm/`・客製化軟體開發 `/new/software/`・AI SEO 與數位成長 `/new/seo-aeo-geo/`

---

## en

**Title tag** (keep live): Website Design & SEO in Taipei | Ship to Live
**Meta description** (keep live): Website design and development in Taipei: company sites, redesigns, SEO, multilingual sites and maintenance, built to bring in customers. Based in Taipei, serving Taiwan, Europe and North America.

- **H1:** Web & Digital Platforms `[S§3]` · Value line: A website that looks good and actually works for your business. `[L:/en/website/]`
- Intro: Create websites and digital platforms that balance brand identity, usability and business goals, from a simple brand site to a multilingual site, then optimize them for search so more of the right customers find you. `[S§4 card 2 en + L hero]`
- CTAs: Discuss your website → `CONTACT` · Book a free 10-minute call → Calendly
- Hero caption: A site we built: Jeanify (Jean Riley), a San Diego real estate website
- **What we do** (6): Company websites / Website redesigns / Multilingual websites (VERBATIM `[L:/en/website/#items]`) + Website admin (CMS): Your team logs in and updates banners, news, products, store locations and SEO settings. No developer ticket needed. `[L:/en/crm/ hero]` + SEO (VERBATIM, plus "Readable by AI from day one: structured data, llms.txt and AI crawler access.") + Website maintenance (VERBATIM). Line under the cards: Need member logins or booking? Pair it with custom software development → `/en/new/software/`.
- **When it fits** `[NEW]`: No website yet, or an old one. / Hard to read on phones, slow, and hard to edit. / You serve overseas customers and need Chinese and English. / Content changes often and your team wants to update it themselves.
- **Websites we built**: sub VERBATIM "Live sites we designed and built. Open any of them to look around." + 5 cards from `[L:/en/website/#work]` without Travis Bradberry; labels Client project / Our product.
- **How we build your website** VERBATIM `[L:/en/website/#process]` + guide links; small link "Want AI to recommend you too? See AI SEO & Digital Growth" → `/en/new/seo-aeo-geo/`.
- **FAQ** VERBATIM (5) `[L:/en/website/#faq]`.
- **CTA** VERBATIM `[L:/en/website/#cta]`: Building a new site, or redoing the one you have? / Tell us what you need. We reply within 1–2 business days. Related links → `/en/new/crm/`, `/en/new/software/`, `/en/new/seo-aeo-geo/`.

---

## Open questions for Yufan
1. Removing the Travis Bradberry site drops the strongest portfolio item (FACTS C3). Confirm you're OK with that on the new site.
2. (Resolved: member platforms are handled by a link line to custom software, no website-specific claim.)
3. Hero phone shot: none exists without Travis. A real phone screenshot of soldbyjean.com or azwrealty.com can be taken (real site, not a mock). OK to capture one?
