# Copy deck: 夏裕 AI 曝光引擎 product page

Preview paths: zh `/new/ai-visibility-engine/` · en `/en/new/ai-visibility-engine/`
Spec: §6 (product marketing page, standalone conversion). Order below follows §6 steps 1-9.

Source tags used in this deck:
- `[L:/ai-visibility-engine/#x]` = live https://www.shiptolive.com/ai-visibility-engine/ (same text in `scripts/v2/bodies/zh/engine.html`; en = `/en/ai-visibility-engine/` + `bodies/en/engine.html`)
- `[L:/seo-aeo-geo/#x]` = live https://www.shiptolive.com/seo-aeo-geo/ (`bodies/zh/seo-aeo-geo.html`)
- `[L:/new/]` = live preview home https://www.shiptolive.com/new/
- `[S§6]` = spec 定稿 or required wording
- `[NEW]` = new connective copy. No facts, numbers or promises in it.
- `VERBATIM` = copy the live block as is, markup included. Do not retype.

`CONTACT` = the project-contact target the UI team builds (today `/#contact` on the old home; REVIEW home must-fix 1: at cutover this must be the new home's `#contact` form section or `/new/contact/`). Every `/#contact` in this deck means `CONTACT`.

Hard keeps on this page: the `#check` form (id, fields, endpoint, success/error messages, privacy notice) VERBATIM from the live page; the FAQ VERBATIM; the one price line exactly as live. No new price, no plan table here (plans live on the AI SEO page).

---

## zh-TW

**Title tag** (keep live, it is an SEO asset)
夏裕 AI 曝光引擎｜您的客戶正在問 AI，AI 推薦的是誰？ `[L:/ai-visibility-engine/ <title>]`

**Meta description** (keep live)
夏裕科技自主研發的 AI 搜尋分析與網站優化管理系統。檢測 ChatGPT、Gemini 等 AI 是否提到您的品牌、推薦了哪些同業，並整理網站優先改善項目。免費申請 AI 曝光檢測。 `[L:/ai-visibility-engine/ meta]`

### 1. Hero
- Eyebrow: 自主研發旗艦產品 `[L:/new/ #ai-engine]`
- **H1:** 當客戶開始問 AI，您的品牌會被推薦嗎？ `[S§6.1]`
- Value line / sub: 透過夏裕科技自主研發的 AI 曝光引擎，了解您的品牌是否出現在 AI 搜尋結果中、競爭同業的曝光情況，以及值得優先改善的網站內容。 `[S§6.1]`
- Small line under buttons: 免費檢測，1–2 個工作天內回覆。不用先簽約。 `[L:/ai-visibility-engine/ hero + #check: 「1–2 個工作天內回覆」「檢測不收費，也不用先簽約」]`
- Primary CTA: 免費 AI 曝光檢測 → `#check` `[S§6.1]`
- Secondary CTA: 了解檢測流程 → `#process` `[S§6.1]`
- Visual: `/assets/v2/img/work/eng2-desktop.webp` (real engine dashboard, sample company). Caption: 畫面為示意資料，以「範例公司」呈現 `[L:/new/ #ai-engine caption]`

### 2. 企業痛點 (3 short cards, id `pain`)
- H2: 客戶問 AI 找廠商時，您知道 AI 怎麼回答嗎？ `[NEW]`
- Card 1 title: 品牌有沒有被提到？
  Text: 客戶問 ChatGPT、Gemini 推薦哪家，AI 通常只列出少數幾家。 `[L:/seo-aeo-geo/ hero: 「AI 通常只列出少數幾家」]`
- Card 2 title: 同業是不是比較常出現？
  Text: 看 AI 推薦了哪些同業、引用了哪些網站。 `[L:/ai-visibility-engine/ hero bullet 「看見同業」]`
- Card 3 title: 網站該從哪裡改？
  Text: 每一項建議都附依據，您同意後才上線。 `[L:/ai-visibility-engine/ hero bullet 「知道先改什麼」]`

### 3. 四個核心功能 (id `features`)
- H2: 夏裕 AI 曝光引擎能做什麼 `[NEW]`
- Sub: 系統自動執行，我們的團隊把關。 `[L:/seo-aeo-geo/#engine]`
1. **AI 品牌曝光檢測**
   每月用客戶會問的問題，詢問 ChatGPT、Gemini、Claude、Perplexity，記錄哪些回答提到您。 `[L:/ai-visibility-engine/ hero bullet 「每月檢測」 + FAQ 「夏裕 AI 曝光引擎是什麼？」]`
2. **競爭同業分析**
   比較同業在 AI 搜尋結果中的曝光情況，看出差距在哪裡。 `[L:/ai-visibility-engine/#features 「競爭同業比較」]`
3. **網站優化建議**
   整理網站優先改善項目，每一項建議都附依據。涉及網站內容發布的修改，先交由您確認，您同意才上線。 `[L:/ai-visibility-engine/ hero bullet + #features 「內容審核」]`
4. **成效後台與持續追蹤**
   專屬後台：Google 造訪、預約點擊、AI 提及，一頁看完。每次檢測結果、改善進度與網站更新都留下紀錄，可以和開始時比較。 `[L:/ai-visibility-engine/ hero bullet 「專屬後台」 + #features 「歷史紀錄」]`

### 4. 檢測流程 (id `process`) (REVIEW fix: free check first, then the paid loop)
**4a. 免費檢測怎麼做**
- H2: 免費檢測：您提供什麼、收到什麼 `[NEW heading]`
- 您提供：網站網址與主要服務城市；可選填客戶最常問的 3 個問題與最多 3 家競爭同業。 `[L:/ai-visibility-engine/#faq 「免費 AI 曝光檢測要提供什麼？」]`
- 我們做：實際用這些問題詢問 ChatGPT、Gemini 等 AI。 `[L:/ai-visibility-engine/#check]`
- 您收到：1–2 個工作天內回覆檢測報告：AI 是否提到您的品牌、推薦了哪些同業、優先改善項目。 `[L:/ai-visibility-engine/#check box]`
- Note: 這是我們檢測後回覆的報告，不是馬上出結果的線上工具。檢測不收費，也不用先簽約。 `[L:/ai-visibility-engine/#faq + #check]`
- CTA: 申請免費 AI 曝光檢測 → `#check`

**4b. AI SEO 方案怎麼運作**
- H3: AI SEO 方案怎麼運作：監測、分析、建議、審核、追蹤 `[NEW heading; steps from L:/seo-aeo-geo/#engine]`
- Lead line: 免費檢測是一次性的報告；以下每月檢測與追蹤屬於 AI SEO 方案。 `[REVIEW wording; facts: L:/seo-aeo-geo/]`
- Sub: AI 回答每月自動重新檢測一次，Google 搜尋與網站健康每天檢查。AI 檢測每次都問同一組問題，數字才能前後比較。 `[L:/ai-visibility-engine/#faq 「多久檢測一次？」 (shortened, same facts; the 「可加購次數」 detail stays in the FAQ)]`
1. 監測：每天檢查網站健康、Google 排名；每月用客戶會問的問題詢問 AI。 `[L:/seo-aeo-geo/#engine step 1]`
2. 分析：找出 AI 沒提到您的問題、有機會的關鍵字與 AI 說錯的內容。 `[step 2]`
3. 建議：和您設定優化目標，每一項改善建議都附依據。 `[step 3]`
4. 審核：草稿送到您的審閱頁，沒有您同意，不會上線。 `[step 4]`
5. 線上追蹤：同意的內容自動上線，成效報告持續更新。 `[step 5]`
- Note line: 「為什麼不自己問 ChatGPT 就好？」一次對話會受您的名字、所在地和對話紀錄影響。夏裕 AI 曝光引擎每次用全新對話、固定的一組問題，並以中英文提問。 `[L:/seo-aeo-geo/#faq 「為什麼不自己問 ChatGPT 就好？」 (trimmed)]`

### 5. 報告與後台 (id `report`)
- H2: 每次檢測，都看得到和同業的差距 `[NEW]`
- Visual: `/assets/v2/img/work/eng-trend.webp`. Caption VERBATIM: 競爭同業比較：每次檢測，看您在 AI 回答裡的聲量占比和同業的差距（畫面為示意資料） `[L:/ai-visibility-engine/#features]`
- One visual only (REVIEW): `eng-trend.webp`. Do not add the HTML 成效後台 mock here too (two dashboards in a row read like fake results). Do not use `/assets/v2/img/engine-compare.jpg` (shows low mention percentages).

### 6. 服務方案 (id `plans`, short, no table)
- H2: 想每月持續檢測？ `[L:/ai-visibility-engine/#check line]`
- Text: AI SEO 每月 NT$3,900 起（未稅）。 `[L:/seo-aeo-geo/ hero; REVIEW must-fix 2 + FACTS C2: 「6 個月合約」 dropped until Yufan decides. Live engine page says 「6 個月合約每月 NT$3,900 起（未稅）」]`
- Link: 看 AI SEO 方案與價格 → `/new/seo-aeo-geo/#pricing`
- Small print VERBATIM: AI 的回答會變動，沒有人能保證特定平台一定推薦或排名一定提升；我們做的是持續量測、改善，並把變化記錄在後台。交付保證：每月該交的檢測報告、文章與改善項目，如果因為我們的原因沒有在當月交付，當月月費不收。 `[L:/ai-visibility-engine/#check]`

### 7. 免費 AI 曝光檢測 (id `check`) VERBATIM
Copy the whole live `#check` section as is: H2 「免費 AI 曝光檢測：AI 會提到 您的公司 嗎？」, intro paragraph, the 「AI 曝光檢測報告，1–2 個工作天內回覆」 box with 3 bullets, the Calendly + contact line, the form (fields, endpoint, messages, privacy notice). `[L:/ai-visibility-engine/#check]`
Only change: the two links inside it point to `/new/` equivalents where they exist: 「聯絡表單」 → `CONTACT` (see note below); 「看 AI SEO 方案與價格」 → `/new/seo-aeo-geo/#pricing` (if section 6 is used, drop this duplicate line from #check, keep the rest).

### 8. FAQ (id `faq`) VERBATIM
All 7 live questions, same order, same answers, same links. `[L:/ai-visibility-engine/#faq]`
Link updates only: 「AI SEO 服務」 → `/new/seo-aeo-geo/`; 「直接問我們」 → `/#contact`. Article links (`/ai-search/check-ai-visibility/`) stay live URLs.

### 9. 底部轉換
- H2: 想知道 AI 會不會推薦您？ `[L:/new/ #contact-options B]`
- Text: 取得免費 AI 曝光檢測報告，了解品牌目前的曝光狀況及優先改善方向。 `[S§4 S09-B]`
- Primary CTA: 免費 AI 曝光檢測 → `#check`
- Secondary (company site entry, §6.9): 想討論網站、系統或其他科技專案？ 認識夏裕科技 → `/new/` `[NEW]`

---

## en

**Title tag** (keep live): Does ChatGPT Recommend You? AI Visibility | Ship to Live `[L:/en/ai-visibility-engine/]`
**Meta description** (keep live): Checks whether ChatGPT, Gemini and other AI tools recommend your business, who they name instead, and what on your site to fix first. Free check.

### 1. Hero
- Eyebrow: In-house Flagship Product `[L:/en/new/]`
- **H1:** When customers ask AI, will they discover your brand? `[S§4 S02 en, the approved English of the §6 H1]`
- Sub: The Ship to Live AI Visibility Engine is our own system. It shows whether AI search platforms like ChatGPT and Gemini mention your company, which competitors they recommend, and what on your website to improve first. `[L:/en/ai-visibility-engine/ hero, lightly trimmed]`
- Small line: Free. Reply within 1–2 business days. `[L:/en/ai-visibility-engine/#check]`
- Primary CTA: Free AI Visibility Check → `#check`
- Secondary CTA: How the check works → `#process` `[NEW]`
- Visual: `eng2-desktop.webp`. Caption: Sample data for a sample company (Chinese interface) `[L:/en/new/]`

### 2. Pain (3 cards)
- H2: When customers ask AI who to hire, do you know what it says? `[NEW]`
- Is your brand named? / AI usually names only a few businesses. `[L:/en/seo-aeo-geo/ hero]`
- Do competitors show up more? / See who AI recommends and which sites it cites. `[L:/en/ai-visibility-engine/ hero bullet]`
- Where should your website improve? / Every suggestion comes with its evidence, and goes live only after you approve. `[L:/en/ai-visibility-engine/ hero bullet]`

### 3. Four core features
- H2: What the AI Visibility Engine does `[NEW]`
- Sub: It runs on its own; our team checks its work. `[L:/en/seo-aeo-geo/#engine]`
1. **Brand visibility checks**: Every month it asks ChatGPT, Gemini, Claude and Perplexity your customers' questions and records which answers mention you.
2. **Competitor comparison**: See how competitors show up in AI search results and where the gap is. `[L:/en/ai-visibility-engine/#features]`
3. **Website recommendations**: A list of what to improve first, each with its evidence. Any change that publishes content on your site goes to you first and goes live only after you approve it.
4. **Dashboard and ongoing tracking**: Google visits, booking clicks and AI mentions on one page. Every check, improvement and site update is recorded, so you can compare with where you started.

### 4. How the check works (id `process`)
**4a. The free check**
- H2: The free check: what you send, what you get `[NEW]`
- You send: your website and the main city you serve; optionally your customers' 3 most common questions and up to 3 competitors. `[L:/en/ai-visibility-engine/#faq]`
- We ask the AI assistants those questions. You get a report within 1–2 business days: whether AI mentions your brand, which competitors it recommends, and what to improve first. `[L:/en/ai-visibility-engine/#check]`
- Note: It is a check we run and send to you, not an instant online tool. It is free. `[L:/en/ai-visibility-engine/#faq]`
- CTA: Request a free AI visibility check → `#check`

**4b. How ongoing monitoring works**
- H3: How ongoing monitoring works: monitor, analyze, plan, review, measure `[NEW]`
- Lead line: The free check is a one-time report. The monthly checks and tracking below are part of an AI SEO plan. `[REVIEW wording]`
- Sub: AI answers are re-checked once a month; Google search and site health every day. The AI checks use the same set of questions every time, so the numbers are comparable. `[L:/en/ai-visibility-engine/#faq]`
- Steps VERBATIM from `[L:/en/seo-aeo-geo/#engine]`: 1 Monitor / 2 Analyze / 3 Plan / 4 Review / 5 Publish & Measure (with their one-line texts).

### 5. Reports and dashboard
- H2: See the gap with competitors, check by check `[NEW]`
- Visual `eng-trend.webp`, caption VERBATIM: Competitor comparison: your share of AI answers versus competitors, check by check (sample data shown)

### 6. Plans (short)
- The live English engine page shows no price. Keep it that way: one line "Want ongoing monthly checks? See AI SEO & Digital Growth" → `/en/new/seo-aeo-geo/` `[NEW, no price]`
- Small print VERBATIM: AI answers change, and no one can guarantee that a given platform will recommend you or that rankings will rise. We measure, improve, and record every change in your dashboard. `[L:/en/ai-visibility-engine/#check]`

### 7. Free AI visibility check (`#check`) VERBATIM from `/en/ai-visibility-engine/#check` (form included).
### 8. FAQ VERBATIM from `/en/ai-visibility-engine/#faq` (7 items). Link "AEO/GEO search optimization service" → `/en/new/seo-aeo-geo/`.
### 9. Bottom CTA
- H2: Curious Whether AI Can Find Your Brand? `[S§4 S09 en]`
- Text: Get a free AI visibility check and understand your current visibility and next steps.
- Primary: Free AI Visibility Check → `#check`
- Secondary: Planning a website or business system? About Ship to Live → `/en/new/` `[NEW]`

---

## Open questions for Yufan
1. The live zh engine page and old home say 「6 個月合約每月 NT$3,900 起」, while the AI SEO FAQ says Monitor 「也可以月繳」. The deck uses 「AI SEO 每月 NT$3,900 起（未稅）」 (no 6 個月) to match your 12-17 rule. Confirm. (FACTS C2)
2. English pages show no AI SEO price on the engine page and say "US$ prices on our English pages" in the AI SEO FAQ, but no US$ AI SEO price exists. OK to keep the English engine page price-free?
3. `/assets/v2/img/engine-*.jpg` (overview, monthly, compare, rivals) are unused real screenshots. `engine-compare.jpg` shows 17% mention rates, so it is excluded. Want any of the others used (they would need a 示意資料 label)?
