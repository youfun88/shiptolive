"""Home page of the redesign preview (spec ShiptoLive_Website_Redesign_AI_Spec.md, 2026-12-21, P0 S01-S10).
Writes /new/index.html (zh) and /en/new/index.html (en) when build.py runs. Header, footer, <head> and the
service list come from common.py; home copy lives in T below. Internal links are route keys: '@key' or
'@key#anchor' in T, resolved with href(). Preview only: noindex, nofollow.
"""

import json
import html

import art

from common import *
from keyword_method import CSS as KW_CSS, keyword_section

SLUG = 'home'


LOGOS = [('jeanify', 299, 132, 54, 'Jeanify (Jean Riley, San Diego Realtor)'),
         ('tiva', 576, 132, 46, '台灣智匯願景協會 TIVA'), ('leadx', 509, 108, 24, 'LEADx'),
         ('shx', 353, 132, 44, 'SHX 夏裕企業顧問'), ('tb', 952, 132, 38, 'Travis Bradberry'),
         ('stupid', 350, 132, 46, '笨蛋工作室 Stupid Particle')]
T = {
 'zh': dict(
  title='夏裕科技 Ship to Live｜AI SEO（GEO／AEO）、客製化軟體開發、系統整合與網站建置',
  desc='夏裕科技是一間具自主研發能力的資訊軟體公司，提供客製化軟體開發、網站與 App 建置、企業系統整合、流程自動化及 AI SEO 服務，協助台灣與國際企業實現數位轉型與商業成長。',
  kicker='SOFTWARE · DIGITAL SOLUTIONS · AI',
  h1='<span class="nb">以 AI 驅動</span><span class="nb">企業成長。</span>',
  sub='從 AI SEO（GEO／AEO）、客製化軟體、網站建置、企業系統整合，到 AI 應用與數位成長，打造符合企業需求的完整科技解決方案。',
  b_proj='討論您的專案', b_svc='探索服務',
  hx_rec=dict(h='AI 有沒有推薦您？', ask='客人問 AI：', q='「附近推薦哪家餐廳？」', wait='檢查中', yes='有推薦您', no='還沒提到',
              sum='3 個 AI，<b>2 個推薦您</b>', next='沒提到的，我們幫您改善'),
  hx_chat=dict(h='AI 客服自動回客人', top='LINE AI 客服', on='24 小時在線', m1='週六下午還有 4&nbsp;人的位子嗎？', m2='有！幫您保留 14:00 好嗎？', m3='好，謝謝！', ok='已幫客人訂位', okd='週六 14:00，4 人'),
  hx_sr='示範動畫。左邊：檢查 ChatGPT、Gemini、Claude 有沒有推薦您的公司，範例結果是 3 個 AI 中有 2 個推薦。右邊：客人在 LINE 問週六的位子，AI 客服自動回覆並完成訂位。', hv_note='示範動畫，畫面為示意資料',
  entries=[('軟體與系統開發', '#svc-software', I_CODE), ('網站與數位平台', '#svc-web', I_WEB), ('系統整合與自動化', '#svc-integration', I_LINK), ('AI 應用與 AI SEO', '#svc-ai', I_AI)],
  e_tag='自主研發旗艦產品', e_h2='夏裕 AI 曝光引擎', e_q='一份報告，看懂差在哪裡、先改什麼。',
  e_desc='掌握品牌在 ChatGPT、Gemini 等 AI 搜尋平台的能見度，了解競爭對手表現，找出網站優化方向。',
  e_feats=['AI 品牌曝光檢測', '競爭同業分析', '網站優化建議', '持續追蹤與成效報告'],
  e_b1='免費 AI 曝光檢測', e_b2='了解 AI 曝光引擎',
  # sample check report: made-up numbers, no real company
  d_btn=('暫停', '繼續', '重播'),
  rp=dict(top='AI 曝光檢測報告', co='範例公司', h1='AI 比較常推薦誰？', sub='每個 AI 都問 10 個客人會問的問題', tabs='選擇 AI，看它推薦誰', plan='檢測哪些 AI，依方案而定', wait='檢查中…', num='{n} 次', a='同業 A', b='同業 B', you='您的公司',
          yes='<b>{ai}</b> 提到您 {n} 次', no='<b>{ai}</b> 還沒提到您', h2='先改這 3 件事', fix=['補上服務價格', '新增客人常問的問題', '更新 Google 商家資料']),
  d_sr='報告示範：問 ChatGPT、Gemini、Claude、Perplexity 各 10 個客人會問的問題。ChatGPT 提到您 3 次，另外三個 AI 還沒提到您，同業被推薦的次數都比您多。建議先改三件事：補上服務價格、新增客人常問的問題、更新 Google 商家資料。',
  d_note='示範報告，畫面為示意資料。沒有人能保證 AI 一定推薦。',
  s_h2='<span class="nb">企業常遇到的六個問題，</span><span class="nb">我們這樣解決。</span>', s_lede='看看哪一題最像您現在的狀況。', s_cta='了解服務',
  s_qa=dict([  # home cards only: the customer's problem, what we do about it (about page and nav keep SERVICES)
   ('software', ('現成軟體不合用，流程只好遷就軟體？', '依您的流程開發管理系統和 App，讓軟體配合您的工作。')),
   ('website', ('客人看完網站，還是不知道您做什麼？', '把服務和聯絡方式說清楚，用手機也好讀，看完就能詢問或預約。')),
   ('crm', ('資料散在 Excel、LINE 和 Email？', '客戶、門市和網站內容整理到同一個後台，舊資料用 Excel 匯出，新資料一次匯入。')),
   ('system-integration', ('同一筆資料，要在三個系統各打一次？', '把您現有的工具接起來，資料自動同步，不用複製貼上。')),
   ('ai-solutions', ('晚上和假日的客人訊息，來不及回？', 'AI 先回答常見問題；要報價或找真人時，通知您親自處理。')),
   ('seo-aeo-geo', ('客人問 ChatGPT，答案裡沒有您的公司？', '先查 AI 和 Google 上怎麼介紹您，再改網站內容，增加被找到的機會。')),
  ]),
  v_web='台灣智匯願景協會 TIVA 網站首頁，由夏裕科技設計建置',
  p_h2='我們不只開發軟體，也打造自己的產品。', p_lede='從產品構想、系統架構、介面設計到正式上線，我們將技術轉化為實際運作的數位產品。',
  kw_cta='了解網站設計服務',
  p_flag='旗艦產品', p_cta='探索產品', p_all_cta='查看所有產品',
  prods=[
   ('夏裕 AI 曝光引擎', 'AI 搜尋分析與品牌能見度管理平台', '@ai-visibility-engine', '夏裕 AI 曝光引擎後台畫面：每月檢測趨勢與各 AI 助理結果（示意資料）'),
   ('Tally', '專為律師及專業顧問打造的工時與請款系統', 'https://www.tallybillable.com/', 'Tally 官網：給律師與顧問的計時與請款 App'),
   ('Tadapop', '結合社群互動與目標管理的習慣養成 App', 'https://tadapop.app/', 'Tadapop 官網：和朋友一起養成習慣的 App'),
  ],
  # name: (problem, how it helps, use, as of). Problems are Yufan's, 2026-12-30. Tadapop figures are real, from its admin that day (396 accounts, 127 active
  # in 7 days, own accounts left out): update the month with the numbers. Tally's users are not tracked, so it shows no number.
  prod_more={
   '夏裕 AI 曝光引擎': ('客人問 AI，答案裡有您的公司嗎？', '我們定期去問各家 AI，看有沒有提到您、引用了誰，再告訴您先改哪裡。', '', ''),
   'Tally': ('工作一忙，就忘了記時間？', '少記的工時，就是少收的錢。Tally 按一下就開始計時，再把工時變成請款單，專為律師和專業顧問設計。', '', ''),
   'Tadapop': ('想運動，一個人卻很難堅持？', '揪朋友一起挑戰的 App，每天打卡、互相看見進度，更有動力動起來。', '近 400 個帳號，一週 120 多人在用', '2026 年 12 月'),
  },
  w_h2='<span class="nb">用技術解決</span><span class="nb">真實的商業問題。</span>', w_lede='探索我們如何將商業需求轉化為網站、系統與數位產品。', w_cta='查看更多作品', w_go='查看網站', w_go_int='了解軟體開發',
  w_labs=('問題', '做法', '現在'),
  cases=[  # (label, name, (problem, what we did, now), link, image, alt). Only facts visible in the system or on the client's own site; no results.
   ('內部系統・軟體', '線上合約簽署系統', ('簽一份合約，要印出來、蓋章，再寄來寄去。', '做成線上簽署：打開連結就能簽名、用印，簽署時間自動記錄。', '合約不用再印出來寄。雙方簽完，完整合約自動寄到信箱。'), '@software#work', 'con', '線上合約簽署系統：甲乙雙方簽名與用印畫面（示意資料）'),
   ('客戶專案・網站', 'Jeanify（Jean Riley）', ('聖地牙哥房地產經紀人，約四成客戶習慣用中文談。', '做成中英文網站，成交紀錄、社區影片和常見問題放在一起。', '客人用習慣的語言看完，就能預約諮詢，或直接加 LINE、WeChat。'), 'https://www.soldbyjean.com/', 'jean', 'Jeanify：聖地牙哥房地產經紀人 Jean Riley 的網站首頁'),
   ('客戶專案・網站', 'Travis Bradberry', ('暢銷書《Emotional Intelligence 2.0》共同作者出新書，需要讓讀者認識這本書。', '做了新書官網，書籍介紹、作者文章和常見問題都在裡面。', '讀者看完可以直接前往購書，也能訂閱每週電子報。'), 'https://www.travisbradberry.com/', 'tb', 'Travis Bradberry 博士新書官網首頁'),
  ],
  logos_lab='合作客戶',
  # Company first (Yufan, 2026-12-30: must not read as a one-person company), but never state or imply a team size.
  # The million users and the Fortune 500 clients belong to Yufan's past employer, 21 years = Yufan's own experience: keep the attribution.
  # CTO only at TalentSmartEQ; full-stack engineer at Rockstarz (RealGifts, gift.me).
  # TalentSmartEQ and RealGifts (and its product gift.me) are past employers, not clients (Yufan, 2026-12-30): keep them out of LOGOS.
  why_h2='<span class="nb">從規劃、開發到維護，</span><span class="nb">一個團隊做到好。</span>', why_cta='認識夏裕科技',
  why_lede='創辦人做過百萬人使用的系統，我們也營運自己的產品。這些經驗，會用在您的專案上。',
  why_nums=[('100', '萬人以上', '用過創辦人開發的 EQ 線上測驗', '創辦人曾任美國 TalentSmartEQ 技術長，該公司的客戶包括美國五百大企業。'),
            ('21', '年', '創辦人的軟體工程經驗', '之後在美國公司 Rockstarz 擔任全端工程師，主要開發 RealGifts 線上送禮平台和 gift.me。'),
            ('3', '個', '自家產品，持續營運中', 'AI 曝光引擎、Tally、Tadapop。')],
  why_track=('<span class="nb">從第一次開會到上線後，</span><span class="nb">都有固定窗口</span>', '同一個團隊負責到底，需求不用重講一次。', ['第一次開會', '規劃', '開發', '上線', '維護', '持續優化']),
  whys=[(I_RD, '我們也做自己的產品', 'AI 曝光引擎、Tally、Tadapop，都是我們自己設計、開發和營運的產品。'),
        (I_FULL, '上線後繼續維護', '網站和系統上線後，依您的需求繼續維護、修改和增加功能。'),
        (I_TEAM, '設計、軟體、AI 一次找齊', '介面設計、軟體開發和系統串接，不用分頭找人。近兩年也投入 AI 應用。'),
        (I_GLOBE, '中英文都能溝通', '總部在台北，服務台灣和美國客戶，中文、英文都能直接談。')],
  pr_h2='<span class="nb">從想法到上線，</span><span class="nb">讓每一步更清楚。</span>',
  steps=[('需求分析與專案規劃', 'Discovery & Planning', '了解目標及現有系統，確認專案範圍。'),
         ('系統架構與介面設計', 'Architecture & Design', '規劃功能、資料及使用體驗。'),
         ('軟體開發與系統整合', 'Development & Integration', '分階段開發、驗證與確認進度。'),
         ('系統測試與正式上線', 'Testing & Launch', '完成功能測試、部署及交付。'),
         ('維護支援與持續優化', 'Support & Improvement', '依需求持續改善與擴充。')],
  ins_h2='技術觀點', ins_cta='探索所有文章',
  arts=[('AI SEO', 'AI SEO 是什麼？兩種意思一次說清楚，以及怎麼開始', '@what-is-ai-seo', 'what-is-ai-seo', '2026-12-05', '2026 年 12 月 5 日', '一個人在筆記型電腦上打字'),
        ('網站設計', '網站設計公司怎麼選？簽約前先看這 7 件事', '@web-design-company', 'web-design-company', '2026-12-11', '2026 年 12 月 11 日', '木桌上的筆電和桌上型螢幕，螢幕上開著網站'),
        ('AI 客服', 'LINE AI 客服的 Q&A 怎麼寫？讓 AI 答對客人的 7 個寫法', '@qa-writing', 'line-ai-qa-writing', '2026-12-19', '2026 年 12 月 19 日', '一個人坐在書桌前，拿筆在空白筆記本上準備寫字')],
  a_h='有新的科技專案構想？', a_p='無論是網站、App、企業系統或數位轉型，讓我們一起討論最適合您的解決方案。', a_b='預約專案諮詢',
  # S10 contact form: copy from the live home #contact (scripts/v2/bodies/zh/home.html)
  c_h2='聯絡我們', c_intro='<b>有網站、系統或 AI SEO 的需求嗎？</b><br>歡迎告訴我們您的需求。無論是建立新網站、開發企業系統，或想了解品牌在 AI 搜尋中的表現，都可以與我們討論。',
  c_note='想申請免費 AI 曝光檢測？請改用<a class="tlink" href="{check}">免費 AI 曝光檢測表單</a>。',
  c_ph='您的網站或系統現況、想解決的問題、希望的時程',
  c_steps=[('送出需求', '說說網站或系統現況、想解決的問題'), ('1–2 個工作天內回覆', '我們看完需求後主動聯絡您'), ('免費諮詢，確認方案', '確認內容、時程與費用後再開始')],
  c_line='加 LINE 好友，直接聊',
  b_h='想知道 AI 會不會推薦您？', b_p='取得免費 AI 曝光檢測報告，了解品牌目前的曝光狀況及優先改善方向。', b_b='免費 AI 曝光檢測',
 ),
 'en': dict(
  title='Ship to Live | AI Search Optimization, Software & Websites',
  desc='Ship to Live is a Taipei-based software and technology company delivering custom software development, web and mobile solutions, system integration, automation, and AI-powered digital growth services.',
  kicker='SOFTWARE · DIGITAL SOLUTIONS · AI',
  h1='AI That Drives Business Forward.',
  sub='From custom software, websites and business system integration to AI solutions and digital growth, we build technology around your business needs.',
  b_proj='Discuss Your Project', b_svc='Explore Our Services',
  hx_rec=dict(h='Does AI recommend you?', ask='A customer asks AI:', q='“Which restaurant nearby?”', wait='Checking', yes='Yes', no='Not yet',
              sum='<b>2 of 3</b> AIs recommend you', next='We help you improve the rest'),
  hx_chat=dict(h='AI replies for you', top='AI customer service', on='Online 24 hours', m1='Table for 4 on Saturday afternoon?', m2='Yes! Shall I hold 2:00 pm?', m3='Yes, thanks!', ok='Table booked', okd='Saturday 2:00 pm, 4 people'),
  hx_sr='Demo animation. Left: checking whether ChatGPT, Gemini and Claude recommend your company; in this sample, 2 of 3 do. Right: a customer asks for a table on Saturday, and the AI replies and completes the booking.', hv_note='Demo animation, sample data',
  entries=[('Software & Systems', '#svc-software', I_CODE), ('Web & Digital Platforms', '#svc-web', I_WEB), ('Integration & Automation', '#svc-integration', I_LINK), ('AI Solutions & AI SEO', '#svc-ai', I_AI)],
  e_tag='In-house Flagship Product', e_h2='Ship to Live AI Visibility Engine', e_q='One report: where you stand and what to fix first.',
  e_desc="Understand your brand's visibility across AI search platforms, compare competitors and identify opportunities to improve your website.",
  e_feats=['Brand Visibility Analysis', 'Competitor Insights', 'Website Recommendations', 'Ongoing Monitoring & Reports'],
  e_b1='Free AI Visibility Check', e_b2='Explore the AI Visibility Engine',
  d_btn=('Pause', 'Resume', 'Replay'),
  rp=dict(top='AI visibility report', co='Sample company', h1='Who does AI recommend most?', sub='10 customer questions for each AI', tabs='Choose an AI to see who it recommends', plan='Which AIs we check depends on your plan', wait='Checking…', num='{n}', a='Competitor A', b='Competitor B', you='You',
          yes='<b>{ai}</b> mentioned you {n} times', no='<b>{ai}</b> hasn’t mentioned you yet', h2='Fix these 3 things first', fix=['Add your service prices', 'Answer common customer questions', 'Update your Google Business Profile']),
  d_sr='Sample report: ChatGPT, Gemini, Claude and Perplexity are each asked 10 questions customers ask. ChatGPT mentioned you 3 times, the other three have not mentioned you yet, and competitors are recommended more often. Fix three things first: add your service prices, answer common customer questions, and update your Google Business Profile.',
  d_note='Sample report with sample data. No one can guarantee that AI will recommend a business.',
  kw_cta='About our website design service',
  s_h2='Six Common Business Problems, and How We Solve Them.', s_lede='See which one sounds most like yours.', s_cta='Explore Service',
  s_qa=dict([
   ('software', ("Off-the-shelf software doesn't fit, so your team works around it?", 'We build management systems and apps around the way you already work.')),
   ('website', ("Visitors leave your website still unsure what you do?", 'We make your services and contact details clear and easy to read on a phone, so visitors can inquire or book right away.')),
   ('crm', ('Data scattered across Excel, LINE and email?', 'We bring customers, stores and website content into one admin. Export what you have to Excel, and import updates in one go.')),
   ('system-integration', ('Typing the same data into three different systems?', 'We connect the tools you already have, so data syncs without copy and paste.')),
   ('ai-solutions', ("Can't keep up with messages at night and on weekends?", 'AI answers common questions first, and notifies you when someone wants a quote or a person.')),
   ('seo-aeo-geo', ("Customers ask ChatGPT, and your company isn't in the answer?", 'We check how AI and Google describe you, then improve your website content to raise your chances of being found.')),
  ]),
  v_web='Azure Waves Realty website, designed and built by Ship to Live',
  p_h2="We don't just build software. We build our own products.", p_lede='From concept and architecture to interface design and launch, we turn technology into working digital products.',
  p_flag='Flagship', p_cta='Explore Product', p_all_cta='View All Products',
  prods=[
   ('AI Visibility Engine', 'AI Search Analytics & Brand Visibility Platform', '@ai-visibility-engine', 'AI Visibility Engine dashboard: monthly check trend and per-assistant results (sample data)'),
   ('Tally', 'Time Tracking & Billing for Legal and Professional Services', 'https://www.tallybillable.com/', 'Tally website: a billable time and invoicing app for lawyers and consultants'),
   ('Tadapop', 'Social Habit-Building App', 'https://tadapop.app/', 'Tadapop website: a habit app you use with friends'),
  ],
  prod_more={
   'AI Visibility Engine': ('When customers ask AI, is your company in the answer?', 'We regularly ask the major AI assistants, see whether they mention you and who they cite, then tell you what to fix first.', '', ''),
   'Tally': ('Too busy to log your hours?', 'Hours you forget to log are hours you never bill. Start the timer with one tap, then turn your time into invoices. Made for lawyers and consultants.', '', ''),
   'Tadapop': ('Want to exercise, but hard to keep going alone?', 'An app for taking on challenges with friends. Check in every day, see each other\'s progress and stay motivated.', 'Nearly 400 accounts, 120+ people active in a week', 'December 2026'),
  },
  w_h2='Technology That Solves Real Business Problems.', w_lede='Explore how we turn business needs into websites, systems and digital products.', w_cta='View More Work', w_go='Visit website', w_go_int='About custom software',
  w_labs=('Problem', 'What we did', 'Now'),
  cases=[
   ('Internal system · Software', 'Online contract signing', ('Every contract had to be printed, stamped and mailed back and forth.', 'We moved signing online: open a link, sign and apply the company seal, and the time is recorded automatically.', 'No more printing and mailing. Once both sides sign, the full contract is emailed automatically.'), '@software#work', 'con', 'Online contract signing system: both parties sign and apply seals (sample data)'),
   ('Client project · Website', 'Jeanify (Jean Riley)', ('A San Diego Realtor whose clients include about 40% who prefer to do business in Mandarin.', 'We built the site in English and Chinese, with past sales, neighborhood videos and FAQs in one place.', 'Clients read in the language they prefer, then book a consultation or add Jean on LINE or WeChat.'), 'https://www.soldbyjean.com/', 'jean', 'Jeanify: home page of San Diego Realtor Jean Riley'),
   ('Client project · Website', 'Travis Bradberry', ('The coauthor of the bestseller Emotional Intelligence 2.0 had a new book to introduce to readers.', 'We built the book site, with the book overview, his articles and FAQs.', 'Readers can go straight to buying the book or subscribe to the weekly newsletter.'), 'https://www.travisbradberry.com/', 'tb', "Home page of Dr. Travis Bradberry's book site"),
  ],
  logos_lab='Clients',
  why_h2='Planning, Development and Support From One Team.', why_cta='About Ship to Live',
  why_lede='Our founder has built systems used by a million people, and we run products of our own. Your project gets that experience.',
  why_nums=[('1M', '+', 'people have taken the EQ assessment our founder built', 'Our founder was CTO of TalentSmartEQ in the US, whose clients include Fortune 500 companies.'),
            ('21', 'years', 'of software engineering experience behind our founder', 'Later a full-stack engineer at Rockstarz in the US, mainly building the RealGifts online gifting platform and gift.me.'),
            ('3', 'products', 'of our own, all still running', 'The AI Visibility Engine, Tally and Tadapop.')],
  why_track=('One Point of Contact, From First Meeting to Support', 'The same team stays with your project, so you never have to explain it twice.', ['First meeting', 'Planning', 'Development', 'Launch', 'Support', 'Ongoing improvement']),
  whys=[(I_RD, 'We Build Our Own Products Too', 'We design, develop and run the AI Visibility Engine, Tally and Tadapop ourselves.'),
        (I_FULL, 'Support After Launch', 'Once your website or system is live, we keep maintaining, changing and extending it as you need.'),
        (I_TEAM, 'Design, Software and AI in One Place', 'Interface design, software development and integrations without hiring separate vendors. For the past two years, we have also worked on AI solutions.'),
        (I_GLOBE, 'We Work in Chinese and English', 'Based in Taipei, we serve clients in Taiwan and the United States, and speak with you directly in either language.')],
  pr_h2='From Idea to Launch, a Clear Process.',
  steps=[('Discovery & Planning', '', 'Understand your goals and current systems, and confirm the project scope.'),
         ('Architecture & Design', '', 'Plan the features, data and user experience.'),
         ('Development & Integration', '', 'Build in stages, verify each one and confirm progress.'),
         ('Testing & Launch', '', 'Complete functional testing, deployment and handover.'),
         ('Support & Improvement', '', 'Keep improving and extending the system as your needs grow.')],
  ins_h2='Technology Insights', ins_cta='Explore Insights',
  arts=[('AI SEO', 'What is AI SEO? The two meanings, and how to get started', '@what-is-ai-seo', 'what-is-ai-seo', '2026-12-05', 'Dec 5, 2026', 'A person typing on a laptop'),
        ('Website design', 'How to choose a web design company: 7 things to check before you sign', '@web-design-company', 'web-design-company', '2026-12-11', 'Dec 11, 2026', 'A laptop and a desktop monitor on a wooden desk, a website open on the screen'),
        ('AI customer service', 'How do you write Q&A for a LINE AI customer service assistant? 7 rules', '@qa-writing', 'line-ai-qa-writing', '2026-12-19', 'Dec 19, 2026', 'A person at a desk holding a pen over a blank notebook, about to write')],
  a_h='Have a Technology Project in Mind?', a_p="Whether you're planning a website, an app or a new business system, let's discuss the right solution for you.", a_b='Discuss Your Project',
  # S10 contact form: copy from the live home #contact (scripts/v2/bodies/en/home.html)
  c_h2='Contact us', c_intro="<b>Need a website, a system, or better AI search visibility?</b><br>Tell us what you need. Whether it's a new website, a business system, or a look at how your brand shows up in AI search, we're happy to talk it through.",
  c_note='Want the free AI visibility check? Please use the <a class="tlink" href="{check}">free AI visibility check form</a>.',
  c_ph='Your current website or system, the problem you want to solve, and your timeline',
  c_steps=[('Send your request', 'Tell us about your site or system and what you want to solve'), ('We reply in 1 to 2 business days', 'We read your request and get back to you'), ('Free call to agree on a plan', 'We confirm scope, timeline and cost before starting')],
  c_line='Chat with us on LINE',
  b_h='Curious Whether AI Can Find Your Brand?', b_p='Get a free AI visibility check and understand your current visibility and next steps.', b_b='Free AI Visibility Check',
 ),
}

V_SOFT = {
 'zh': v_soft('管理後台示意，四個畫面：每天多少人在用、新客人有沒有留下來、操作紀錄、錯誤通知', ('每天多少人在用', '今天 68 人'),
              ('新客人有沒有留下來？', [('第 1 週', 80), ('第 2 週', 65), ('第 4 週', 50)]),
              ('操作紀錄', '誰改了什麼，都查得到', [('老闆 修改商品價格', '10:24', *SW_N), ('客服 更新客戶電話', '11:05', *SW_N), ('店長 取消一筆訂單', '14:30', *SW_N)]),
              ('錯誤通知', '系統一出錯，馬上知道', [('付款頁面打不開', '已通知', *SW_O), ('圖片上傳失敗', '已修好', *SW_G), ('App 閃退', '已修好', *SW_G)]), T['zh']['d_btn']),
 'en': v_soft('Sample admin with four screens: daily users, whether new users stay, the change record, and error alerts', ('Users per day', '68 today'),
              ('Do new users stay?', [('Week 1', 80), ('Week 2', 65), ('Week 4', 50)]),
              ('Change record', 'Who changed what', [('Owner edited a price', '10:24', *SW_N), ('Support added a note', '11:05', *SW_N), ('Manager canceled order', '14:30', *SW_N)]),
              ('Error alerts', 'Know right away', [("Payment page won't open", 'Alerted', *SW_O), ('Image upload failed', 'Fixed', *SW_G), ('App crash', 'Fixed', *SW_G)]), T['en']['d_btn']),
}
def v_chats(label, title, note, items, month, btn):
    """AI support card: the admin's conversation list (LINE, Facebook, Instagram), rows arriving one by one, then the month's results. Redrawn at Yufan's request
    with invented messages and numbers (the real page shows customers); 9 seconds is close to our own real average; always carries the demo tag. Complete without JS."""
    out = ''
    for k, (y, col, (q, state, bg, fg)) in enumerate(zip((48, 80, 112), ('#06C755', '#0866FF', '#C13584'), items), 1):
        out += (f'<g data-k="{k}"><rect x="24" y="{y}" width="272" height="27" rx="7" fill="#fff" stroke="#E1E6EB"/><circle cx="40" cy="{y + 13.5}" r="7" fill="{col}"/>'
                f'<text x="54" y="{y + 19}" font-weight="600" fill="#192630">{q}</text><rect x="212" y="{y + 3.5}" width="78" height="20" rx="10" fill="{bg}"/>'
                f'<text x="251" y="{y + 18}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{fg}">{state}</text></g>')
    big = ''.join(f'<rect x="{x}" y="48" width="86" height="91" rx="9" fill="#fff" stroke="#E1E6EB"/><text x="{x + 43}" y="92" text-anchor="middle" font-size="27" font-weight="750" fill="{c}">{n}<tspan font-size="13" dx="2">{unit}</tspan></text>'
                  f'<text x="{x + 43}" y="120" text-anchor="middle" font-size="12.5" font-weight="600" fill="#536273">{lab}</text>'
                  for x, c, (n, unit, lab) in zip((24, 117, 210), ('#1F6B3E', '#A3441A', '#0A56C2'), month[1]))
    pause, play, replay = btn
    return (f'<div class="sw lt" role="group" aria-label="{label}"><svg viewBox="0 0 320 180" aria-hidden="true" font-size="14" font-family="inherit"><rect width="320" height="180" fill="#F4F6F8"/>'
            f'<text x="24" y="32" font-size="18" font-weight="700" fill="#192630">{title}</text><text x="296" y="32" text-anchor="end" font-weight="700" fill="#A3441A">{note}</text>{out}</svg>'
            f'<svg viewBox="0 0 320 180" aria-hidden="true" data-k="4" font-family="inherit"><rect width="320" height="180" fill="#F4F6F8"/><text x="24" y="32" font-size="18" font-weight="700" fill="#192630">{month[0]}</text>{big}</svg>'
            f'<button class="sw-btn" type="button" hidden data-pause="{pause}" data-play="{play}" data-replay="{replay}">{pause}</button></div>')


_A, _H = ('#E3F3E8', '#1F6B3E'), ('#FFE7DB', '#A3441A')
V_CHAT = {
 'zh': v_chats('AI 客服後台示意：LINE、Facebook、Instagram 的客人訊息，AI 回答常見問題，要報價時轉給真人；接著是本月成效', '客人訊息', 'AI 先回，需要再找您',
               [('週六還有位子嗎？', 'AI 已回答', *_A), ('你們營業到幾點？', 'AI 已回答', *_A), ('可以幫我報價嗎？', '已轉真人', *_H)],
               ('AI 客服本月成效', [('320', '則', 'AI 回覆'), ('60', '%', '在下班時間'), ('9', '秒', '平均回覆')]), T['zh']['d_btn']),
 'en': v_chats('Sample AI support inbox: messages from LINE, Facebook and Instagram; AI answers common questions and hands quotes to a person; then the month in numbers', 'Messages', 'AI replies first',
               [('Any table Saturday?', 'AI replied', *_A), ('When do you close?', 'AI replied', *_A), ('Can I get a quote?', 'To a person', *_H)],
               ('This month', [('320', '', 'AI replies'), ('60', '%', 'after hours'), ('9', 's', 'avg. reply')]), T['en']['d_btn']),
}


def v_found(label, now, work, goal, q, rows, btn):
    """AI SEO card: a customer asks AI for a company. Now (you are not mentioned), what we do, the goal (you are mentioned too). Invented, always with the
    demo tag. The last screen says it is a goal and keeps you off first place, so it does not read as a promised result."""
    def scr(k, title, inner):
        on = f' data-k="{k}"' if k else ''
        return (f'<svg viewBox="0 0 320 180" aria-hidden="true"{on} font-size="14" font-family="inherit"><rect width="320" height="180" fill="#F4F6F8"/>'
                f'<text x="24" y="32" font-size="18" font-weight="700" fill="#192630">{title}</text>{inner}</svg>')

    def ask(you, bg, fg, line):
        out = f'<text x="24" y="55" font-weight="600" fill="#536273">{q}</text>'
        for y, (name, pill, b, f, st) in zip((65, 93, 121), [(*r, '#EEF1F4', '#536273', '#E1E6EB') for r in rows[:2]] + [(rows[2], you, bg, fg, line)]):
            out += (f'<rect x="24" y="{y}" width="272" height="25" rx="7" fill="#fff" stroke="{st}" stroke-width="{1 if st == "#E1E6EB" else 2}"/><text x="36" y="{y + 18}" font-weight="{600 if st == "#E1E6EB" else 750}" fill="#192630">{name}</text>'
                    f'<rect x="206" y="{y + 3}" width="84" height="19" rx="9.5" fill="{b}"/><text x="248" y="{y + 17}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{f}">{pill}</text>')
        return out
    steps = ''.join(f'<rect x="24" y="{y}" width="272" height="27" rx="7" fill="#fff" stroke="#E1E6EB"/><circle cx="41" cy="{y + 13.5}" r="9" fill="#BC4A17"/>'
                    f'<text x="41" y="{y + 18}" text-anchor="middle" font-size="12.5" font-weight="700" fill="#fff">{i}</text><text x="58" y="{y + 19}" font-weight="600" fill="#192630">{x}</text>'
                    for i, (y, x) in enumerate(zip((48, 80, 112), work[1]), 1))
    pause, play, replay = btn
    return (f'<div class="sw lt" role="group" aria-label="{label}">{scr(0, now[0], ask(now[1], "#FFE7DB", "#A3441A", "#E9A98A"))}{scr(1, work[0], steps)}{scr(2, goal[0], ask(goal[1], "#E3F3E8", "#1F6B3E", "#2C7A4B"))}'
            f'<button class="sw-btn" type="button" hidden data-pause="{pause}" data-play="{play}" data-replay="{replay}">{pause}</button></div>')


V_FOUND = {
 'zh': v_found('AI SEO 示意，三個畫面：現在客人問 AI，答案裡沒有您的公司；我們檢查、改網站內容、每月再查；目標是 AI 也會提到您', ('現在：AI 沒提到您', '沒提到'),
               ('我們怎麼做', ['查 AI 怎麼介紹您的公司', '把網站內容寫清楚', '每月再查一次，繼續調整']), ('目標：AI 也會提到您', '有提到'),
               '客人問 AI：「推薦哪家裝潢公司？」', [('同業 A', '有提到'), ('同業 B', '有提到'), '您的公司'], T['zh']['d_btn']),
 'en': v_found('Sample AI SEO, three screens: now a customer asks AI and your company is missing; we check, improve your website and check again monthly; the goal is that AI mentions you too',
               ('Now: AI leaves you out', 'Missing'), ('What we do', ['Check what AI says about you', 'Make your website clearer', 'Check monthly and adjust']), ('Goal: AI mentions you too', 'Mentioned'),
               'A customer asks AI: “Which renovator?”', [('Competitor A', 'Mentioned'), ('Competitor B', 'Mentioned'), 'Your company'], T['en']['d_btn']),
}


def v_tally(label, on, task, client, tap, bill, rows, total, amount):
    """Tally card, same large-type style as v_tada: one tap runs the timer, and the hours land on an invoice (both are what tallybillable.com says it does).
    Invented work and amounts, so it carries the demo tag. The invoice lines pop in one by one (motion.css); complete without it."""
    lines = ''.join(f'<g class="tp-ok" style="--k:{k}"><text x="250" y="{y}" font-size="15" font-weight="600" fill="#192630">{a}</text><text x="378" y="{y}" text-anchor="end" font-size="15" font-weight="650" fill="#192630">{b}</text></g>'
                    for k, (y, (a, b)) in enumerate(zip((124, 152), rows), 1))
    return (f'<svg class="tp" viewBox="0 0 400 300" role="img" aria-label="{label}" font-family="inherit"><defs><linearGradient id="ty-bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#F1F8F1"/><stop offset="1" stop-color="#BFE0C6"/></linearGradient></defs><rect width="400" height="300" fill="url(#ty-bg)"/>'
            f'<rect x="14" y="16" width="212" height="320" rx="30" fill="#14211A"/><rect x="20" y="22" width="200" height="320" rx="25" fill="#FFFDF9"/>'
            f'<circle class="tp-dot" cx="42" cy="51" r="6" fill="#C0392F"/><text x="55" y="57" font-size="16" font-weight="700" fill="#A3281F">{on}</text>'
            f'<text x="120" y="112" text-anchor="middle" font-size="41" font-weight="750" fill="#14211A" style="font-variant-numeric:tabular-nums">01:30:12</text>'
            f'<text x="120" y="143" text-anchor="middle" font-size="18" font-weight="700" fill="#192630">{task}</text><text x="120" y="165" text-anchor="middle" font-size="15" font-weight="500" fill="#536273">{client}</text>'
            f'<circle cx="120" cy="216" r="35" fill="#F6D9D4"/><circle cx="120" cy="216" r="28" fill="#C0392F"/><rect x="110" y="206" width="20" height="20" rx="4" fill="#fff"/>'
            f'<text x="120" y="277" text-anchor="middle" font-size="16" font-weight="650" fill="#2F6B45">{tap}</text>'
            f'<path d="M238 62h148v204l-12.3-9-12.3 9-12.4-9-12.3 9-12.3-9-12.4 9-12.3-9-12.3 9-12.4-9-12.3 9-12.3-9-12.4 9z" fill="#fff" stroke="#A9CDB2" stroke-linejoin="round"/>'
            f'<text x="250" y="91" font-size="19" font-weight="750" fill="#2F6B45">{bill}</text><path d="M250 102h128" stroke="#D5E6D8" stroke-width="1.5"/>{lines}<path d="M250 168h128" stroke="#D5E6D8" stroke-width="1.5"/>'
            f'<g class="tp-turn"><text x="250" y="193" font-size="15" font-weight="600" fill="#536273">{total}</text><text x="378" y="225" text-anchor="end" font-size="26" font-weight="750" fill="#192630">{amount}</text></g></svg>')


V_TALLY = {
 'zh': v_tally('Tally App 示意畫面：手機上按一下就開始計時，兩筆工時自動列在請款單上，算出合計金額', '計時中', '合約審閱', '範例客戶', '按一下，開始計時', '請款單', [('合約審閱', '1.5 小時'), ('客戶會議', '2 小時')], '合計 3.5 小時', '$10,500'),
 'en': v_tally('Illustration of the Tally app: one tap starts the timer on the phone, and two entries of hours are listed on an invoice with the total', 'Recording', 'Contract review', 'Sample client', 'One tap to start', 'Invoice', [('Contract', '1.5 h'), ('Meeting', '2 h')], 'Total 3.5 hours', '$700'),
}


def v_eng(label, title, of, months, nxt):
    """AI Visibility Engine card, same large-type style: mentions check by check, then what to fix next. The hero shows the question and the engine section the report,
    so this one shows change over time; it dips once on purpose, because no one can promise a rise. Invented numbers, demo tag. Bars grow in (motion.css)."""
    bars = ''
    for k, (m, v, x) in enumerate(zip(months, (0, 4, 3, 8), (76, 159, 242, 325)), 1):
        h = max(4, v * 10)
        last = k == 4
        bars += (f'<rect class="tp-bar" style="--k:{k}" x="{x - 24}" y="{214 - h}" width="48" height="{h}" rx="{5 if v else 2}" fill="{"#C24E1D" if last else "#F0B99E"}"/>'
                 f'<text x="{x}" y="{206 - h}" text-anchor="middle" font-size="18" font-weight="750" fill="{"#A3441A" if last else "#536273"}">{v}</text><text x="{x}" y="234" text-anchor="middle" font-size="15" font-weight="600" fill="#536273">{m}</text>')
    return (f'<svg class="tp tp-eng" viewBox="0 0 400 300" role="img" aria-label="{label}" font-family="inherit"><rect x="16" y="16" width="368" height="320" rx="18" fill="#fff" stroke="#F2C4AE"/>'
            f'<text x="36" y="51" font-size="20" font-weight="750" fill="#192630">{title}</text>'
            f'<text x="36" y="99" font-size="46" font-weight="800" fill="#C24E1D">8</text><text x="70" y="98" font-size="17" font-weight="600" fill="#192630">{of}</text>'
            f'<path d="M36 214.5h328" stroke="#E1E6EB" stroke-width="1.5"/>{bars}'
            f'<g class="tp-turn"><rect x="30" y="247" width="340" height="38" rx="11" fill="#192630"/><text x="200" y="272" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">{nxt}</text></g></svg>')


V_ENG = {
 'zh': v_eng('夏裕 AI 曝光引擎示意畫面：四次檢測裡，AI 提到您的次數是 0、4、3、8 次，下面列出下一步要改什麼', 'AI 有沒有提到您？', '/ 20 則回答提到您', ['9 月', '10 月', '11 月', '12 月'], '下一步：補上服務價格'),
 'en': v_eng('Illustration of the AI Visibility Engine: AI mentioned you 0, 4, 3 and 8 times over four checks, with the next fix listed below', 'Does AI mention you?', 'of 20 answers mention you', ['Sep', 'Oct', 'Nov', 'Dec'], 'Next: add your service prices'),
}


def v_tada(label, title, day, today, board, unit, names, you, turn):
    """Tadapop card: a group challenge drawn in the app's own dark look (its App Store screens show a real name and photo, and are too small to read on a card):
    today's check-ins, then the ranking. Invented names and numbers, so it carries the demo tag. Checks pop in one by one (motion.css); complete without it."""
    rows = ''
    for k, (n, d, c, done) in enumerate(zip(names + [you], (6, 5, 5, 4), ('#5BE39B', '#7EA6FF', '#FF9B7D', '#FFB454'), (1, 1, 1, 0)), 1):
        y = 128 + 43 * (k - 1)
        mark = (f'<g class="tp-ok" style="--k:{k}"><circle cx="271" cy="{y + 18}" r="11" fill="#5BE39B"/><path d="M265.5 {y + 18.5}l4 4 7-8" fill="none" stroke="#10151F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>'
                if done else f'<circle cx="271" cy="{y + 18}" r="10" fill="none" stroke="#FFB454" stroke-width="2.2" stroke-dasharray="4 3.5"/>')
        rows += (f'<rect x="32" y="{y}" width="258" height="37" rx="10" fill="{"#222B40" if done else "#3A3024"}"/><text x="48" y="{y + 24.5}" text-anchor="middle" font-size="16" font-weight="750" fill="#FFB454">{k}</text>'
                 f'<circle cx="76" cy="{y + 18.5}" r="13" fill="{c}"/><circle cx="76" cy="{y + 15}" r="4.6" fill="#10151F"/><path d="M67.5 {y + 27}a8.5 7 0 0 1 17 0" fill="#10151F"/>'
                 f'<text x="98" y="{y + 24.5}" font-size="17" font-weight="650" fill="#fff">{n}</text><text x="250" y="{y + 24.5}" text-anchor="end" font-size="16" font-weight="600" fill="#C9D2E3">{d} {unit}</text>{mark}')
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="{c}"/>' for x, y, q, c in ((318, 38, 5, '#5BE39B'), (386, 44, 4, '#FF8A66'), (390, 104, 5, '#7EA6FF'), (322, 116, 4, '#FF8A66'), (352, 22, 4, '#E8902B')))
    return (f'<svg class="tp" viewBox="0 0 400 300" role="img" aria-label="{label}" font-family="inherit"><defs><linearGradient id="tp-bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#FFF3E0"/><stop offset="1" stop-color="#FFD08E"/></linearGradient>'
            f'<linearGradient id="tp-c" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#FFC670"/><stop offset="1" stop-color="#E8902B"/></linearGradient></defs><rect width="400" height="300" fill="url(#tp-bg)"/>'
            f'<rect x="14" y="16" width="294" height="320" rx="30" fill="#0B0F17"/><rect x="20" y="22" width="282" height="320" rx="25" fill="#161C2A"/>'
            f'<text x="36" y="55" font-size="20" font-weight="750" fill="#fff">{title}</text><text x="286" y="55" text-anchor="end" font-size="16" font-weight="700" fill="#FFB454">{day}</text>'
            f'<text x="36" y="82" font-size="16" font-weight="600" fill="#5BE39B">{today}</text><rect x="36" y="92" width="250" height="7" rx="3.5" fill="#2C364D"/><rect x="36" y="92" width="187.5" height="7" rx="3.5" fill="#5BE39B"/>'
            f'<text x="36" y="120" font-size="14" font-weight="600" fill="#A9B4C8">{board}</text>{rows}'
            f'<g transform="translate(0 44)">{dots}<g class="tp-coin"><circle cx="354" cy="76" r="33" fill="url(#tp-c)"/><path d="M339 77l11 11 20-23" fill="none" stroke="#10151F" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g></g>'
            f'<g class="tp-turn"><path d="M328 254l-16 20 32-12z" fill="#B23A1E"/><rect x="313" y="218" width="80" height="42" rx="13" fill="#B23A1E"/><text x="353" y="245" text-anchor="middle" font-size="{17 if len(turn) < 6 else 15.5}" font-weight="750" fill="#fff">{turn}</text></g></svg>')


V_TADA = {
 'zh': v_tada('Tadapop App 示意畫面：四個朋友一起運動挑戰，今天三個人已經打卡，排行榜上換你了', '一起運動挑戰', '第 6 天', '今天 3 / 4 人打卡了', '排行榜', '天', ['小安', '阿德', 'Mia'], '你', '換你了！'),
 'en': v_tada('Illustration of the Tadapop app: four friends on a workout challenge, three have checked in today, and on the ranking it is your turn', 'Workout challenge', 'Day 6', '3 of 4 checked in today', 'Ranking', 'days', ['Amy', 'Ben', 'Mia'], 'You', 'Your turn'),
}


def tada_wide(lang):
    """The same Tadapop drawing in 16:10, for the case cards and /products/ (home and about cards are 4:3)."""
    return V_TADA[lang].replace('viewBox="0 0 400 300"', 'viewBox="-40 0 480 300"').replace('<rect width="400" height="300"', '<rect x="-40" width="480" height="300"')


def tally_wide(lang):
    """The Tally drawing in 16:10, like tada_wide."""
    return V_TALLY[lang].replace('viewBox="0 0 400 300"', 'viewBox="-40 0 480 300"').replace('<rect width="400" height="300"', '<rect x="-40" width="480" height="300"')


SITE = {  # the two product websites: (address, headline from the live site, line under it, buttons, alt)
 ('tadapop', 'zh'): ('tadapop.app', ('自己來，', '或者揪人一起。'), '跟朋友一起打卡、養成習慣', ('App Store', 'Google Play'), 'Tadapop 官網示意：標題「自己來，或者揪人一起。」，旁邊是手機上的今日打卡畫面'),
 ('tadapop', 'en'): ('tadapop.app', ('Do it on your own.', 'Or don’t do it alone.'), 'Build habits with your friends', ('App Store', 'Google Play'), 'Illustration of the Tadapop website: the headline “Do it on your own. Or don’t do it alone.” beside a phone showing today’s check-ins'),
 ('tally', 'zh'): ('tallybillable.com', ('別再漏掉', '任何計費工時。'), '輕觸一下，就開始計時', ('App Store', '網頁版'), 'Tally 官網示意：標題「別再漏掉任何計費工時。」，旁邊是手機上的計時畫面'),
 ('tally', 'en'): ('tallybillable.com', ('Never lose another', 'billable hour.'), 'One tap to start the timer', ('App Store', 'Web app'), 'Illustration of the Tally website: the headline “Never lose another billable hour.” beside a phone showing the timer'),
}


def site_pic(key, lang):
    """「官網」 cards (/case-studies/, /website/): the product's website drawn large, because Yufan found the shrunken full-page screenshots ugly. Headline is the live one; the phone holds sample data."""
    addr, (h1, h2), line, (b1, b2), alt = SITE[key, lang]
    zh, tada = lang == 'zh', key == 'tadapop'
    bg, accent, main, on = ('#FAF7F2', '#B5560F', '#1B1F2C', '#fff') if tada else ('#FBF7F1', '#2F6B45', '#2F6B45', '#fff')
    size = 31 if zh else 24
    if tada:
        head = '今天打卡' if zh else 'Today'
        rows = ''.join(f'<rect x="312" y="{y}" width="124" height="40" rx="10" fill="#222B40"/><circle cx="334" cy="{y + 20}" r="13" fill="{c}"/><circle cx="334" cy="{y + 16.5}" r="4.6" fill="#10151F"/><path d="M325.5 {y + 28.5}a8.5 7 0 0 1 17 0" fill="#10151F"/>'
                       f'<rect x="355" y="{y + 16}" width="38" height="8" rx="4" fill="#4A5775"/><g class="tp-ok" style="--k:{k}"><circle cx="416" cy="{y + 20}" r="11" fill="#5BE39B"/><path d="M410.5 {y + 20.5}l4 4 7-8" fill="none" stroke="#10151F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>'
                       for k, (y, c) in enumerate(zip((144, 191, 238), ('#5BE39B', '#7EA6FF', '#FF9B7D')), 1))
        screen = f'<rect x="300" y="78" width="148" height="260" rx="20" fill="#161C2A"/><text x="314" y="110" font-size="17" font-weight="750" fill="#fff">{head}</text><text x="434" y="110" text-anchor="end" font-size="17" font-weight="750" fill="#5BE39B">3 / 4</text><rect x="314" y="122" width="120" height="7" rx="3.5" fill="#2C364D"/><rect x="314" y="122" width="90" height="7" rx="3.5" fill="#5BE39B"/>{rows}'
    else:
        screen = (f'<rect x="300" y="78" width="148" height="260" rx="20" fill="#fff"/><circle class="tp-dot" cx="{344 if zh else 334}" cy="107" r="5.5" fill="#C0392F"/><text x="{356 if zh else 346}" y="113" font-size="16" font-weight="700" fill="#A3281F">{"計時中" if zh else "Recording"}</text>'
                  f'<text x="374" y="154" text-anchor="middle" font-size="30" font-weight="750" fill="#14211A" style="font-variant-numeric:tabular-nums">01:30:12</text><text x="374" y="181" text-anchor="middle" font-size="16" font-weight="650" fill="#192630">{"合約審閱" if zh else "Contract review"}</text>'
                  f'<circle cx="374" cy="234" r="35" fill="#F6D9D4"/><circle cx="374" cy="234" r="28" fill="#C0392F"/><rect x="364" y="224" width="20" height="20" rx="4" fill="#fff"/>')
    w1, w2 = 92, 104 if tada else 84
    return (f'<svg class="tp" viewBox="0 0 480 300" role="img" aria-label="{alt}" font-family="inherit"><rect width="480" height="300" fill="{bg}"/><rect width="480" height="40" fill="#fff"/><path d="M0 40.5h480" stroke="#E1E6EB"/>'
            f'<circle cx="22" cy="20" r="5" fill="#FF8A7A"/><circle cx="39" cy="20" r="5" fill="#FFC861"/><circle cx="56" cy="20" r="5" fill="#6FCB8A"/><rect x="76" y="8" width="180" height="24" rx="12" fill="#EEF1F4"/><text x="90" y="25" font-size="14" font-weight="600" fill="#536273">{addr}</text>'
            f'<image href="{IMG}/clients/{key}.webp" x="24" y="60" height="30" width="{131 if tada else 77}"/>'
            f'<g font-size="{size}" font-weight="800"><text x="24" y="142" fill="#1B1F2C">{h1}</text><text x="24" y="{142 + round(size * 1.3)}" fill="{accent}">{h2}</text></g><text x="24" y="216" font-size="16" font-weight="500" fill="#536273">{line}</text>'
            f'<rect x="24" y="236" width="{w1}" height="36" rx="18" fill="{main}"/><text x="{24 + w1 / 2:g}" y="259" text-anchor="middle" font-size="14.5" font-weight="700" fill="{on}">{b1}</text>'
            f'<rect x="{32 + w1}" y="236" width="{w2}" height="36" rx="18" fill="#fff" stroke="{main}" stroke-width="1.5"/><text x="{32 + w1 + w2 / 2:g}" y="259" text-anchor="middle" font-size="14.5" font-weight="700" fill="{main}">{b2}</text>'
            f'<rect x="293" y="71" width="162" height="280" rx="26" fill="#0B0F17"/>{screen}</svg>')


def v_cms(label, excel, check, edit, site, btn):
    """Business systems card: a content management system (CMS). Excel export and import (Yufan wants both clear), a list of changes
    to confirm, editing a product, and the updated website. Redrawn at Yufan's request from a client's admin, with invented stores and numbers; always carries the demo tag."""
    def scr(k, title, note, inner):
        on = f' data-k="{k}"' if k else ''
        return (f'<svg viewBox="0 0 320 180" aria-hidden="true"{on} font-size="14" font-family="inherit"><rect width="320" height="180" fill="#F4F6F8"/>'
                f'<text x="24" y="32" font-size="18" font-weight="700" fill="#192630">{title}</text><text x="296" y="32" text-anchor="end" font-weight="700" fill="#A3441A">{note}</text>{inner}</svg>')
    halves = ''.join(f'<rect x="{x}" y="48" width="131" height="91" rx="10" fill="#fff" stroke="#E1E6EB"/><g transform="translate({x + 14} 59)"><path d="M0 0h17l8 8v24H0z" fill="#E3F3E8" stroke="#1F6B3E" stroke-width="1.5" stroke-linejoin="round"/>'
                     f'<path d="m7 13 11 14m0-14L7 27" stroke="#1F6B3E" stroke-width="2.4" stroke-linecap="round"/></g><path d="{arrow}" transform="translate({x + 58} 62)" fill="none" stroke="#BC4A17" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
                     f'<text x="{x + 14}" y="112" font-size="16" font-weight="700" fill="#192630">{a}</text><text x="{x + 14}" y="130" font-size="12.5" font-weight="600" fill="#536273">{b}</text>'
                     for x, arrow, (a, b) in zip((24, 165), ('M10 0v24M1 15l9 9 9-9', 'M10 24V0M1 9l9-9 9 9'), excel[2]))
    form = ''.join(f'<text x="24" y="{y + 19}" font-weight="600" fill="#536273">{a}</text><rect x="104" y="{y}" width="192" height="27" rx="7" fill="#fff" stroke="#C6D0DA"/><text x="115" y="{y + 19}" font-weight="600" fill="#192630">{b}</text>'
                   for y, (a, b) in zip((48, 80), edit[2])) + f'<rect x="104" y="113" width="80" height="27" rx="7" fill="#BC4A17"/><text x="144" y="131.5" text-anchor="middle" font-weight="700" fill="#fff">{edit[3]}</text>'
    rows = ''.join(f'<rect x="24" y="{y}" width="272" height="27" rx="7" fill="#fff" stroke="#E1E6EB"/><text x="34" y="{y + 19}" font-weight="600" fill="#192630">{a}</text>'
                   f'<rect x="212" y="{y + 3.5}" width="78" height="20" rx="10" fill="{bg}"/><text x="251" y="{y + 18}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{fg}">{b}</text>'
                   for y, (a, b, bg, fg) in zip((48, 80, 112), check[2]))
    page = ('<rect x="24" y="46" width="272" height="96" rx="9" fill="#fff" stroke="#C6D0DA"/><path d="M24 64V55a9 9 0 0 1 9-9h254a9 9 0 0 1 9 9v9z" fill="#192630"/>'
            '<g fill="#8A98A6"><circle cx="36" cy="55" r="3"/><circle cx="46" cy="55" r="3"/><circle cx="56" cy="55" r="3"/></g>'
            + ''.join((f'<path d="M40 {y - 11}a6 6 0 0 1 6 6c0 4-6 9-6 9s-6-5-6-9a6 6 0 0 1 6-6z" fill="#BC4A17"/>' if y < 132 else f'<path d="M34 {y - 6}h12v8H34zM33 {y - 10}h14v3H33z" fill="#1F6B3E"/>') + f'<text x="54" y="{y}" font-weight="700" fill="#192630">{a}</text><text x="286" y="{y}" text-anchor="end" fill="#536273">{b}</text>'
                      for y, (a, b) in zip((84, 108, 132), site[2])))
    pause, play, replay = btn
    return (f'<div class="sw lt" role="group" aria-label="{label}">{scr(0, *excel[:2], halves)}{scr(1, *check[:2], rows)}{scr(2, *edit[:2], form)}{scr(3, *site[:2], page)}'
            f'<button class="sw-btn" type="button" hidden data-pause="{pause}" data-play="{play}" data-replay="{replay}">{pause}</button></div>')


_B = ('#E4EEFB', '#0A4DA8')
V_CMS = {
 'zh': v_cms('網站內容管理後台（CMS）示意，四個畫面：門市資料用 Excel 匯出和匯入、匯入前先看要改哪些、修改產品後按儲存、網站跟著更新',
             ('門市資料', '用 Excel 一次改完', [('匯出 Excel', '現有資料下載'), ('匯入 Excel', '新資料一次更新')]),
             ('匯入前先確認', '列出要改的內容', [('台北店 營業時間', '修改', *_B), ('台中店 營業時間', '修改', *_B), ('高雄店', '新增', *_A)]),
             ('修改產品', '自己就能改', [('產品名稱', '冬季禮盒'), ('狀態', '上架')], '儲存'),
             ('網站跟著更新', '不用找工程師', [('台北店', '10:00–21:00'), ('高雄店', '10:00–22:00'), ('冬季禮盒', '上架中')]), T['zh']['d_btn']),
 'en': v_cms('Sample content management system (CMS), four screens: export and import store data with Excel, confirm the changes first, edit a product and save, and the website updates',
             ('Store data', 'All in Excel', [('Export', 'Download the list'), ('Import', 'Update in bulk')]),
             ('Confirm first', 'See every change', [('Taipei hours', 'Edited', *_B), ('Taichung hours', 'Edited', *_B), ('Kaohsiung store', 'New', *_A)]),
             ('Edit a product', 'No coding', [('Name', 'Winter gift box'), ('Status', 'Published')], 'Save'),
             ('Website updated', 'Right away', [('Taipei', '10:00–21:00'), ('Kaohsiung', '10:00–22:00'), ('Winter gift box', 'Published')]), T['en']['d_btn']),
}
# by service key, so the cards can be reordered in common.SERVICES
SVC_VIS = {'software': V_SOFT, 'website': ('azw', 640, 400), 'crm': V_CMS, 'system-integration': V_INT, 'ai-solutions': V_CHAT, 'seo-aeo-geo': V_FOUND}
V_INT_ALT = {'zh': '示意圖：五個不同的系統用線連到中間的同一個後台', 'en': 'Illustration: five separate systems connected to one back end in the middle'}
SVC_WEB = {'zh': ('tiva', 960, 600)}  # website card shot per language; en keeps the English site in SVC_VIS

def logo_marquee(ul_attr=''):
    """Client logos drifting left (home and case studies). The hidden second copy makes the loop seamless."""
    li = lambda dup: ''.join(f'<li{" aria-hidden=" + chr(34) + "true" + chr(34) if dup else ""}><img src="{IMG}/clients/{k}.webp" width="{w}" height="{h}" style="--h:{hh}px" alt="{"" if dup else a}" loading="lazy" decoding="async"></li>' for k, w, h, hh, a in LOGOS)
    return f'<div class="logos-mq"><ul{" " + ul_attr if ul_attr else ""}>{li(False)}{li(True)}</ul></div>'


# Home contact extras: the 3 reply steps and the LINE button (home only, so kept out of forms.css)
CONTACT_CSS = """
.reply{list-style:none;margin:20px 0 0;padding:0;display:grid;gap:12px}
.reply li{display:grid;grid-template-columns:32px 1fr;column-gap:12px;align-items:start}
.reply i{grid-row:span 2;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;border:1.5px solid var(--color-brand);color:var(--color-action);font-style:normal;font-weight:750;font-size:14px}
.reply b{font-size:16px;font-weight:700;line-height:1.4;padding-top:4px}
.reply span{font-size:15px;color:var(--color-muted-text);line-height:1.5}
.ct-links{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.contact-g .aside .ct-links .btn{margin-top:0}
.ct-links svg{width:22px;height:22px;flex:none}
.ct-line svg{color:#06A245}
"""


# Sample counts out of 10 questions: (AI, competitor A, competitor B, your company)
RP_AIS = [('ChatGPT', 8, 6, 3), ('Gemini', 7, 5, 0), ('Claude', 6, 7, 0), ('Perplexity', 9, 4, 0)]


def report_demo(t):
    """S02 sample check report: four AIs as buttons (who each one recommends, whether it names you), then what to fix first. The hero asks the
    question; this shows what the customer receives, so keep the two different. The HTML is the finished state on the first AI; motion.js runs
    through the four AIs and lets visitors pick one."""
    r = t['rp']
    pause, play, replay = t['d_btn']
    line = lambda ai, you: (r['yes'] if you else r['no']).format(ai=ai, n=you)
    data = html.escape(json.dumps(dict(ais=[[*x[1:], line(x[0], x[3])] for x in RP_AIS], wait=r['wait'], num=r['num']), ensure_ascii=False, separators=(',', ':')))
    tabs = ''.join(f'<button type="button" class="rp-tab {"yes" if x[3] else "no"}" aria-pressed="{"false" if i > 1 else "true"}"><i data-k="{i}" aria-hidden="true">{"✓" if x[3] else "✕"}</i>{x[0]}</button>'
                   for i, x in enumerate(RP_AIS, 1))
    bars = ''.join(f'<li class="{c}"><span>{r[c]}</span><span class="rp-v"><i style="width:{v * 10}%"></i><b>{r["num"].format(n=v)}</b></span></li>'
                   for c, v in zip(('a', 'b', 'you'), RP_AIS[0][1:]))
    fix = ''.join(f'<li data-k="{i}">{f}</li>' for i, f in enumerate(r['fix'], 5))
    return (f'<p class="sr-only">{t["d_sr"]}</p><div class="rp" data-rp="{data}">'
            f'<div class="rp-top"><span>{r["top"]}</span><small>{r["co"]}</small><button class="rp-btn" type="button" hidden data-pause="{pause}" data-play="{play}" data-replay="{replay}">{pause}</button></div>'
            f'<div class="rp-body"><div><p class="rp-h">{r["h1"]}</p><p class="rp-s">{r["sub"]}</p>'
            f'<div class="rp-tabs" role="group" aria-label="{r["tabs"]}">{tabs}</div><ul class="rp-bars">{bars}</ul>'
            f'<p class="rp-say {"yes" if RP_AIS[0][3] else "no"}">{line(RP_AIS[0][0], RP_AIS[0][3])}</p><p class="rp-s">{r["plan"]}</p></div>'
            f'<div class="rp-fix"><p class="rp-h">{r["h2"]}</p><ol>{fix}</ol></div></div></div>')


# S03 cards: the customer's question; S05 cards: problem / what we did / now
WORK_CSS = '''
.svc .q{font-size:17px;font-weight:700;line-height:1.5;margin-top:14px;color:var(--color-text)}
.svc .q+.d{margin-top:6px}
.case dl{margin:12px 0 0;display:grid;gap:10px}
.case dl div{display:grid;grid-template-columns:auto 1fr;gap:12px;font-size:16px;line-height:1.65}
.case dt{font-weight:700;color:var(--color-text);white-space:nowrap}
.case dd{margin:0;color:var(--color-muted-text)}
html[lang="en"] .case dl div{grid-template-columns:1fr;gap:0}
@media (min-width:768px){.work-grid li:first-child .case .vis{aspect-ratio:auto;min-height:420px}.work-grid li:first-child .case .vis img{position:absolute;inset:0}}
.work-grid li:not(:first-child) .case{display:flex;flex-direction:column}
.work-grid li:not(:first-child) .body{flex:1;justify-content:flex-start}
.work-grid li:not(:first-child) .go{margin-top:auto;padding-top:14px}
'''


def hero_demo(t):
    """S01 pictures: is AI recommending you / AI answers your customer. Finished state in the HTML; motion.js replays [data-k] in order."""
    r, c = t['hx_rec'], t['hx_chat']
    pause, play, replay = t['d_btn']
    rows = ''.join(f'<li><span class="hx-ai">{n}</span><span class="hx-st"><span class="hx-res {k}" data-k="{i}"><i>{m}</i>{r[k]}</span><span class="hx-wait">{r["wait"]}…</span></span></li>'
                   for i, (n, k, m) in enumerate([('ChatGPT', 'yes', '✓'), ('Gemini', 'yes', '✓'), ('Claude', 'no', '✕')], 1))
    return (f'<p class="sr-only">{t["hx_sr"]}</p><div class="hx-g" aria-hidden="true">'
            f'<div class="hx-c"><p class="hx-h">{r["h"]}</p><p class="hx-q">{r["ask"]}<b>{r["q"]}</b></p><ul>{rows}</ul>'
            f'<div class="hx-sum" data-k="4"><p>{r["sum"]}</p><p>{r["next"]}</p></div></div>'
            f'<div class="hx-c hx-p"><p class="hx-h">{c["h"]}</p><div class="hx-chat"><p class="hx-top"><span>{c["top"]}</span><small>{c["on"]}</small></p>'
            f'<p class="hx-m me">{c["m1"]}</p><p class="hx-m ai" data-k="5">{c["m2"]}</p><p class="hx-m me" data-k="6">{c["m3"]}</p>'
            f'<p class="hx-ok" data-k="7"><b>✓ {c["ok"]}</b>{c["okd"]}</p></div></div></div>'
            f'<figcaption><span class="demo-tag">{t["hv_note"]}</span><button class="hx-btn" type="button" hidden data-pause="{pause}" data-play="{play}" data-replay="{replay}">{pause}</button></figcaption>')


def render(lang):
    t = {**NAV[lang], **T[lang]}
    zh = lang == 'zh'
    other = 'en' if zh else 'zh'
    path, other_path = href(lang, 'home'), href(other, 'home')
    contact = href(lang, 'contact')
    check = href(lang, 'ai-visibility-engine', 'check')
    engine = href(lang, 'ai-visibility-engine')
    about = href(lang, 'about')
    cases_href = href(lang, 'case-studies')
    products_href = href(lang, 'products')
    ins_hub = href(lang, 'ai-search')
    css = minify_css(read('home.css') + read('forms.css') + CONTACT_CSS + SW_CSS + WORK_CSS + KW_CSS + ".sec .art img{aspect-ratio:16/9}" + read('motion.css'))

    # S01
    entries = ''.join(f'<a class="entry" href="{h}"><span class="ic">{i}</span><span>{n}</span><span class="arr" aria-hidden="true">→</span></a>' for n, h, i in t['entries'])
    s01 = f'''<section class="hero dark" aria-labelledby="h1">
  <div class="wrap">
    <div class="hero-g">
      <div>
        <p class="kicker">{t['kicker']}</p>
        <h1 id="h1">{t['h1']}</h1>
        <p class="sub">{t['sub']}</p>
        <div class="btns">{btn(*QUICK_CHECK) + line_link(lang, label='免費檢測 AI 推薦') if zh else ''}<a class="btn {'btn-ghost' if zh else 'btn-primary'}" href="{contact}">{t['b_proj']} {ARR}</a><a class="btn btn-ghost" href="#services" data-focus="services-h">{t['b_svc']}</a></div>
      </div>
      <figure class="hx">
        {hero_demo(t)}
      </figure>
    </div>
    <nav class="entries" aria-label="{t['n_svc']}">{entries}</nav>
  </div>
</section>'''

    # S02
    feats = ''.join(f'<li>{CHECK}<span>{f}</span></li>' for f in t['e_feats'])
    s02 = f'''<section class="sec muted" id="ai-engine" aria-labelledby="eng-h">
  <div class="wrap eng">
    <div class="rv">
      <span class="tag-f">{t['e_tag']}</span>
      <h2 class="h2" id="eng-h">{t['e_h2']}</h2>
      <p class="q">{t['e_q']}</p>
      <p class="desc">{t['e_desc']}</p>
      <ul class="feats">{feats}</ul>
      <div class="btns"><a class="btn btn-primary" href="{check}">{t['e_b1']} {ARR}</a><a class="btn btn-ghost" href="{engine}">{t['e_b2']}</a></div>
    </div>
    <figure class="rv">
      {report_demo(t)}
      <figcaption class="rp-note">{t['d_note']}</figcaption>
    </figure>
  </div>
</section>'''

    # S03
    cards = []
    for key, sid, name, en, d, pts in SERVICES[lang]:
        vis = SVC_VIS[key]
        q, d = t['s_qa'][key]
        hr = href(lang, key)
        if isinstance(vis, tuple):
            f, w, h = SVC_WEB.get(lang, vis) if key == 'website' else vis
            v = img(f'{W}/{f}-card.webp', w, h, t['v_web'], sizes='(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 400px')
        elif isinstance(vis, dict):
            v = vis[lang] + f'<span class="demo-tag">{t["demo"]}</span>'
        else:
            v = vis.replace('aria-hidden="true"', f'role="img" aria-label="{V_INT_ALT[lang]}"', 1)
        en_line = f'<p class="en" lang="en">{en}</p>' if en else ''
        cards.append(f'<li class="rv" id="{sid}"><article class="svc"><div class="vis">{v}</div><div class="body"><h3>{name}</h3>{en_line}<p class="q">{q}</p><p class="d">{d}</p><p class="pts">{pts}</p>'
                     f'<a class="tlink" href="{hr}" aria-label="{t["s_cta"]}：{name}">{t["s_cta"]} {ARR}</a></div></article></li>' if zh else
                     f'<li class="rv" id="{sid}"><article class="svc"><div class="vis">{v}</div><div class="body"><h3>{name}</h3><p class="q">{q}</p><p class="d">{d}</p><p class="pts">{pts}</p>'
                     f'<a class="tlink" href="{hr}" aria-label="{t["s_cta"]}: {name}">{t["s_cta"]} {ARR}</a></div></article></li>')
    s03 = f'''<section class="sec" id="services" aria-labelledby="services-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="services-h" tabindex="-1">{t['s_h2']}</h2><p class="lede">{t['s_lede']}</p></div>
    <ul class="svc-grid">{''.join(cards)}</ul>
  </div>
</section>'''

    # S03b keywords first, then pages (keyword_method.py; also on /website/)
    s03b = keyword_section(lang, f'<a class="btn btn-primary" href="{href(lang, "website")}">{t["kw_cta"]} {ARR}</a>')

    # S04
    pv = [v[lang] + f'<span class="demo-tag">{t["demo"]}</span>' for v in (V_ENG, V_TALLY, V_TADA)]
    # Tally and Tadapop logos are wordmarks that already spell the name, so the logo is the heading (alt = name).
    pmark = [f'<span class="mk">{MARK}</span>', ('tally', 338), ('tadapop', 576)]
    prods = ''
    for i, ((n, d, hr, _), v, mk) in enumerate(zip(t['prods'], pv, pmark)):
        hr = url(lang, hr)
        flag = f'<span class="flag">{t["p_flag"]}</span>' if i == 0 else ''
        sep = '：' if zh else ': '
        nm = f'{mk}<h3>{n}</h3>' if i == 0 else f'<h3 class="logo-h"><img src="{IMG}/clients/{mk[0]}.webp" width="{mk[1]}" height="132" alt="{n}" loading="lazy" decoding="async"></h3>'
        q, d, use, asof = t['prod_more'].get(n, ('', d, '', ''))
        q = f'<p class="q">{q}</p>' if q else ''
        use = f'<p class="use"><b>{use}</b><small>{asof}</small></p>' if use else ''
        prods += (f'<li class="rv"><article class="prod{" feat" if i == 0 else ""}"><div class="vis">{v}</div><div class="body"><div class="nm">{nm}{flag}</div>{q}<p>{d}</p>{use}'
                  f'<a class="tlink" href="{hr}"{ext(hr)} aria-label="{t["p_cta"]}{sep}{n}">{t["p_cta"]} {ARR}</a></div></article></li>')
    s04 = f'''<section class="sec muted" id="products" aria-labelledby="prod-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="prod-h">{t['p_h2']}</h2><p class="lede">{t['p_lede']}</p></div>
    <ul class="prod-grid">{prods}</ul>
    <div class="sec-foot"><a class="btn btn-ghost" href="{products_href}">{t['p_all_cta']} {ARR}</a></div>
  </div>
</section>'''

    # S05
    cs = ''
    for i, (cat, n, d, hr, key, alt) in enumerate(t['cases']):
        hr = url(lang, hr)
        go = t['w_go_int'] if key == 'con' else t['w_go']
        tag = f'<span class="demo-tag">{t["demo"]}</span>' if key == 'con' else ''
        src = f'{W}/{key}-desktop.webp' if i == 0 else f'{W}/{key}-card.webp'
        wh = (1200, 750) if i == 0 else (640, 400)
        srcset = f"{W}/{key}-card.webp 640w, {W}/{key}-desktop.webp 1200w"
        story = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in zip(t['w_labs'], d))
        cs += (f'<li class="rv"><a class="case" href="{hr}"{ext(hr)}><div class="vis">{img(src, *wh, alt, srcset=srcset, sizes="(max-width: 767px) 92vw, 640px" if srcset else None)}{tag}</div>'
               f'<div class="body"><span class="cat">{cat}</span><h3>{n}</h3><dl>{story}</dl><span class="go">{go} {ARR}</span></div></a></li>')
    s05 = f'''<section class="sec" id="work" aria-labelledby="work-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="work-h">{t['w_h2']}</h2><p class="lede">{t['w_lede']}</p></div>
    <ul class="work-grid">{cs}</ul>
    <div class="sec-foot"><a class="btn btn-ghost" href="{cases_href}">{t['w_cta']} {ARR}</a></div>
    <div class="logos"><p id="logos-h">{t['logos_lab']}</p>{logo_marquee('aria-labelledby="logos-h"')}</div>
  </div>
</section>'''

    # S06
    whys = ''.join(f'<li class="rv">{i}<h3>{h}</h3><p>{p}</p></li>' for i, (_, h, p) in zip(why_pics(lang), t['whys']))
    nums = ''.join(f'<li><span><b>{n}</b>{u}</span><h3>{a}</h3><p>{b}</p></li>' for n, u, a, b in t['why_nums'])
    th, tp, tl = t['why_track']
    track = ''.join(f'<li>{x}</li>' for x in tl)
    s06 = f'''<section class="sec muted" id="why-us" aria-labelledby="why-h">
  <div class="wrap why">
    <div class="rv"><h2 class="h2" id="why-h">{t['why_h2']}</h2><p class="lede">{t['why_lede']}</p><ul class="why-nums">{nums}</ul><div class="btns"><a class="btn btn-ghost" href="{about}">{t['why_cta']} {ARR}</a></div></div>
    <div><div class="why-track rv"><h3>{th}</h3><p>{tp}</p><ol>{track}</ol></div><ul class="why-list">{whys}</ul></div>
  </div>
</section>'''

    # S07
    stp = ''.join(f'<li><h3>{h}{f"<span class=en lang=en>{en}</span>" if en else ""}</h3><p>{p}</p></li>' for h, en, p in t['steps'])
    s07 = f'''<section class="sec" id="process" aria-labelledby="proc-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="proc-h">{t['pr_h2']}</h2></div>
    <ol class="steps rv">{stp}</ol>
  </div>
</section>'''

    # S08
    arts = ''.join(f'<li class="rv"><a class="art" href="{url(lang, hr)}">{art.img(url(lang, hr), "ai-search", lang)}'
                   f'<div class="body"><p class="meta"><b>{cat}</b><time datetime="{iso}">{dt}</time></p><h3>{h}</h3></div></a></li>'
                   for cat, h, hr, k, iso, dt, alt in t['arts'])
    s08 = f'''<section class="sec muted" id="insights" aria-labelledby="ins-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="ins-h">{t['ins_h2']}</h2></div>
    <ul class="ins-grid">{arts}</ul>
    <div class="sec-foot"><a class="btn btn-ghost" href="{ins_hub}">{t['ins_cta']} {ARR}</a></div>
  </div>
</section>'''

    # S09
    s09 = dual_cta(lang)  # common.py; same pair is reused on inner pages

    # S10 project form (target of every 聯絡我們 / 預約專案諮詢 link: href(lang, 'contact') -> /new/#contact)
    # live home: the 3 "what happens next" steps, then LINE next to the email (Messenger removed until Meta app review passes)
    steps_html = ''.join(f'<li><i aria-hidden="true">{i}</i><b>{h}</b><span>{p}</span></li>' for i, (h, p) in enumerate(t['c_steps'], 1))
    links = (f'<p class="ct-links"><a class="btn btn-ghost ct-line" href="{LINE_URL}" target="_blank" rel="noopener">{LINE_ICON}{t["c_line"]}</a></p>')
    s10 = project_form(lang, t['c_h2'], t['c_intro'], None, t['c_ph'], links=links,
                       note=f'<ol class="reply">{steps_html}</ol><p class="note-s">{t["c_note"].format(check=check)}</p>')

    body = '\n'.join([s01, s02, s03, s03b, s04, s05, s06, s07, s08, s09, s10])
    return document(lang, path=path, other_path=other_path, title=t['title'], desc=t['desc'], css=css, body=body,
                    js=read('home.js') + '\n' + read('motion.js') + '\n' + read('forms.js'),
                    ld={'@context': 'https://schema.org', '@graph': [org_ld(lang)] + site_ld(lang, path, t['title'], t['desc'])})
    # No FAQPage here: the old home's FAQ is not shown on /new/ (it moves to /new/about/, which carries its own FAQPage).
