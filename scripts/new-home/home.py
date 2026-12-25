"""Home page of the redesign preview (spec ShiptoLive_Website_Redesign_AI_Spec.md, 2026-12-21, P0 S01-S10).
Writes /new/index.html (zh) and /en/new/index.html (en) when build.py runs. Header, footer, <head> and the
service list come from common.py; home copy lives in T below. Internal links are route keys: '@key' or
'@key#anchor' in T, resolved with href(). Preview only: noindex, nofollow.
"""
from common import *

SLUG = 'home'


T = {
 'zh': dict(
  title='夏裕科技 Ship to Live｜客製化軟體開發、企業系統整合、網站建置與 AI SEO',
  desc='夏裕科技是一間具自主研發能力的資訊軟體公司，提供客製化軟體開發、網站與 App 建置、企業系統整合、流程自動化及 AI SEO 服務，協助台灣與國際企業實現數位轉型與商業成長。',
  kicker='SOFTWARE · DIGITAL SOLUTIONS · AI',
  h1='<span class="nb">以科技驅動</span><span class="nb">企業成長。</span>',
  sub='從客製化軟體、網站建置、企業系統整合，到 AI 應用與數位成長，打造符合企業需求的完整科技解決方案。',
  b_proj='討論您的專案', b_svc='探索服務',
  hv_alt='夏裕 AI 曝光引擎後台（電腦版）：AI 點名比例、各 AI 助理結果、從 AI 來的客人；手機版是 AI 客服幫客人完成預約（範例公司，示意資料）', hv_note='畫面為示意資料',
  entries=[('軟體與系統開發', '#svc-software', I_CODE), ('網站與數位平台', '#svc-web', I_WEB), ('系統整合與自動化', '#svc-integration', I_LINK), ('AI 應用與搜尋優化', '#svc-ai', I_AI)],
  e_tag='自主研發旗艦產品', e_h2='夏裕 AI 曝光引擎', e_q='當客戶開始問 AI，您的品牌會被推薦嗎？',
  e_desc='掌握品牌在 ChatGPT、Gemini 等 AI 搜尋平台的能見度，了解競爭對手表現，找出網站優化方向。',
  e_feats=['AI 品牌曝光檢測', '競爭同業分析', '網站優化建議', '持續追蹤與成效報告'],
  e_b1='免費 AI 曝光檢測', e_b2='了解 AI 曝光引擎',
  e_alt='夏裕 AI 曝光引擎的每月檢測後台：被點名與被引用次數、各次檢測趨勢與各 AI 助理結果（範例公司，示意資料）', e_note='畫面為示意資料，以「範例公司」呈現',
  s_h2='專為企業打造的科技解決方案', s_lede='從數位平台到企業營運系統，以技術支持每一階段的商業發展。', s_cta='了解服務',
  v_alts=['Tadapop App 營運後台：用戶、挑戰、回報與閃退狀況', 'Azure Waves Realty 網站首頁，由夏裕科技設計建置', None, None, None, 'AI 曝光引擎的聲量占比趨勢圖，範例公司與匿名同業比較（示意資料）'],
  p_h2='我們不只開發軟體，也打造自己的產品。', p_lede='從產品構想、系統架構、介面設計到正式上線，我們將技術轉化為實際運作的數位產品。',
  p_flag='旗艦產品', p_cta='探索產品', p_all_cta='查看所有產品',
  prods=[
   ('夏裕 AI 曝光引擎', 'AI 搜尋分析與品牌能見度管理平台', '@ai-visibility-engine', '夏裕 AI 曝光引擎後台畫面：每月檢測趨勢與各 AI 助理結果（示意資料）'),
   ('Tally', '專為律師及專業顧問打造的工時與請款系統', 'https://www.tallybillable.com/', 'Tally 官網：給律師與顧問的計時與請款 App'),
   ('Tadapop', '結合社群互動與目標管理的習慣養成 App', 'https://tadapop.app/', 'Tadapop 官網：和朋友一起養成習慣的 App'),
  ],
  w_h2='用技術解決真實的商業問題。', w_lede='探索我們如何將商業需求轉化為網站、系統與數位產品。', w_cta='查看更多作品', w_go='查看網站', w_go_int='了解軟體開發',
  cases=[
   ('客戶專案・網站', 'Jeanify（Jean Riley）', '聖地牙哥房地產經紀人網站，房源、社區介紹與聯絡入口集中在一個品牌網站。', 'https://www.soldbyjean.com/', 'jean', 'Jeanify：聖地牙哥房地產經紀人 Jean Riley 的網站首頁'),
   ('客戶專案・網站', 'SHX 夏裕企業顧問', 'ESG 企業訓練網站，課程與顧問服務清楚分類。', 'https://www.shxtraining.com/', 'shx', 'SHX 夏裕企業顧問：ESG 企業訓練網站首頁'),
   ('內部系統・軟體', '線上合約簽署系統', '線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約。', '@software#work', 'con', '線上合約簽署系統：甲乙雙方簽名與用印畫面（示意資料）'),
  ],
  logos_lab='合作客戶',
  why_h2='<span class="nb">不只是技術供應商，</span><span class="nb">更是企業的長期</span><span class="nb">科技合作夥伴。</span>', why_cta='認識夏裕科技',
  whys=[(I_RD, '自主研發能力', '從系統架構、軟體開發到產品上線，具備自主研發及維護能力。'),
        (I_FULL, '完整技術服務', '從需求分析、介面設計、開發部署到後續維護，提供完整技術支援。'),
        (I_TEAM, '跨領域專業團隊', '結合軟體工程、AI 技術、系統架構、視覺設計及數位行銷。'),
        (I_GLOBE, '國際化服務經驗', '以台北為基地，提供中英文服務，支援台灣及歐美市場的客戶。')],
  pr_h2='從想法到上線，讓每一步更清楚。',
  steps=[('需求分析與專案規劃', 'Discovery & Planning', '了解目標及現有系統，確認專案範圍。'),
         ('系統架構與介面設計', 'Architecture & Design', '規劃功能、資料及使用體驗。'),
         ('軟體開發與系統整合', 'Development & Integration', '分階段開發、驗證與確認進度。'),
         ('系統測試與正式上線', 'Testing & Launch', '完成功能測試、部署及交付。'),
         ('維護支援與持續優化', 'Support & Improvement', '依需求持續改善與擴充。')],
  ins_h2='技術觀點', ins_cta='探索所有文章',
  arts=[('AI SEO', 'AI SEO 是什麼？兩種意思一次說清楚，以及怎麼開始', '@what-is-ai-seo', 'what-is-ai-seo', '2026-12-05', '2026 年 12 月 5 日', '一個人在筆記型電腦上打字'),
        ('網站設計', '網站設計公司怎麼選？簽約前先看這 7 件事', '@web-design-company', 'web-design-company', '2026-12-11', '2026 年 12 月 11 日', '木桌上的筆電和桌上型螢幕，螢幕上開著網站'),
        ('AI 客服', 'LINE AI 客服的 Q&A 怎麼寫？讓 AI 答對客人的 7 個寫法', '@qa-writing', 'line-ai-qa-writing', '2026-12-19', '2026 年 12 月 19 日', 'LINE AI 客服 Q&A 撰寫文章的封面圖')],
  a_h='有新的科技專案構想？', a_p='無論是網站、App、企業系統或數位轉型，讓我們一起討論最適合您的解決方案。', a_b='預約專案諮詢',
  # S10 contact form: copy from the live home #contact (scripts/v2/bodies/zh/home.html)
  c_h2='聯絡我們', c_intro='<b>有網站、系統或 AI SEO 的需求嗎？</b><br>歡迎告訴我們您的需求。無論是建立新網站、開發企業系統，或想了解品牌在 AI 搜尋中的表現，都可以與我們討論。',
  c_note='送出後，我們會在 1–2 個工作天內回覆。想申請免費 AI 曝光檢測？請改用<a class="tlink" href="{check}">免費 AI 曝光檢測表單</a>。',
  c_ph='您的網站或系統現況、想解決的問題、希望的時程',
  b_h='想知道 AI 會不會推薦您？', b_p='取得免費 AI 曝光檢測報告，了解品牌目前的曝光狀況及優先改善方向。', b_b='免費 AI 曝光檢測',
 ),
 'en': dict(
  title='Ship to Live | Software Development, Digital Solutions & AI Technology',
  desc='Ship to Live is a Taipei-based software and technology company delivering custom software development, web and mobile solutions, system integration, automation, and AI-powered digital growth services.',
  kicker='SOFTWARE · DIGITAL SOLUTIONS · AI',
  h1='Technology That Drives Business Forward.',
  sub='From custom software, websites and business system integration to AI solutions and digital growth, we build technology around your business needs.',
  b_proj='Discuss Your Project', b_svc='Explore Our Services',
  hv_alt='Ship to Live AI Visibility Engine on desktop: how often AI names you, results by assistant and customers from AI; on the phone, an AI assistant completing a booking (sample company, sample data)', hv_note='Sample data shown',
  entries=[('Software & Systems', '#svc-software', I_CODE), ('Web & Digital Platforms', '#svc-web', I_WEB), ('Integration & Automation', '#svc-integration', I_LINK), ('AI & Search Optimization', '#svc-ai', I_AI)],
  e_tag='In-house Flagship Product', e_h2='Ship to Live AI Visibility Engine', e_q='When customers ask AI, will they discover your brand?',
  e_desc="Understand your brand's visibility across AI search platforms, compare competitors and identify opportunities to improve your website.",
  e_feats=['Brand Visibility Analysis', 'Competitor Insights', 'Website Recommendations', 'Ongoing Monitoring & Reports'],
  e_b1='Free AI Visibility Check', e_b2='Explore the AI Visibility Engine',
  e_alt='AI Visibility Engine monthly check dashboard: how often AI assistants name and cite the business, the trend across checks and per-assistant results (sample company, sample data, Chinese interface)', e_note='Sample data for a sample company (Chinese interface)',
  s_h2='Technology Solutions Built for Your Business.', s_lede='From digital platforms to business operations systems, technology that supports every stage of growth.', s_cta='Explore Service',
  v_alts=['Tadapop Mission Control: the live operations dashboard for the app', 'Azure Waves Realty website, designed and built by Ship to Live', None, None, None, 'AI Visibility Engine share-of-voice trend for a sample company against anonymized competitors (sample data)'],
  p_h2="We don't just build software. We build our own products.", p_lede='From concept and architecture to interface design and launch, we turn technology into working digital products.',
  p_flag='Flagship', p_cta='Explore Product', p_all_cta='View All Products',
  prods=[
   ('AI Visibility Engine', 'AI Search Analytics & Brand Visibility Platform', '@ai-visibility-engine', 'AI Visibility Engine dashboard: monthly check trend and per-assistant results (sample data)'),
   ('Tally', 'Time Tracking & Billing for Legal and Professional Services', 'https://www.tallybillable.com/', 'Tally website: a billable time and invoicing app for lawyers and consultants'),
   ('Tadapop', 'Social Habit-Building App', 'https://tadapop.app/', 'Tadapop website: a habit app you use with friends'),
  ],
  w_h2='Technology That Solves Real Business Problems.', w_lede='Explore how we turn business needs into websites, systems and digital products.', w_cta='View More Work', w_go='Visit website', w_go_int='About custom software',
  cases=[
   ('Client project · Website', 'Jeanify (Jean Riley)', 'A San Diego real estate website that brings listings, neighborhood guides and contact into one brand site.', 'https://www.soldbyjean.com/', 'jean', 'Jeanify: home page of San Diego Realtor Jean Riley'),
   ('Client project · Website', 'SHX Corporate Consulting', 'An ESG corporate training website with courses and consulting services clearly organized.', 'https://www.shxtraining.com/', 'shx', 'SHX Corporate Consulting: ESG corporate training website home page'),
   ('Internal system · Software', 'Online contract signing', 'Online signatures, company seals and a signing record; the full contract is emailed once both sides sign.', '@software#work', 'con', 'Online contract signing system: both parties sign and apply seals (sample data)'),
  ],
  logos_lab='Clients',
  why_h2='More Than a Technology Provider. Your Long-Term Technology Partner.', why_cta='About Ship to Live',
  whys=[(I_RD, 'In-house Product Development', 'From system architecture and software development to product launch, we develop and maintain our own products.'),
        (I_FULL, 'End-to-End Technology Services', 'From requirements analysis and interface design to development, deployment and ongoing maintenance, we provide complete technical support.'),
        (I_TEAM, 'Cross-disciplinary Expertise', 'We combine software engineering, AI technology, system architecture, visual design and digital marketing.'),
        (I_GLOBE, 'International Service Experience', 'Based in Taipei, we work in Chinese and English and support clients in Taiwan, Europe and North America.')],
  pr_h2='From Idea to Launch, a Clear Process.',
  steps=[('Discovery & Planning', '', 'Understand your goals and current systems, and confirm the project scope.'),
         ('Architecture & Design', '', 'Plan the features, data and user experience.'),
         ('Development & Integration', '', 'Build in stages, verify each one and confirm progress.'),
         ('Testing & Launch', '', 'Complete functional testing, deployment and handover.'),
         ('Support & Improvement', '', 'Keep improving and extending the system as your needs grow.')],
  ins_h2='Technology Insights', ins_cta='Explore Insights',
  arts=[('AI SEO', 'What is AI SEO? The two meanings, and how to get started', '@what-is-ai-seo', 'what-is-ai-seo', '2026-12-05', 'Dec 5, 2026', 'A person typing on a laptop'),
        ('Website design', 'How to choose a web design company: 7 things to check before you sign', '@web-design-company', 'web-design-company', '2026-12-11', 'Dec 11, 2026', 'A laptop and a desktop monitor on a wooden desk, a website open on the screen'),
        ('AI customer service', 'How do you write Q&A for a LINE AI customer service assistant? 7 rules', '@qa-writing', 'line-ai-qa-writing', '2026-12-19', 'Dec 19, 2026', 'Cover image for the article on writing Q&A for LINE AI customer service')],
  a_h='Have a Technology Project in Mind?', a_p="Whether you're planning a website, an app or a new business system, let's discuss the right solution for you.", a_b='Discuss Your Project',
  # S10 contact form: copy from the live home #contact (scripts/v2/bodies/en/home.html)
  c_h2='Contact us', c_intro="<b>Need a website, a system, or better AI search visibility?</b><br>Tell us what you need. Whether it's a new website, a business system, or a look at how your brand shows up in AI search, we're happy to talk it through.",
  c_note='We reply in 1 to 2 business days. Want the free AI visibility check? Please use the <a class="tlink" href="{check}">free AI visibility check form</a>.',
  c_ph='Your current website or system, the problem you want to solve, and your timeline',
  b_h='Curious Whether AI Can Find Your Brand?', b_p='Get a free AI visibility check and understand your current visibility and next steps.', b_b='Free AI Visibility Check',
 ),
}

SVC_VIS = [('tadapop-admin', 640, 400), ('azw', 640, 400), V_CRM, V_INT, V_AI, ('eng-trend-sm', 630, 240)]
LOGOS = [('jeanify', 299, 132, 54, 'Jeanify (Jean Riley, San Diego Realtor)'), ('talentsmart', 1112, 132, 26, 'TalentSmartEQ'),
         ('tiva', 576, 132, 46, '台灣智匯願景協會 TIVA'), ('realgifts', 651, 107, 30, 'RealGifts'), ('leadx', 509, 108, 24, 'LEADx'),
         ('shx', 353, 132, 44, 'SHX 夏裕企業顧問'), ('giftme', 442, 132, 36, 'gift.me'), ('tb', 952, 132, 38, 'Travis Bradberry'),
         ('stupid', 350, 132, 46, '笨蛋工作室 Stupid Particle')]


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
    css = minify_css(read('home.css') + read('forms.css'))

    # S01
    entries = ''.join(f'<a class="entry" href="{h}"><span class="ic">{i}</span><span>{n}</span><span class="arr" aria-hidden="true">→</span></a>' for n, h, i in t['entries'])
    s01 = f'''<section class="hero dark" aria-labelledby="h1">
  <div class="wrap">
    <div class="hero-g">
      <div>
        <p class="kicker">{t['kicker']}</p>
        <h1 id="h1">{t['h1']}</h1>
        <p class="sub">{t['sub']}</p>
        <div class="btns"><a class="btn btn-primary" href="{contact}">{t['b_proj']} {ARR}</a><a class="btn btn-ghost" href="#services" data-focus="services-h">{t['b_svc']}</a></div>
      </div>
      <figure class="hv" style="margin:0">
        <div class="frame"><div class="bar" aria-hidden="true"><i></i><i></i><i></i><span>admin.shiptolive.com</span></div>{img(W + f'/hero-eng-{lang}-desktop.webp', 1200, 750, t['hv_alt'], lazy=False, high=True, srcset=W + f'/hero-eng-{lang}-card.webp 640w, ' + W + f'/hero-eng-{lang}-desktop.webp 1200w', sizes='(max-width: 1023px) 88vw, 620px')}</div>
        <div class="phone">{img(W + f'/hero-chat-{lang}-phone.webp', 480, 1069, '', lazy=False, sizes='(max-width: 767px) 27vw, 180px')}</div>
        <figcaption class="demo-tag">{t['hv_note']}</figcaption>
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
      <div class="frame"><div class="bar" aria-hidden="true"><i></i><i></i><i></i><span>admin.shiptolive.com</span></div>{img(W + '/eng2-desktop.webp', 1200, 750, t['e_alt'], srcset=W + '/eng2-card.webp 640w, ' + W + '/eng2-desktop.webp 1200w', sizes='(max-width: 1023px) 92vw, 680px')}</div>
      <figcaption class="demo-tag">{t['e_note']}</figcaption>
    </figure>
  </div>
</section>'''

    # S03
    cards = []
    for (key, sid, name, en, d, pts), vis, alt in zip(SERVICES[lang], SVC_VIS, t['v_alts']):
        hr = href(lang, key)
        if isinstance(vis, tuple):
            f, w, h = vis
            tag = f'<span class="demo-tag">{t["demo"]}</span>' if f.startswith('eng') else ''
            v = img(f'{W}/{f}' + ('-card.webp' if not f.endswith('-sm') else '.webp'), w, h, alt, sizes='(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 400px') + tag
        else:
            v = vis
        en_line = f'<p class="en" lang="en">{en}</p>' if en else ''
        cards.append(f'<li id="{sid}"><article class="svc"><div class="vis">{v}</div><div class="body"><h3>{name}</h3>{en_line}<p class="d">{d}</p><p class="pts">{pts}</p>'
                     f'<a class="tlink" href="{hr}" aria-label="{t["s_cta"]}：{name}">{t["s_cta"]} {ARR}</a></div></article></li>' if zh else
                     f'<li id="{sid}"><article class="svc"><div class="vis">{v}</div><div class="body"><h3>{name}</h3><p class="d">{d}</p><p class="pts">{pts}</p>'
                     f'<a class="tlink" href="{hr}" aria-label="{t["s_cta"]}: {name}">{t["s_cta"]} {ARR}</a></div></article></li>')
    s03 = f'''<section class="sec" id="services" aria-labelledby="services-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="services-h" tabindex="-1">{t['s_h2']}</h2><p class="lede">{t['s_lede']}</p></div>
    <ul class="svc-grid">{''.join(cards)}</ul>
  </div>
</section>'''

    # S04
    pv = [f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="{W}/eng2-card.webp"><img src="{W}/eng-anim.webp" width="960" height="600" alt="{t["prods"][0][3]}" loading="lazy" decoding="async"></picture><span class="demo-tag">{t["demo"]}</span>',
          img(W + '/tally-card.webp', 640, 400, t['prods'][1][3], sizes='(max-width: 767px) 92vw, 400px'),
          img(W + '/tadapop-card.webp', 640, 400, t['prods'][2][3], sizes='(max-width: 767px) 92vw, 400px')]
    # Tally and Tadapop logos are wordmarks that already spell the name, so the logo is the heading (alt = name).
    pmark = [f'<span class="mk">{MARK}</span>', ('tally', 338), ('tadapop', 576)]
    prods = ''
    for i, ((n, d, hr, _), v, mk) in enumerate(zip(t['prods'], pv, pmark)):
        hr = url(lang, hr)
        flag = f'<span class="flag">{t["p_flag"]}</span>' if i == 0 else ''
        sep = '：' if zh else ': '
        nm = f'{mk}<h3>{n}</h3>' if i == 0 else f'<h3 class="logo-h"><img src="{IMG}/clients/{mk[0]}.webp" width="{mk[1]}" height="132" alt="{n}" loading="lazy" decoding="async"></h3>'
        prods += (f'<li><article class="prod{" feat" if i == 0 else ""}"><div class="vis">{v}</div><div class="body"><div class="nm">{nm}{flag}</div><p>{d}</p>'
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
        if key == 'con':  # the hero already shows the full contract screen; the case card uses the close-up crop
            src, wh, srcset = f'{W}/con-mobile.webp', (720, 450), None
        cs += (f'<li><a class="case" href="{hr}"{ext(hr)}><div class="vis">{img(src, *wh, alt, srcset=srcset, sizes="(max-width: 767px) 92vw, 640px" if srcset else None)}{tag}</div>'
               f'<div class="body"><span class="cat">{cat}</span><h3>{n}</h3><p>{d}</p><span class="go">{go} {ARR}</span></div></a></li>')
    logos = ''.join(f'<li><img src="{IMG}/clients/{k}.webp" width="{w}" height="{h}" style="--h:{hh}px" alt="{a}" loading="lazy" decoding="async"></li>' for k, w, h, hh, a in LOGOS)
    # Second copy for the seamless left-scrolling loop (2026-12-23, Yufan): hidden from screen readers.
    logos_dup = ''.join(f'<li aria-hidden="true"><img src="{IMG}/clients/{k}.webp" width="{w}" height="{h}" style="--h:{hh}px" alt="" loading="lazy" decoding="async"></li>' for k, w, h, hh, a in LOGOS)
    s05 = f'''<section class="sec" id="work" aria-labelledby="work-h">
  <div class="wrap">
    <div class="sec-head rv"><h2 class="h2" id="work-h">{t['w_h2']}</h2><p class="lede">{t['w_lede']}</p></div>
    <ul class="work-grid">{cs}</ul>
    <div class="sec-foot"><a class="btn btn-ghost" href="{cases_href}">{t['w_cta']} {ARR}</a></div>
    <div class="logos"><p id="logos-h">{t['logos_lab']}</p><div class="logos-mq"><ul aria-labelledby="logos-h">{logos}{logos_dup}</ul></div></div>
  </div>
</section>'''

    # S06
    whys = ''.join(f'<li class="rv"><span class="ic">{i}</span><h3>{h}</h3><p>{p}</p></li>' for i, h, p in t['whys'])
    s06 = f'''<section class="sec muted" id="why-us" aria-labelledby="why-h">
  <div class="wrap why">
    <div class="rv"><h2 class="h2" id="why-h">{t['why_h2']}</h2><div class="btns"><a class="btn btn-ghost" href="{about}">{t['why_cta']} {ARR}</a></div></div>
    <ul class="why-list">{whys}</ul>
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
    arts = ''.join(f'<li><a class="art" href="{url(lang, hr)}"><img src="{IMG}/ai-search/{k}-sm.webp" srcset="{IMG}/ai-search/{k}-sm.webp 800w, {IMG}/ai-search/{k}.webp 1600w" sizes="(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 400px" width="800" height="420" alt="{alt}" loading="lazy" decoding="async">'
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
    s10 = project_form(lang, t['c_h2'], t['c_intro'], None, t['c_ph'], note=f'<p class="note-s">{t["c_note"].format(check=check)}</p>')

    preload = f'<link rel="preload" as="image" href="{W}/hero-eng-{lang}-desktop.webp" imagesrcset="{W}/hero-eng-{lang}-card.webp 640w, {W}/hero-eng-{lang}-desktop.webp 1200w" imagesizes="(max-width: 1023px) 88vw, 620px" fetchpriority="high">\n'
    body = '\n'.join([s01, s02, s03, s04, s05, s06, s07, s08, s09, s10])
    return document(lang, path=path, other_path=other_path, title=t['title'], desc=t['desc'], css=css, body=body,
                    js=read('home.js') + '\n' + read('forms.js'), preload=preload,
                    ld={'@context': 'https://schema.org', '@graph': [org_ld(lang)] + site_ld(lang, path, t['title'], t['desc'])})
    # No FAQPage here: the old home's FAQ is not shown on /new/ (it moves to /new/about/, which carries its own FAQPage).
