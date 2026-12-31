"""/new/website/ and /en/new/website/: 網站設計與數位平台 / Web & Digital Platforms (spec 5).
Copy reused from the live page (scripts/v2/bodies/{zh,en}/website.html) and the CMS line from /crm/.
Hero and first work card: the Travis Bradberry site (Yufan, 2026-12-25; alt and caption from the live page).
"""
from common import *
from home import site_pic
from pics import pics
from keyword_method import CSS as KW_CSS, keyword_section

SLUG = 'website'

C = {
 'zh': dict(
  title='台北網站設計公司：企業網站設計、網站改版、多語言網站｜夏裕科技',
  desc='夏裕科技是台北的網站設計公司，提供公司網站設計、網站改版、多語言網站、網站後台與維護。先出設計稿給您確認再開發，上線就做好 SEO 基本設定。作品都還在線上，可以直接點開看。',
  crumbs=['服務與解決方案', '網站設計與數位平台'],
  h1='台北網站設計與網站改版', svc='網站設計與數位平台', en='Web & Digital Platforms',
  sub='讓您的網站不只好看，也真正發揮效益。',
  lede='夏裕科技是台北的網站設計公司，幫企業做公司網站設計、網站改版、多語言網站和網站後台。先確認設計稿再開發，依專案報價；建置時就做好 SEO 基本設定，讓更多有需求的客戶找到您。',
  fit_h2='適合這些情況',
  fit=['還沒有網站，或網站太舊。', '手機上不好讀、速度慢、自己改不動。', '要服務海外客戶，需要中英文網站。', '網站內容常常要更新，想讓員工自己改。'],
  items_after=('需要會員登入、預約等功能時，搭配客製化軟體開發', '@software'),
  cta1='洽詢網站建置服務', cta2='預約免費諮詢',
  hero_alt='Travis Bradberry 博士的網站首頁：新書 The New Emotional Intelligence 的介紹與訂閱欄，由夏裕科技設計建置',
  hero_cap='我們做的網站：Travis Bradberry 個人網站',
  items_h2='服務項目', items_lede='新網站、改版、多語言與後台，上線後也有人顧。',
  items=[
   dict(icon='web', h='企業網站建置', p='依照品牌形象與服務需求，設計適合的企業網站，清楚呈現產品、服務及聯絡資訊。'),
   dict(icon='refresh', h='網站改版', p='改善老舊網站的設計、速度、行動裝置體驗及管理方式。'),
   dict(icon='lang', h='多語言網站', p='建置中英文及其他語言版本，協助企業服務不同市場。'),
   dict(icon='edit', h='網站後台（CMS）', p='Banner、最新消息、商品、門市據點和 SEO 設定，員工登入就能更新，不用每次找工程師。', link=('了解企業系統與 CRM', '@crm')),
   dict(icon='search', h='SEO 搜尋優化', p='改善網站架構、內容與搜尋關鍵字，提升網站在 Google 等搜尋引擎的能見度。上線就讀得到：結構化資料、llms.txt、AI 爬蟲設定。', link=('SEO 優化服務', '@seo')),
   dict(icon='tool', h='網站維護', p='提供網站更新、功能調整與技術維護服務。'),
  ],
  work_h2='網站作品', work_lede='以下是我們設計建置、目前仍在線上的網站。點開可以直接看。',
  work=[
   dict(key='tb', cat='客戶專案・網站', name='Travis Bradberry', desc='暢銷書《Emotional Intelligence 2.0》共同作者 Travis Bradberry 博士的新書官網，含電子報訂閱。', alt='Travis Bradberry 博士新書官網首頁', url='https://www.travisbradberry.com/', go='查看網站'),
   dict(key='tiva', cat='客戶專案・網站', name='台灣智匯願景協會 TIVA', desc='推動健康、教育與環境永續的公益社團法人官網。', alt='台灣智匯願景協會 TIVA 官網首頁', url='https://www.tiva-esg.org/', go='查看網站'),
   dict(key='jean', cat='客戶專案・網站', name='Jeanify（Jean Riley）', desc='聖地牙哥房地產經紀人網站。', alt='Jeanify：聖地牙哥房地產經紀人 Jean Riley 的網站', url='https://www.soldbyjean.com/', go='查看網站'),
   dict(key='azw', cat='網站作品', name='Azure Waves Realty', desc='聖地牙哥物業管理公司網站。', alt='Azure Waves Realty：聖地牙哥物業管理公司網站', url='https://www.azwrealty.com/', go='查看網站'),
   dict(key='shx', cat='網站作品', name='SHX 夏裕企業顧問', desc='ESG 企業訓練網站。', alt='SHX 夏裕企業顧問：ESG 企業訓練網站', url='https://www.shxtraining.com/', go='查看網站'),
   dict(key='tadapop', cat='自有產品・官網', name='Tadapop', desc='習慣挑戰 App 官網（中英文）。', alt='Tadapop：和朋友一起養成習慣的 App 官網', url=TADAPOP_URL, go='查看網站'),
   dict(key='tally', cat='自有產品・官網', name='Tally', desc='計時與請款 App 官網（中英文）。', alt='Tally：律師與顧問的計時與請款 App 官網', url=TALLY_URL, go='查看網站'),
  ],
  work_more=('看全部客戶案例', '@case-studies'),
  steps_h2='網站怎麼做：從需求到上線',
  steps=[
   ('需求與內容', 'Content', '了解您的服務與客戶，用關鍵字選出優化目標，再整理頁面架構與文案方向。'),
   ('設計稿確認', 'Design', '先出設計稿給您確認版面與風格，確認後才開始開發。'),
   ('開發與 SEO 設定', 'Build & SEO', '建置網站，同時設定標題、描述、網站地圖與結構化資料。'),
   ('測試與上線', 'Launch', '手機與電腦都測過，檢查 PageSpeed 速度，提交 sitemap 與 Google Search Console。'),
   ('上線後維護', 'Care', '依需求協助內容更新、功能調整與技術維護。'),
  ],
  note_txt='每一頁該放什麼、照什麼順序？請看網站頁面設計指南。正在比較廠商？請看網站設計公司怎麼選。',
  note_links=[('網站頁面設計指南', '@page-design'), ('網站設計公司怎麼選', '@web-design-company'), ('想讓 AI 也推薦您？看 AI SEO 與數位成長', '@seo-aeo-geo')],
  choose_h2='台北網站設計公司怎麼挑？先問這 5 個問題',
  choose_lede='比較台北的網站設計公司，先問清楚：報價怎麼算、改版和多語言做不做、SEO 和 AI 搜尋有沒有包含、後台能不能自己改、上線後誰維護。下面是夏裕科技的回答。',
  choose=[
   dict(icon='coin', h='報價怎麼算？', p='依專案報價。我們先了解網站規模、頁數、語言與功能需求，確認範圍後再提供報價與時程；設計稿經您確認後才開始開發。'),
   dict(icon='lang', h='只做改版、或要中英文網站，可以嗎？', p='可以。現有網站可以只改版設計、速度、手機體驗和管理方式；也可以建置中英文及其他語言版本。'),
   dict(icon='search', h='SEO 和 AI 搜尋有包含嗎？', p='基本 SEO 包含在建置裡：頁面架構、標題與描述、網站地圖和結構化資料，加上 llms.txt 與 AI 爬蟲設定。想讓 ChatGPT、Gemini 主動推薦您，是另外的 AI SEO 服務。', link=('了解 AI SEO', '@seo-aeo-geo')),
   dict(icon='edit', h='網站後台能自己修改嗎？', p='可以。需要時我們建置網站後台（CMS），Banner、最新消息、商品、門市據點和 SEO 設定，員工登入就能更新。', link=('了解企業系統與 CRM', '@crm')),
   dict(icon='eye', h='作品看得到嗎？上線後誰維護？', p='上面的網站作品都還在線上，點開就能看。上線後我們提供內容更新、功能調整與技術維護。'),
  ],
  choose_more=('完整的比較清單：網站設計公司怎麼選', '@web-design-company'),
  faq=[
   ('找網站設計公司前，要先準備什麼？', '先想好三件事：網站要讓客人做什麼（詢問、預約或購買）、主要介紹哪些服務，以及需要哪些語言和功能。再找一兩個您喜歡的網站當參考。文案和照片還沒齊也沒關係，第一步我們會一起整理頁面架構與文案方向。'),
   ('台北有推薦的網站設計業者嗎？', '先比較三件事：作品是不是還在線上、網域和網站檔案歸誰、報價有沒有寫清楚頁數與維護。夏裕科技是台北的網站設計公司，適合需要中英文網站、網站後台或 SEO 基本設定的企業，作品可以直接點開看。'),
   ('網站要放哪些頁面，怎麼決定？', '先用關鍵字選出優化目標。我們列出每個主題下客人會搜尋的關鍵字，比較每月搜尋量，也看和您的生意有沒有關係，選出網站最該回答的問題並請您確認，再照這些目標規劃頁面。'),
   ('公司網站要客製，還是用模板比較好？', '頁數少、內容單純、預算有限，用網站平台的模板自己做就可以。需要多語言、預約、會員、網站後台，或要串接其他系統，比較適合客製。'),
   ('用 AI 做網站設計，跟傳統做法有什麼不同？', 'AI 工具可以加快草稿和程式開發，但頁面要回答客人什麼問題、內容對不對、手機好不好用，還是要有人判斷和測試。我們運用 AI 工具提升效率，設計稿由您確認，並由工程師審查與測試。'),
   ('可以只做網站改版，不重新開發嗎？', '可以。我們改善老舊網站的設計、速度、行動裝置體驗及管理方式，依現況建議要改版的部分。'),
   ('網站建置怎麼報價？', '依專案報價。我們先了解網站規模、頁數、語言與功能需求，確認範圍後再提供報價與時程。'),
   ('做好的網站，Google 和 AI 找得到嗎？', '我們建置時就加入基本 SEO：清楚的頁面架構、標題與描述、網站地圖與結構化資料，讓 Google 與 AI 更容易讀懂網站內容。'),
   ('有做中英文或多語言網站嗎？', '有。我們建置中英文及其他語言版本，協助企業服務不同市場。'),
   ('網站上線後可以協助維護嗎？', '可以。我們提供網站更新、功能調整與技術維護服務。'),
   ('網站做好後，可以自己修改內容嗎？', '可以。需要時我們建置網站後台（CMS），Banner、最新消息、商品、門市據點和 SEO 設定，員工登入就能更新，不用每次找工程師。'),
  ],
  form_h2='想建立新網站，或改版現有網站？',
  form_intro='告訴我們網站現況、想改善的地方與希望的時程，我們將於 1–2 個工作天內回覆。',
  form_ph='您的網站網址或現況、想解決的問題、希望的時程',
 ),
 'en': dict(
  title='Website Design & SEO in Taipei | Ship to Live',
  desc='Website design and development in Taipei: company sites, redesigns, SEO, multilingual sites and maintenance, built to bring in customers. Based in Taipei, serving Taiwan, Europe and North America.',
  crumbs=['Services & Solutions', 'Web & Digital Platforms'],
  h1='Website Design & Redesign in Taipei', svc='Web & Digital Platforms', en='',
  sub='A website that looks good and actually works for your business.',
  lede='Ship to Live is a web design company in Taipei. We build company websites, redesigns, multilingual sites and website admin panels. You approve the design before development starts, every project is quoted on its scope, and basic SEO is built in so more of the right customers find you.',
  fit_h2='When it fits',
  fit=['No website yet, or an old one.', 'Hard to read on phones, slow, and hard to edit.', 'You serve overseas customers and need Chinese and English.', 'Content changes often and your team wants to update it themselves.'],
  items_after=('Need member logins or booking? Pair it with custom software development', '@software'),
  cta1='Discuss your website', cta2='Book a free consultation',
  hero_alt='Home page of Dr. Travis Bradberry’s website, with the book The New Emotional Intelligence and a sign-up box, designed and built by Ship to Live',
  hero_cap='A site we built: the Travis Bradberry website',
  items_h2='What we do', items_lede='New sites, redesigns, multilingual sites and an admin your team can use, with care after launch.',
  items=[
   dict(icon='web', h='Company websites', p='A site designed around your brand and services that clearly presents what you offer and how to reach you.'),
   dict(icon='refresh', h='Website redesigns', p='Better design, speed, mobile experience and easier editing for an aging site.'),
   dict(icon='lang', h='Multilingual websites', p='Chinese, English and other language versions so you can serve different markets.'),
   dict(icon='edit', h='Website admin (CMS)', p='Your team logs in and updates banners, news, products, store locations and SEO settings. No developer ticket needed.', link=('About Business Systems & CRM', '@crm')),
   dict(icon='search', h='SEO', p='Improve site structure, content and keywords so you show up more on Google and other search engines. Readable by AI from day one: structured data, llms.txt and AI crawler access.', link=('SEO services', '@seo')),
   dict(icon='tool', h='Website maintenance', p='Content updates, feature changes and technical maintenance.'),
  ],
  work_h2='Websites we built', work_lede='Live sites we designed and built. Open any of them to look around.',
  work=[
   dict(key='tb', cat='Client project · Website', name='Travis Bradberry', desc='Book site for Dr. Travis Bradberry, coauthor of the bestseller Emotional Intelligence 2.0, with newsletter sign-up.', alt="Home page of Dr. Travis Bradberry's book site", url='https://www.travisbradberry.com/', go='Visit website'),
   dict(key='tiva', cat='Client project · Website', name='TIVA (Taiwan Intelligence and Vision Association)', desc='Chinese-language website for a Taiwanese nonprofit that promotes health, education and sustainability.', alt='Home page of the Taiwan Intelligence and Vision Association website', url='https://www.tiva-esg.org/', go='Visit website'),
   dict(key='jean', cat='Client project · Website', name='Jeanify (Jean Riley)', desc='San Diego real estate website.', alt='Jeanify: website of San Diego Realtor Jean Riley', url='https://www.soldbyjean.com/', go='Visit website'),
   dict(key='azw', cat='Website', name='Azure Waves Realty', desc='San Diego property management website.', alt='Azure Waves Realty: San Diego property management website', url='https://www.azwrealty.com/', go='Visit website'),
   dict(key='shx', cat='Website', name='SHX Corporate Consulting', desc='ESG corporate training website.', alt='SHX Corporate Consulting: ESG corporate training website', url='https://www.shxtraining.com/', go='Visit website'),
   dict(key='tadapop', cat='Our product · Website', name='Tadapop', desc='Habit challenge app website.', alt='Tadapop: website of a habit app you use with friends', url=TADAPOP_URL, go='Visit website'),
   dict(key='tally', cat='Our product · Website', name='Tally', desc='Time tracking and invoicing app website.', alt='Tally: website of a time tracking and invoicing app for lawyers and consultants', url=TALLY_URL, go='Visit website'),
  ],
  work_more=('View all case studies', '@case-studies'),
  steps_h2='How we build your website',
  steps=[
   ('Needs and content', '', 'We learn your services and customers, choose targets from keywords, then plan the page structure and copy.'),
   ('Design approval', '', 'You review and approve the design before any development starts.'),
   ('Build and SEO setup', '', 'We build the site and set up titles, descriptions, the sitemap and structured data.'),
   ('Test and launch', '', 'Tested on phone and desktop, checked with PageSpeed, and submitted to Google Search Console.'),
   ('Ongoing care', '', 'Content updates, feature changes and technical maintenance as you need them.'),
  ],
  note_txt='What should each page include, and in what order? Read our website page design guide. Comparing companies? Read how to choose a web design company.',
  note_links=[('Website page design guide', '@page-design'), ('How to choose a web design company', '@web-design-company'), ('Want AI to recommend you too? See AI SEO & Digital Growth', '@seo-aeo-geo')],
  choose_h2='Choosing a web design company in Taipei? Ask these 5 questions',
  choose_lede='When you compare web design companies in Taipei, ask how they price, whether they do redesigns and multilingual sites, whether SEO and AI search are included, whether your team can edit the site, and who looks after it after launch. Here are our answers.',
  choose=[
   dict(icon='coin', h='How is the price worked out?', p='We quote per project. We first look at the size of the site, the number of pages, languages and features, then send a quote and timeline once the scope is agreed. Development starts only after you approve the design.'),
   dict(icon='lang', h='Can you just redesign our site, or build it in Chinese and English?', p='Yes. We can redesign an existing site (design, speed, mobile experience and editing), and we build Chinese, English and other language versions.'),
   dict(icon='search', h='Are SEO and AI search included?', p='Basic SEO is part of every build: page structure, titles and descriptions, a sitemap and structured data, plus llms.txt and AI crawler access. Getting ChatGPT and Gemini to recommend you is a separate AI SEO service.', link=('About AI SEO', '@seo-aeo-geo')),
   dict(icon='edit', h='Can we edit the site ourselves?', p='Yes. When you need it, we build an admin (CMS) where your team logs in and updates banners, news, products, store locations and SEO settings.', link=('About Business Systems & CRM', '@crm')),
   dict(icon='eye', h='Can we see your work, and who maintains the site after launch?', p='The sites above are all live; open any of them. After launch we handle content updates, feature changes and technical maintenance.'),
  ],
  choose_more=('The full checklist: how to choose a web design company', '@web-design-company'),
  faq=[
   ('What should I prepare before contacting a web design company?', 'Three things: what visitors should do on the site (inquire, book or buy), which services matter most, and which languages and features you need. One or two sites you like also help. Copy and photos can come later; we plan the page structure and copy direction together in the first step.'),
   ('How do you decide which pages a website needs?', 'We choose targets from keywords first. We list the keywords customers search for under each topic, compare monthly searches and fit with your business, choose the questions your website most needs to answer, and confirm them with you. Then we plan the pages around those targets.'),
   ('Custom design or a template?', 'A template on a website platform is enough for a few simple pages on a tight budget. Custom makes sense when you need several languages, booking, memberships, an admin panel or connections to other systems.'),
   ('How is AI-assisted web design different?', 'AI tools speed up drafts and code. People still have to decide what each page should answer, check the content and test it on phones. We use AI tools to work faster, you approve the design, and engineers review and test the result.'),
   ('Can you redesign our current site instead of rebuilding it?', 'Yes. We improve the design, speed, mobile experience and editing workflow of an existing site, and recommend which parts are worth redoing.'),
   ('How do you price a website?', 'We quote per project. We first look at the size of the site, the number of pages, languages and features, then send a quote and timeline once the scope is agreed.'),
   ('Will Google and AI be able to find the new site?', 'We build basic SEO in from the start: a clear page structure, titles and descriptions, a sitemap and structured data, so Google and AI tools can read the site easily.'),
   ('Do you build bilingual or multilingual sites?', 'Yes. We build Chinese, English and other language versions so you can serve different markets.'),
   ('Can you maintain the site after launch?', 'Yes. We handle content updates, feature changes and technical maintenance.'),
   ('Can we edit the website ourselves after launch?', 'Yes. When you need it, we build an admin (CMS) where your team logs in and updates banners, news, products, store locations and SEO settings, with no developer ticket needed.'),
  ],
  form_h2='Building a new site, or redoing the one you have?',
  form_intro='Share where your website is today, what you want to improve and your timeline. We reply within 1–2 business days.',
  form_ph='Your website address or current setup, the problem you want to solve, and your timeline',
 ),
}



def render(lang):
    c, t = C[lang], NAV[lang]
    u = lambda v: url(lang, v)
    hero_vis = frame(img(f'{W}/tb-desktop.webp', 1200, 750, c['hero_alt'], lazy=False, high=True,
                         srcset=f'{W}/tb-card.webp 640w, {W}/tb-desktop.webp 1200w', sizes='(max-width: 1023px) 92vw, 600px'), bar='travisbradberry.com')
    items = cap_grid(pics(lang, [dict(it, link=(it['link'][0], u(it['link'][1]))) if it.get('link') else it for it in c['items']], ['site', 'redesign', 'multi', 'cms', 'serp', 'live']))
    work = case_grid([case_card(w['cat'], w['name'], w['desc'],
                                site_pic(w['key'], lang) if w['key'] in ('tally', 'tadapop') else shot(w['key'], w['alt'], big=(i == 0), sizes='(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 720px'),
                                w['url'], w['go'], NAV[lang]['demo'] if w['key'] in ('tally', 'tadapop') else '') for i, w in enumerate(c['work'])], cols=2, feature_first=True)
    note_html = note(f'<p>{c["note_txt"]}</p><p>' + ' &nbsp; '.join(tlink(l, u(h)) for l, h in c['note_links']) + '</p>')
    after = note(f'<p>{tlink(c["items_after"][0], u(c["items_after"][1]))}</p>')
    choose = cap_grid([dict(it, link=(it['link'][0], u(it['link'][1]))) if it.get('link') else it for it in c['choose']])
    choose += note(f'<p>{tlink(c["choose_more"][0], u(c["choose_more"][1]))}</p>')
    faq_html, faq_ld = faq_section(lang, c['faq'])
    sections = [
        section('items', c['items_h2'], items + after, lede=c['items_lede'], muted=True),
        section('fit', c['fit_h2'], check_list(c['fit'], cols=2)),
        keyword_section(lang, btn(c['cta1'], '#contact')),
        section('work', c['work_h2'], work, lede=c['work_lede'], muted=True, foot=btn(c['work_more'][0], u(c['work_more'][1]), 'ghost', arrow=True)),
        section('process', c['steps_h2'], steps(c['steps']) + note_html),
        section('choose', c['choose_h2'], choose, lede=c['choose_lede'], muted=True),
        faq_html,
        line_band(lang, muted=True),
        project_form(lang, c['form_h2'], c['form_intro'], 'website', c['form_ph'],
                     extra=related(lang, ['crm', 'software', 'seo-aeo-geo']), muted=False),
    ]
    svc_ld = {'@type': 'Service', '@id': BASE + href(lang, SLUG) + '#service', 'name': c['svc'], 'serviceType': 'Website design and development', 'url': BASE + href(lang, SLUG),
              'provider': ORG_REF}
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['cta1'], '#contact', 'primary')] + ([line_link(lang, c['svc'])] if lang == 'zh' else []) + [(c['cta2'], CAL, 'ghost')],
                      visual=hero_vis, caption=c['hero_cap'], sections=sections, ld=[svc_ld, faq_ld], css=KW_CSS,
                      foot_js='<script>' + read('motion.js') + '</script>\n',
                      preload=f'<link rel="preload" as="image" href="{W}/tb-desktop.webp" imagesrcset="{W}/tb-card.webp 640w, {W}/tb-desktop.webp 1200w" imagesizes="(max-width: 1023px) 92vw, 600px" fetchpriority="high">\n')
