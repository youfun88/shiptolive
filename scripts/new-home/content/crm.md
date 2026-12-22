# Copy deck: 企業系統與 CRM (service 3)

Preview paths: zh `/new/crm/` · en `/en/new/crm/`
Spec: §4 S03 card 3, §5 row 企業系統與 CRM (CRM, CMS, member data and business operations management; keep the existing page's weight).

Source tags: `[L:/crm/#x]` = https://www.shiptolive.com/crm/ (= `scripts/v2/bodies/zh/crm.html`; en `/en/crm/` = `bodies/en/crm.html`), `[L:/software/]`, `[S§x]`, `[NEW]`. `CONTACT` = project-contact target the UI team builds (today `/#contact`, `/en/#contact`).

Changes vs live: H1 becomes the service name; spec value line added; a short 「營運管理後台」 block uses our own internal systems as real examples (the live page has none); the long sections (Payload why, security, options tables) are kept but trimmed in order. Do not use `/crm/namyang/` or the namyang CMS demo (pitch, not a client).

---

## zh-TW

**Title tag** (keep live): 網站後台與 CRM 建置：用 Payload CMS 自己更新網站｜夏裕科技 `[L]`
**Meta description** (keep live): 夏裕科技用開源的 Payload CMS 幫企業建置網站後台：Banner、最新消息、商品、門市據點與 SEO 都能自己更新，草稿預覽、版本紀錄、權限控管。也協助挑選與串接 CRM（HubSpot、Zoho、漸強 CRESCLAB、Omnichat）。依專案報價。 `[L]`

### Hero
- Eyebrow: Business Systems & CRM `[S§3]`
- **H1:** 企業系統與 CRM `[S§3; live H1 「網站後台與 CRM 建置」]`
- Value line: 整合客戶、業務、內容及內部營運資料，提升企業管理效率。 `[S§4 card 3]`
- Intro: 網站內容自己改，不用每次找工程師。我們用開源的 Payload CMS 幫企業建置網站後台與客戶管理系統（CRM）；會員、詢問表單和客戶資料也集中在同一個後台管理。 `[L hero tagline + paragraph, trimmed]`
- Primary CTA: 討論您的後台需求 → `CONTACT` `[L]`
- Secondary CTA: 預約 10 分鐘免費諮詢 → Calendly `[L]`
- Visual: live HTML admin mock (admin.yourcompany.com, 週年慶活動開跑) with caption VERBATIM 「示範畫面：在後台改好按發佈，網站馬上更新（示意資料）」 `[L hero]`

### 服務項目 (capabilities, id `items`, 6 cards) VERBATIM `[L:#items]`
網站後台建置／舊網站資料搬家／員工帳號與權限／CRM 挑選與導入／系統串接／教育訓練與維護 (live texts). On 系統串接 add link → `/new/system-integration/`.

### 營運管理後台 (id `ops`, new block)
- H2: 營運管理後台與會員系統 `[NEW heading; spec card tag 「營運管理後台」]`
- Text: 除了網站後台，我們也開發企業內部的管理系統：會員管理、客戶資料、預約與服務管理，依您的營運流程設計。 `[L:/software/#items 「企業系統開發」「預約與會員平台」]`
- Real examples (own systems):
  1. Tadapop 營運後台・內部系統：App 的即時營運後台：用戶、挑戰、回報與閃退，一個畫面看完。 `[L:/software/#work]` · `tadapop-admin-card.webp`
  2. 夏裕 AI 曝光引擎客戶後台・自有產品：客戶登入就能看到檢測結果。 `[L:/software/#work]` · `eng2-card.webp`, caption 畫面為示意資料
  3. 線上合約簽署系統・內部系統：簽署紀錄集中管理，雙方簽完自動寄出完整合約。 `[L:/software/#work]` · `con-card.webp`, caption 畫面為示意資料
- Link: 了解客製化軟體開發 → `/new/software/`

### 適用情境 (id `fit`)
- H2: 適合這些情況 `[NEW]`
- 每次改 Banner、最新消息都要找工程師。 `[L hero 「不用每次找工程師」]`
- 客戶資料分散在 LINE、Email 和門市，沒有地方集中看。 `[L:#items CRM 挑選與導入 「依您的客戶在哪裡（LINE、Email、門市）」]`
- 想換掉舊後台，但資料太多不敢搬。 `[L:#items 舊網站資料搬家]`
- 員工共用一組帳號，誰改了什麼不知道。 `[L:#security 「每人一組帳號、離職就停用、不共用密碼」]`

### 為什麼選 Payload CMS (id `why`) VERBATIM `[L:#why]`
H2 + sub 「我們比較過 WordPress、Strapi、Sanity，最後選 Payload。原因很實際。」 + 6 cards (開源、免授權費／跟網站是同一套程式／中文介面，員工好上手／草稿、預覽、版本紀錄／內建 API，好串接／資料在您自己的資料庫).

### 一個後台，串起所有工具 (id `connect`) VERBATIM `[L:#connect]`
Diagram nodes 網站／LINE 官方帳號／CRM 客戶管理／AI 曝光引擎／POS／ERP／網站表單 → Payload 後台. Link → `/new/system-integration/`.

### Payload 安全嗎？ (id `security`) VERBATIM `[L:#security]`
6 points + the 「老實說，沒有任何系統能保證百分之百安全…」 paragraph + the lockout demo labeled （示範）.

### 還有哪些選擇？ (id `options`) VERBATIM `[L:#options]`
Both tables (CMS: Payload, WordPress, Strapi, Sanity; CRM: HubSpot, Zoho, 漸強 CRESCLAB, Omnichat) + note 「費用與方案以各家官網為準（2026 年 11 月整理）。CRM 的訂閱費由您直接付給廠商，我們不從中加價，只收導入與串接費用。」 On mobile, tables may collapse to cards; text unchanged.

### 服務方式 (process, id `process`)
- H2: 從想法到上線，讓每一步更清楚。 `[S§4 S07]` → 5 steps VERBATIM from S07. (Live /crm/ has no process section; reuse the site-wide one.)

### 常見問題 (id `faq`, 5 items) VERBATIM `[L:#faq]`
CMS 和 CRM 有什麼不同？／Payload CMS 安全嗎？／不會寫程式的員工也能用嗎？／舊網站的資料可以搬過來嗎？／費用怎麼算？

### CTA (bottom)
- H3: 想讓員工自己更新網站，或把客戶資料集中管理？ `[L:#cta 「想讓員工自己更新網站嗎？」 + spec scope]`
- Text: 先聊您現在的網站和後台，確認範圍、時程與費用後再開始，依專案報價。 `[L:#cta VERBATIM]`
- Buttons: 討論您的後台需求 → `CONTACT` · 預約 10 分鐘免費諮詢 → Calendly
- Related: 網站設計與數位平台 `/new/website/`・客製化軟體開發 `/new/software/`・系統整合與流程自動化 `/new/system-integration/`・AI 應用與智慧客服 `/new/ai-solutions/`

---

## en

**Title tag** (keep live): Website CMS and CRM setup with Payload CMS | Ship to Live
**Meta description** (keep live): Ship to Live builds website admin panels on the open-source Payload CMS so your team updates banners, news, products, store locations and SEO themselves, with drafts, version history and per-field permissions. We also help you pick and connect a CRM (HubSpot, Zoho, Crescendo Lab, Omnichat). Quoted per project.

- **H1:** Business Systems & CRM `[S§3]` · Value line: Connect customer, sales, content and operational information to streamline business management. `[S§4 card 3 en]`
- Intro: Update your own website. No developer ticket needed. We build website admin panels and customer management (CRM) on the open-source Payload CMS, and members, inquiry forms and customer records sit in the same admin. `[L:/en/crm/ hero]`
- CTAs: Talk about your admin panel → `CONTACT` · Book a free 10-minute call → Calendly. Hero mock caption VERBATIM "Demo: edit in the admin, press Publish, the site updates (sample data)".
- **What we do** VERBATIM (6) `[L:/en/crm/#items]`.
- **Operations dashboards and member systems** `[NEW heading]`: Beyond the website admin, we build internal management systems: membership, customer records, booking and service management, designed around how you operate. `[L:/en/software/#items]` Examples: Tadapop Mission Control (Internal system) · AI Visibility Engine client dashboard (Our product; sample data shown) · Online contract signing (Internal system; sample data shown). `[L:/en/software/#work]`
- **When it fits** `[NEW]`: Every banner or news update needs a developer. / Customer details are spread across LINE, email and the store. / You want off an old admin, but there's too much data to move by hand. / Staff share one login and nobody knows who changed what.
- **Why we picked Payload CMS**, **One admin, connected to everything**, **Is Payload secure?**, **Other options** (both tables + note): VERBATIM from `/en/crm/`.
- **Process**: S07 English VERBATIM.
- **FAQ** VERBATIM (5) `[L:/en/crm/#faq]`.
- **CTA**: Want your team to update the site, or your customer data in one place? / Let's talk about your current site and admin. We agree on scope, timeline and cost first, and quote per project. `[L:/en/crm/#cta adapted]` → `CONTACT`.

---

## Open questions for Yufan
1. Is there any client CMS/CRM project we can show (one line + screenshot)? Today the page uses only our own systems as examples.
2. The CRM options table is dated 2026 年 11 月. Recheck prices before cutover, or keep the date as is?
3. The spec puts 「營運管理後台」 under this service. The deck uses our internal systems as proof. OK to present them here and on the software page both?
