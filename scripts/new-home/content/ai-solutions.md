# Copy deck: AI 應用與智慧客服 (service 5, new overview)

Preview paths: zh `/new/ai-solutions/` · en `/en/new/ai-solutions/`
Spec: §3 (LINE / Facebook / Instagram AI go under service 5; existing pages stay), §4 S03 card 5, §5 row 「AI 應用與智慧客服」 (overview, keep each platform's features, fees and open status; link out to the live pages).

Source tags: `[L:/line-ai/#x]` = https://www.shiptolive.com/line-ai/ (= `scripts/v2/bodies/zh/line-ai.html`), `[L:/facebook-ai/]` (`bodies/zh/facebook-ai.html`), `[L:/instagram-ai/]` (`bodies/zh/instagram-ai.html`), `[L:/software/]` (`bodies/zh/software.html`), en = `/en/...` + `bodies/en/...`. `[S§x]` spec. `[NEW]` new connective copy, no facts.

Rules for this page: overview only. Prices and status exactly as the platform pages show them; every plan detail links out to the live page. Never 「免費試用」 for LINE AI (live wording is 「免費示範」). Chat visuals are HTML mocks labeled 示意畫面, like the live pages.

---

## zh-TW

**Title tag:** AI 應用與智慧客服：LINE、Facebook、Instagram AI 客服｜夏裕科技 `[NEW]`
**Meta description:** 夏裕科技把 AI 導入客戶服務與日常工作流程：LINE 官方帳號、Facebook 粉專與 Instagram 的 AI 24 小時客服，依您提供的 Q&A 回答客人，報價、客訴與沒把握的問題轉給真人。也能把 AI 接進文件整理與資料比對。 `[facts: L:/line-ai/ hero, L:/facebook-ai/ hero, L:/software/#process note]`

### Hero
- Eyebrow: AI Solutions & Intelligent Support `[S§3 en name, low-level subtitle per §2.2]`
- **H1:** AI 應用與智慧客服 `[S§3]`
- Value line: 將 AI 技術導入企業日常營運、客戶服務及資料處理。 `[S§4 card 5]`
- Intro: 客人在 LINE、Facebook、Instagram 問的，多半是同幾件事。AI 依您提供的 Q&A 幾秒內回答；報價、客訴和它沒把握的問題，交回您手上。 `[L:/line-ai/#problem H2 + L:/line-ai/ hero]`
- Primary CTA: 加我們的 LINE，親自問問看 → `https://line.me/R/ti/p/@shiptolive` `[L:/line-ai/ hero]`
- Secondary CTA: 看三種 AI 客服 → `#channels` `[NEW]`
- Visual: HTML chat mock reused from `/line-ai/` hero (範例烘焙坊). Caption VERBATIM: 示意畫面：範例烘焙坊的 LINE 官方帳號（範例對話）

### 三種 AI 客服 (capabilities, id `channels`, 3 equal cards)
1. **LINE 官方帳號＋AI 24 小時客服**
   給店家、診所、補習班、事務所和 B2B 業者。我們幫您開好 LINE 官方帳號，AI 照您自己的問答回答客人。 `[L:/line-ai/ hero]`
   Price line: 月費 NT$1,190 起（未稅）・按月計費・隨時可以取消・線上就能訂閱 `[L:/line-ai/ hero + #pricing intro; REVIEW: subscription is open, x-line-sub.js status API returns true]`
   CTA: 了解 LINE AI 客服 → `/line-ai/`
2. **Facebook 粉專＋AI 24 小時客服**
   客人半夜私訊粉專，AI 照您給的答案先回覆。 `[L:/facebook-ai/ hero]`
   Price + status: 月費 NT$790（未稅）・目前開放預約，預約不收費 `[L:/facebook-ai/ hero]`
   Small link: 看價格與條件 → `/facebook-ai/#pricing` (covers the NT$3,000 首次設定 that applies after the year-end offer) `[REVIEW]`
   CTA: 了解 Facebook AI 客服 → `/facebook-ai/`
3. **Instagram＋AI 24 小時客服**
   客人半夜傳 IG 私訊，AI 照您給的答案先回覆。Instagram 和 Facebook 粉專是同一個方案，Instagram 不另外收費。 `[L:/instagram-ai/ hero]`
   Status: 目前開放預約，預約不收費 `[L:/instagram-ai/ hero]`
   CTA: 了解 Instagram AI 客服 → `/instagram-ai/`
- Shared line under the cards: 同一份 Q&A，LINE、Facebook 和 Instagram 的回答一起更新。 `[L:/instagram-ai/ 示意圖 caption 「Q&A 改一次，LINE、Facebook 和 Instagram 的回答一起更新」]`
- No year-end NT$699 line on this page (REVIEW must-fix 1, FACTS C5). The live LINE/FB/IG pages carry the offer with their own countdown.

### AI 工作流程 (4th capability, id `workflows`)
- H2: AI 也能接進您的工作流程 `[NEW]`
- Text: 將 AI 技術導入文件處理、資料整理及日常工作流程，例如文件整理、客服回覆、資料比對。 `[L:/software/#items 「AI 流程自動化」 + L:/software/#process note]`
- Sub-point: AI 客服可以查您的資料回答客人：Google 試算表即時資料（庫存、價格、名額）已含在輕量以上方案；串接網店、POS 或預約系統是加購，只做唯讀查詢，不碰客人資料，也不自己下單或收款。 `[L:/line-ai/#addon + plan cards]`
- CTA: 討論 AI 流程自動化 → `/new/system-integration/` `[NEW link]`

### AI 會做什麼？不會做什麼？ (id `safety`)
- H2: AI 會做什麼？不會做什麼？ `[L:/line-ai/#safety]`
- Sub: AI 負責把常見問題答好，需要判斷的事交給您。您隨時可以接手。 `[L:/line-ai/#safety]`
- 會做 (4): 幾秒內回答常見問題，半夜和假日也一樣。／用客人使用的語言回答。／只根據您提供、可以公開的資訊回答。／遇到報價、客訴，或客人說要找真人，通知負責人並寄 Email（附對話內容）給您。 `[L:/line-ai/#safety, item 4 shortened]`
- 不會做 (3): 不會向客人索取密碼、信用卡號或身分證字號。／不會承諾您資料裡沒有的事，例如價格、折扣或交期。／沒把握的問題不自己猜，交給您處理。 `[L:/line-ai/#safety]`

### 適用情境 (id `fit`)
- H2: 適合哪些企業？ `[NEW]`
- 店家、餐廳與工作室：營業時間、價格、怎麼預約，每天重複的問題。 `[L:/line-ai/#problem + L:/facebook-ai/ hero]`
- 診所與事務所：LINE 內建 AI 聊天機器人可能無法使用的業別，我們的方案可以用；需要專業判斷的問題轉給您。 `[L:/line-ai/#faq 「診所或事務所可以用…」]`
- 補習班與長照機構：家長、家屬晚上傳來的固定問題先由 AI 回覆，敏感問題交給專人。 `[L:/ai-search/ hub: line-ai/tutoring + long-term-care summaries]`
- B2B 業者：問題多、要持續補強 Q&A。 `[L:/line-ai/#pricing 標準 plan audience]`

### 實際運作 (work example, id `demo`)
- H2: 我們自己的 LINE，就是這樣運作 `[L:/line-ai/#demo]`
- Text: 夏裕科技的 LINE 官方帳號用的就是這套設定。傳一則訊息過來，AI 幾秒內回覆；問到報價、合約或付款，或直接說想找真人，負責人會收到通知並親自回覆。 `[L:/line-ai/#demo, condensed]`
- Buttons: 加我們的 LINE，親自問問看 → LINE link · 用您自己的 Q&A 試試看：免費示範 → `/line-ai/demo/` `[L:/line-ai/#demo]`
- Visual: HTML mock of the 轉真人 Email from `/line-ai/#demo`, caption VERBATIM 「示意畫面：轉真人時，負責人收到的 Email（範例對話）」

### 怎麼導入 (process, id `process`)
- H2: 怎麼導入：四個步驟上線 `[L:/line-ai/#process]`
1. 開好帳號：幫您申請並設定帳號；已經有帳號，就直接接上。
2. 您提供 Q&A，我們整理 AI 知識庫：客人最常問的約 10 題就夠。
3. 一起用真實問題測試：答案您確認了才上線。
4. 上線，每月補強：看真實對話，把答不好的問題補進 Q&A。
`[L:/line-ai/#process, each step trimmed to one line, same facts. Facebook/Instagram add Meta review before go-live, see FAQ 4]`

### 常見問題 (id `faq`, 5 items, answers from live)
1. **需要自己有 LINE 官方帳號嗎？**
   不需要。還沒有的話，我們幫您申請並設定好；已經有 LINE 官方帳號，就直接接上，不用重新開一個。 `[L:/line-ai/#faq VERBATIM]`
2. **AI 會不會亂回答？**
   AI 只根據您提供、可以公開的資料回答；資料之間說法不同時，以您確認過的 Q&A 為準。資料裡沒有的事不承諾，沒把握的問題轉給您。上線後我們看真實對話，把答不好的問題補進 Q&A。 `[L:/line-ai/#faq 「AI 會不會亂回答？」 shortened]`
3. **LINE AI 客服多少錢？**
   月費 NT$1,190 起（未稅），按月計費、隨時可以取消。入門 NT$1,190／月，免設定費；輕量 NT$2,490／月，首次設定 NT$9,900；標準 NT$4,900／月，首次設定 NT$19,900；企業 NT$9,900／月起。 [看方案與價格](/line-ai/#pricing) `[L:/line-ai/#faq 「LINE AI 客服多少錢？」, promo sentence removed]`
4. **Facebook 和 Instagram 怎麼收費？什麼時候能用？**
   Facebook 和 Instagram 是同一個方案，Instagram 不另外收費：月費 NT$790（未稅），含每月 300 位不同的客人。目前開放預約，預約不收費；Meta 審核通過後依預約順序開通，開通後的下個月 1 日才開始計費。 `[L:/instagram-ai/#faq + L:/facebook-ai/ hero]`
5. **客人想找真人怎麼辦？我還能自己回覆嗎？**
   客人說想找真人，或問到報價、合約、付款、客訴，AI 會告訴客人負責人已收到通知，同時寄一封附上對話內容的 Email 給您。您隨時都可以自己回覆。 `[L:/line-ai/#faq, last sentence trimmed]`

### CTA (bottom)
- H3: 想讓客人半夜傳訊息，也有正確回答？ `[L:/line-ai/#cta, 「LINE」 generalized]`
- Text: 告訴我們您的客人最常問什麼，1–2 個工作天內回覆。 `[L:/line-ai/#cta]`
- Buttons: 看 LINE AI 方案 → `/line-ai/#pricing` · 預約 10 分鐘免費諮詢 → `https://calendly.com/yufansapp/20min` · 討論 AI 專案 → `CONTACT` (project-contact target the UI team builds; today `/#contact`)

---

## en

**Title tag:** AI Solutions & Intelligent Support: LINE, Facebook and Instagram AI | Ship to Live `[NEW]`
**Meta description:** AI for customer service and everyday workflows. AI assistants for your LINE Official Account, Facebook Page and Instagram answer customers from your own Q&A and hand quotes, complaints and anything unsure to a person. `[facts: en platform pages]`

### Hero
- **H1:** AI Solutions & Intelligent Support `[S§3]`
- Value line: Bring AI into daily operations, customer support and data processing. `[S§4 card 5 en]`
- Intro: Customers on LINE, Facebook and Instagram mostly ask the same few things. The AI answers in seconds from the Q&A you give it. Quotes, complaints and anything it is unsure about come back to you. `[L:/en/line-ai/ hero]`
- CTAs: Add us on LINE and try it → LINE link `[L:/en/line-ai/]` · See the three channels → `#channels`
- Visual caption: Illustration: Sample Bakery's LINE Official Account (sample chat) `[mirror zh caption; check en mock label on /en/line-ai/]`

### Three channels
1. **LINE Official Account + 24/7 AI customer service**: For shops, clinics, tutoring centers, professional firms and B2B companies. We set up your LINE Official Account, and the AI answers customers from your own Q&A. Price: From US$39 a month · billed monthly · cancel any time. In Taiwan dollars, plans start at NT$1,190 a month before tax. → `/en/line-ai/` `[L:/en/line-ai/ hero]`
2. **Facebook Page + 24/7 AI customer service**: A customer messages your Page at midnight. The AI answers from the answers you gave it. NT$790 per month (about US$25). Taking reservations now; reserving costs nothing. Small link: See price and terms → `/en/facebook-ai/#pricing`. → `/en/facebook-ai/` `[L:/en/facebook-ai/]`
3. **Instagram + 24/7 AI customer service**: Instagram and your Facebook Page are one plan, and Instagram costs nothing extra. Taking reservations now. → `/en/instagram-ai/` `[L:/en/instagram-ai/]`
- Shared line: One Q&A updates the answers on LINE, Facebook and Instagram. `[mirror of zh caption]`
- No year-end NT$699 line (same as zh).

### AI in your workflows
- H2: AI inside your workflow, too `[NEW]`
- Text: We bring AI into document handling, data cleanup and everyday workflows: document handling, customer replies, data matching. `[L:/en/software/#items + #process note]`
- Sub-point: The LINE AI can read live data from a Google Sheet (stock, prices, open spots) on Light plans and up. Read-only lookups in an online shop, POS or booking system are an add-on; the AI never touches customer data, places orders or takes payment. `[L:/en/line-ai/ add-on]`
- CTA: Talk about AI automation → `/en/new/system-integration/`

### What the AI does and doesn't do, Who it fits, How it works, FAQ
Mirror the zh sections using the live English text of `/en/line-ai/` (#safety, #demo, #process, #faq) and `/en/instagram-ai/` FAQ for the Facebook/Instagram pricing answer. Price FAQ answer in English: "Starter is US$39 a month with no setup fee; Light (US$79 a month) and Standard (US$159 a month) add a one-time setup fee of US$299 and US$599; Enterprise starts at US$319 a month. Paid in Taiwan dollars, plans start at NT$1,190 a month before tax." `[L:/en/line-ai/ VERBATIM sentences]`

### CTA
- H3: Want customers who message at midnight to get the right answer? `[NEW, mirrors zh]`
- Buttons: See LINE AI plans → `/en/line-ai/#pricing` · Book a free 10-minute call → Calendly · Discuss an AI project → `/en/#contact`

---

## Open questions for Yufan
1. (Resolved by content manager: 「即將開放」 is only the no-JS fallback; online subscription is open, so the card says 線上就能訂閱.)
2. (Resolved: no NT$699 line on the overview.)
3. Is there any AI workflow project (beyond LINE/FB/IG and our own tools) we can name as an example? None is public now, so the workflow block has no case.
4. Facebook/Instagram regular setup fee is NT$3,000 (waived in the promo). The overview leaves it out and links to the page. OK?
