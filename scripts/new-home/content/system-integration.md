# Copy deck: 系統整合與流程自動化 (service 4, new page)

Preview paths: zh `/new/system-integration/` · en `/en/new/system-integration/`
Spec: §4 S03 card 4, §5 row 系統整合與流程自動化 (API, data exchange, workflows and only CONFIRMED integration capabilities; a simple diagram from many systems to one result).

Source tags: `[L:/software/#x]` = https://www.shiptolive.com/software/ (= `scripts/v2/bodies/zh/software.html`), `[L:/crm/#x]` (`bodies/zh/crm.html`), `[L:/line-ai/#addon]` (`bodies/zh/line-ai.html`), `[L:/ai-visibility-engine/]`, `[L:/seo-aeo-geo/#start]`, `[L:/` home `#about]` (`bodies/zh/home.html`), `[S§x]` spec, `[NEW]` no-fact copy. en = `/en/...`.

Confirmed capabilities used here (all on the live site): connect existing software, databases and APIs (`/software/`); data migration (`/software/#process`, `/crm/#items`); website forms, LINE OA, CRM and the AI Visibility Engine connected (`/crm/#items`, `#connect`); Payload API to LINE, CRM, ERP (`/crm/#why`); AI read-only lookups into Shopline, Shopify, 91APP, WooCommerce, iCHEF, Google Calendar, Google Sheets (`/line-ai/#addon`); AI workflow automation for documents and data (`/software/#items`); contract system that emails the signed contract (`/software/#work`). Nothing else is claimed. No ERP vendor names beyond what the live page says.

`CONTACT` note: every `/#contact` / `/en/#contact` in this deck means the project-contact target the UI team builds (REVIEW home must-fix 1). Today it is the old home's form; at cutover it must be the new home's `#contact` section or `/new/contact/`.

---

## zh-TW

**Title tag:** 系統整合與流程自動化：API 串接、資料整合、工作流程｜夏裕科技 `[NEW]`
**Meta description:** 夏裕科技串接現有軟體、資料庫及 API，讓不同系統之間可以交換資料；也協助資料轉移、網站表單與 LINE、CRM 串接，以及 AI 流程自動化，減少重複作業與人工處理。依專案報價。 `[facts: L:/software/#items, L:/crm/#items]`

### Hero
- Eyebrow: System Integration & Automation `[S§3]`
- **H1:** 系統整合與流程自動化 `[S§3]`
- Value line: 串接不同系統與資料來源，減少重複作業及人工處理流程。 `[S§4 card 4]`
- Intro: 資料不用手動搬，同一件事不用在三個系統各打一次。我們把您現有的工具接起來，能沿用的就不重做。 `[L:/crm/#items 「資料不用手動搬」 + L:/software/#features 「能沿用的就不重做」]`
- Primary CTA: 討論您的整合需求 → `/#contact` `[NEW label]`
- Secondary CTA: 預約 10 分鐘免費諮詢 → `https://calendly.com/yufansapp/20min`
- Visual: HTML diagram (see 「整合示意」 below), or `/assets/v2/img/cap-integrate.svg` if the UI team prefers the existing abstract visual. No fake product screenshot.

### 服務項目 (capabilities, 5 cards, id `items`)
1. **API 與系統串接**
   串接現有軟體、資料庫及 API，讓不同系統之間可以交換資料。 `[L:/software/#items 「系統整合」 VERBATIM]`
2. **資料整合與轉移**
   把舊系統的資料整批轉進新系統，文章、圖片、商品和門市資料都能搬，不用一筆一筆重打。 `[L:/software/#process 「把舊資料轉進新系統」 + L:/crm/#items 「舊網站資料搬家」]`
3. **網站、LINE 與 CRM 串接**
   網站表單、LINE 官方帳號、CRM 與夏裕 AI 曝光引擎互相串接，資料不用手動搬。內容改一次，網站、LINE、CRM 都同步。 `[L:/crm/#items 「系統串接」 + #connect]`
4. **讓 AI 查您的系統**
   客人問「這款還有貨嗎？」「週六還有空位嗎？」，AI 直接查您的系統回答。可串接 Google 試算表，以及 Shopline、Shopify、91APP、WooCommerce、iCHEF、Google 日曆等網店、POS 或預約系統；只做唯讀查詢，不碰客人資料，也不自己下單或收款。 `[L:/line-ai/#addon]`
5. **AI 流程自動化**
   將 AI 技術導入文件處理、資料整理及日常工作流程，例如文件整理、客服回覆、資料比對。 `[L:/software/#items + #process note]`

### 整合示意 (diagram, id `diagram`)
- H2: 多個系統，一個後台 `[NEW]`
- Left (sources): 網站表單・LINE 官方帳號・CRM 客戶管理・POS／ERP・網站 `[L:/crm/#connect nodes]`
- Middle: 後台／API `[L:/crm/#connect 「Payload 後台」, generalized]`
- Right (results): 資料同步，不用複製貼上・客人問題由 AI 即時回答・負責人收到 Email 通知 `[L:/crm/#connect sub + L:/line-ai/#safety]`
- Caption: 示意圖：實際串接項目依您的系統與需求規劃。 `[NEW, sets expectation, no claim]`

### 適用情境 (id `fit`)
- H2: 這些狀況，適合先從整合開始 `[NEW]`
- 同一筆客戶資料，要在網站、LINE 和 Excel 各打一次。 `[NEW scenario; matches L:/crm/#items capability]`
- 換新系統，舊資料不知道怎麼搬。 `[matches L:/software/#process]`
- 客人常問庫存、名額、空位，員工每次都要去查。 `[L:/line-ai/#addon]`
- 現有工具其實夠用，只是彼此沒接起來。 `[L:/software/#features 「現有工具能解決的問題，就不必全部重新開發」]`

### 實際運作中的系統 (work examples, id `work`) (REVIEW: no overclaim, each card says what is connected)
- H2: 我們自己的系統，也是這樣串起來的 `[REVIEW wording]`
1. **LINE AI 客服** · 自有產品
   LINE 官方帳號接上 AI，AI 依 Q&A 與 Google 試算表即時資料回答客人；問到報價、合約或付款，系統通知負責人，並寄出附上對話內容的 Email。 `[L:/line-ai/#demo, #safety, plan cards]` → `/new/ai-solutions/`
2. **夏裕 AI 曝光引擎成效後台** · 自有產品
   Google 造訪、預約點擊、AI 提及，一頁看完。 `[L:/ai-visibility-engine/ hero bullet 「專屬後台」]`
   Image `/assets/v2/img/work/eng2-desktop.webp`, caption 畫面為示意資料
3. **線上合約簽署系統** · 內部系統
   線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約。 `[L:/software/#work]` 我們的 AI SEO 合作流程也用它：合約在線上簽署，雙方簽完後，系統會把完整合約 Email 寄給您。 `[L:/seo-aeo-geo/#start step 4]`
   Image `/assets/v2/img/work/con-desktop.webp`, caption 畫面為示意資料
(Tadapop 營運後台 dropped here: no stated integration on the live site.)

### 服務方式 (process, id `process`)
- H2: 怎麼做：先盤點，再串接 `[NEW]`
1. 需求訪談與流程盤點：了解目前怎麼做事、哪裡重複或容易出錯，盤點現有的工具與資料。 `[L:/software/#process VERBATIM]`
2. 功能規格與報價：整理功能範圍與優先順序，確認時程與費用後再開始，依專案報價。 `[L:/software/#process]`
3. 分階段開發：每個階段都提供可以試用的版本，您邊用邊回饋，方向隨時可以調整。 `[L:/software/#process]`
4. 測試、資料轉移與上線：完整測試，把舊資料轉進新系統，確認無誤後正式上線。 `[L:/software/#process]`
5. 維護與擴充：依需求持續維護、升級，或在既有系統上加新功能。 `[L:/software/#process]`

### 常見問題 (id `faq`, 4 items)
1. **可以串接我們現在用的系統嗎？**
   多數情況可以。我們串接現有軟體、資料庫及 API，讓不同系統之間可以交換資料；先盤點您現有的工具與資料，再確認做法。 `[L:/software/#items + #process; 「多數情況」 hedges, no guarantee]`
2. **舊系統的資料可以搬過來嗎？**
   可以。我們完整測試後，把舊資料轉進新系統，確認無誤再正式上線。 `[L:/software/#process]`
3. **整合會動到客人的個資嗎？**
   AI 查詢您的系統時只做唯讀查詢、只讀需要的欄位，不碰客人資料。其他整合的權限與範圍，規劃時和您一起確認。 `[L:/line-ai/#addon; 2nd sentence NEW, process statement only]`
4. **費用怎麼算？**
   依專案報價。先把需求談清楚，確認功能範圍、時程與費用後再開始。LINE AI 客服的系統串接有公開價格，請看 [LINE AI 客服方案](/line-ai/#pricing)。 `[L:/software/#faq + L:/line-ai/#addon]`

### CTA (bottom)
- H3: 有想串起來的系統嗎？ `[NEW, mirrors L:/software/#cta 「有想建立或改善的系統嗎？」]`
- Text: 先聊需求，確認功能範圍、時程與費用後再開始，依專案報價。 `[L:/software/#cta VERBATIM]`
- Buttons: 討論您的整合需求 → `/#contact` · 預約 10 分鐘免費諮詢 → Calendly
- Related: 客製化軟體開發 `/new/software/`・企業系統與 CRM `/new/crm/`・AI 應用與智慧客服 `/new/ai-solutions/`

---

## en

**Title tag:** System Integration & Automation: APIs, Data, Workflows | Ship to Live `[NEW]`
**Meta description:** We connect your existing software, databases and APIs so systems can share data, move data from old systems, link website forms, LINE and your CRM, and bring AI into everyday workflows. Quoted per project. `[facts: L:/en/software/, L:/en/crm/]`

- **H1:** System Integration & Automation · Value line: Connect systems and data sources to reduce repetitive tasks and manual workflows. `[S§4 card 4 en]`
- Intro: Stop moving data by hand and typing the same thing into three systems. We connect the tools you already have, and don't rebuild what can be reused. `[L:/en/crm/ "No copying data by hand" + L:/en/software/ "nothing rebuilt that can be reused"]`
- CTAs: Discuss your integration → `/en/#contact` · Book a free 10-minute call → Calendly

**What we do**
1. APIs and system integration: Connect your existing software, databases and APIs so different systems can share data. `[L:/en/software/#items VERBATIM]`
2. Data integration and migration: Move your existing data into the new system in bulk (posts, images, products and stores too). Nobody retypes anything. `[L:/en/software/#process + L:/en/crm/#items]`
3. Website, LINE and CRM connections: Website forms, LINE Official Account, your CRM and the AI Visibility Engine talk to each other. Change content once and the site, LINE and your CRM stay in sync. `[L:/en/crm/#items + #connect]`
4. Let AI look things up in your systems: Customers ask "Is this in stock?" or "Any spots left on Saturday?" and the AI checks your system. Google Sheets, plus online shop, POS and booking systems such as Shopline, Shopify, 91APP, WooCommerce, iCHEF and Google Calendar. Read-only: it never touches customer data, places orders or takes payment. `[L:/line-ai/#addon facts; check en wording on /en/line-ai/]`
5. AI workflow automation: Bring AI into document handling, data cleanup and everyday workflows. `[L:/en/software/#items VERBATIM]`

**Diagram**: Many systems, one back end. Nodes: Web forms · LINE OA · CRM · POS / ERP · Website → Admin / API → Data in sync, no copy and paste · Customer questions answered by AI · Owner notified by email. Caption: Illustration only. The actual connections depend on your systems and needs.

**When it fits**: The same customer record typed into the website, LINE and a spreadsheet. / A new system, and no clear way to move the old data. / Customers keep asking about stock or open spots, and staff look it up every time. / The tools you have are fine, they just don't talk to each other.

**Our own systems, connected the same way** (H2): LINE AI customer service (Our product; LINE Official Account + AI answering from your Q&A and live Google Sheet data; quotes, contracts or payments notify the owner by email with the chat attached) · AI Visibility Engine dashboard (Our product; Google visits, booking clicks and AI mentions on one page) · Online contract signing (Internal system; the full contract is emailed once both sides sign; our own AI SEO contracts use it). Captions as zh. No Tadapop Mission Control here.

**How we work**: the 5 steps VERBATIM from `/en/software/#process`.

**FAQ**: 1. Can you connect the systems we use now? In most cases, yes. We connect existing software, databases and APIs so systems can share data. We look at your current tools and data first, then confirm the approach. 2. Can you move our data from the old system? Yes. After full testing, we move your existing data into the new system and go live once it checks out. 3. Will integration touch customer data? When the AI looks things up in your system it only reads, only the fields it needs, and never touches customer data. For other integrations we agree on access and scope with you during planning. 4. How is it priced? Quoted per project, after we agree on scope, timeline and cost. LINE AI system lookups have published prices on the [LINE AI page](/en/line-ai/#pricing).

**CTA**: Have systems you want connected? / Let's talk through what you need. We agree on scope, timeline and cost first, and quote per project. `[L:/en/software/#cta]` / Discuss your integration → `/en/#contact`

---

## Open questions for Yufan
1. Are there client integration projects we can name (even one line)? Today the page only shows our own systems (heading says so), because no client integration is public on the live site.
2. ERP: the live CRM page says Payload 「LINE 官方帳號、CRM、ERP…都能直接串」. Is there a specific ERP you have actually connected? If not, the page keeps ERP only in the diagram, no vendor names.
3. Zapier / Make / n8n style automation, webhooks, Google Workspace: do you offer any of these? Not claimed until you confirm.
