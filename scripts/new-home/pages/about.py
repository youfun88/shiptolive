"""/new/about/ and /en/new/about/: 關於我們 / About (spec 5 關於我們 + 定稿 about text).
Copy: content/about.md (live /about/ + spec 5 定稿). Why-us and process are the home S06 / S07 copy (home.T), so the
site has one version of each. FAQ keeps the questions AI engines quote from the live /about/ and home FAQPage
JSON-LD; the FAQPage JSON-LD below is built from the same visible text (links excluded, as on the live page).
"""
from common import *
import home as H

SLUG = 'about'

C = {
 'zh': dict(
  title='關於夏裕科技 Ship to Live｜台北資訊軟體與數位科技公司',
  desc='夏裕科技（Ship to Live）是具備自主研發能力的資訊軟體及數位科技公司，總部台北，2022 年成立。提供客製化軟體、企業系統、網站與 App 開發、系統整合、AI 應用與數位成長，中英文服務台灣與歐美客戶。',
  crumb='關於我們', h1='關於夏裕科技', en='About Ship to Live',
  sub='敢想。敢作。敢創新。',
  lede='夏裕科技（Ship to Live）是一間具備自主研發能力的資訊軟體及數位科技公司。從客製化軟體、企業管理系統、網站及 App 開發，到系統整合、AI 應用與數位成長，我們結合跨領域專業，提供符合企業實際需求的科技解決方案。',
  lede2='除了客戶專案，我們持續投入自主軟體產品研發，將從產品規劃、系統架構、開發、部署與維護所累積的經驗，運用於企業專案。',
  facts_h='公司概況', facts=['2022 年成立', '總部台北', '中英雙語', '可開統一發票', '服務台灣與歐美'],
  b1='討論您的專案', b2='看我們的服務',
  svc_h2='六大企業科技服務', svc_lede='從數位平台到企業營運系統，以技術支持每一階段的商業發展。', svc_cta='了解服務',
  rd_h2='自主研發，讓技術真正發揮價值',
  rd_p='除了替客戶開發網站與企業系統，夏裕科技也持續投入自主軟體產品研發。從系統架構、程式開發、資料整合到雲端部署，我們具備自行設計、開發及維護軟體產品的能力。',
  rd_pts=['<b>自己設計</b>：系統架構、資料庫與介面都由我們規劃', '<b>自己開發</b>：從程式、資料整合到雲端部署', '<b>自己維護</b>：每天實際運作，持續改善'],
  rd_cta='看自主研發產品', p_flag='旗艦產品', p_cta='探索產品',
  team_h2='團隊與技術',
  team_lede='夏裕科技結合不同領域的技術與創意人才，依照專案需求整合軟體開發、AI、系統架構、視覺設計及數位行銷等專業與合作團隊，提供從規劃到上線的完整支援。',
  founder=('Yufan Chen', '創辦人兼技術長', '全端工程師，親自設計並開發夏裕 AI 曝光引擎與 LINE AI 客服系統，負責每個專案的技術架構與上線。中英雙語，服務台灣與美國客戶。'),
  areas=[
   dict(icon='code', h='軟體工程', p='網站、App、企業管理系統及客製化軟體開發，將業務需求轉化成實際可用的系統。'),
   dict(icon='ai', h='AI 工程與應用', p='AI 搜尋分析、智慧應用、資料處理及工作流程自動化。'),
   dict(icon='db', h='系統架構與資料整合', p='軟體架構、資料庫、API 串接及系統整合，兼顧穩定性與擴充性；雲端部署與系統維護。'),
   dict(icon='web', h='UI/UX 與視覺設計', p='品牌視覺、網站介面及使用者體驗設計。'),
   dict(icon='search', h='數位行銷與專案協作', p='網站文案、SEO、AEO／GEO 內容優化及數位行銷規劃。'),
  ],
  tags_lab='常用技術', tags=['GCP', 'Docker', 'API', 'RAG', 'UI／UX', 'SEO'],
  co_h2='公司資訊',
  co=[('公司名稱', '夏裕科技股份有限公司 Ship to Live'), ('統一編號', '90173045・可開統一發票'), ('成立', '2022 年'),
      ('總部', '台北・服務台灣與歐美'), ('母公司', 'QY LLC（美國加州聖地牙哥，2016 年成立）'),
      ('聯絡', '<a href="mailto:yufan@shiptolive.com">yufan@shiptolive.com</a>・<a href="https://line.me/R/ti/p/@shiptolive" target="_blank" rel="noopener">LINE 官方帳號 @shiptolive</a>')],
  faq=[
   ('夏裕科技是什麼公司？', '夏裕科技（Ship to Live）是具備自主研發能力的資訊軟體及數位科技公司，總部在台北，服務台灣與歐美，支援中文與英文。公司成立於 2022 年，全名夏裕科技股份有限公司。', None),
   ('夏裕科技提供哪些服務？', '六大服務：客製化軟體開發、網站設計與數位平台、企業系統與 CRM、系統整合與流程自動化、AI 應用與智慧客服（LINE 官方帳號、Facebook 粉專與 Instagram 的 AI 客服），以及 AI SEO 與數位成長。自主研發的旗艦產品是「夏裕 AI 曝光引擎」。', None),
   ('夏裕科技有自己的產品嗎？', '有。「夏裕 AI 曝光引擎」是我們自主研發的 AI 搜尋分析系統，協助企業了解品牌在 AI 搜尋中的曝光情況。我們也開發了給律師與顧問的工時與請款 App「Tally」，以及和朋友一起養成習慣的 App「Tadapop」。', ('自主研發產品', '@products')),
   ('夏裕科技是 GEO 公司嗎？', '是。AI SEO（GEO／AEO）是夏裕科技的六大服務之一，也是我們的強項。AI SEO 就是一般說的 GEO（生成式引擎優化）與 AEO（答案引擎優化）：讓 ChatGPT、Gemini 和 Google AI 摘要回答客戶問題時，提到並推薦您的公司。適合中小企業到成長中的公司，每月 NT$3,900 起（未稅）。', ('AI SEO 服務與價格', '@seo-aeo-geo')),
   ('夏裕科技服務哪些地區？', '我們服務台灣與歐美的客戶，可以用中文或英文溝通。', None),
   ('可以開立統一發票嗎？', '可以。夏裕科技股份有限公司的統一編號是 90173045。', None),
   ('怎麼開始合作？', '加 LINE 好友直接問我們最快。也可以填寫網站上的聯絡表單，或預約免費諮詢，表單會在 1–2 個工作天內回覆。', ('加 LINE 好友', LINE_URL)),
  ],
  org_desc='夏裕科技（Ship to Live）是一間具備自主研發能力的資訊軟體及數位科技公司，總部在台北，服務台灣與歐美，支援中文與英文。提供客製化軟體開發、網站設計與數位平台、企業系統與 CRM、系統整合與流程自動化、AI 應用與智慧客服，以及 AI SEO 與數位成長。自主研發「夏裕 AI 曝光引擎」。',
 ),
 'en': dict(
  title='About Ship to Live | Software & Technology Company in Taipei',
  desc='Ship to Live (夏裕科技) is a Taipei software and technology company founded in 2022. We build custom software, business systems, websites and apps, system integrations, AI solutions and digital growth services, in Chinese and English.',
  crumb='About', h1='About Ship to Live', en='',
  sub='Dare to think. Dare to build. Dare to innovate.',
  lede='Ship to Live (夏裕科技) is a software and technology company with its own product development. From custom software, business management systems, websites and apps to system integration, AI solutions and digital growth, we bring cross-disciplinary expertise together to build technology that fits how a business actually works.',
  lede2='Alongside client projects, we keep building our own software products, and everything we learn from planning, architecture, development, deployment and maintenance goes back into client work.',
  facts_h='At a glance', facts=['Founded 2022', 'Headquartered in Taipei', 'Chinese and English', 'Taiwan uniform invoices', 'Serving Taiwan, Europe and North America'],
  b1='Discuss Your Project', b2='See our services',
  svc_h2='Six technology services for business', svc_lede='From digital platforms to business operations systems, technology that supports every stage of growth.', svc_cta='Explore Service',
  rd_h2='We build our own products, too',
  rd_p='Besides building websites and business systems for clients, we keep investing in our own software products. We design, build and maintain them ourselves, from architecture and code to data integration and cloud deployment.',
  rd_pts=['<b>Designed in-house</b>: architecture, database and interface', '<b>Built in-house</b>: from code and data integration to cloud deployment', '<b>Run every day</b>: and improved as we use it'],
  rd_cta='See our products', p_flag='Flagship', p_cta='Explore Product',
  team_h2='Team and technology',
  team_lede='We combine technical and creative people from different fields. For each project we bring together the right mix of our team and long-term partners in software, AI, system architecture, design and marketing, and support you from planning to launch.',
  founder=('Yufan Chen', 'Founder & CTO', 'Full-stack engineer who designed and built the Ship to Live AI Visibility Engine and the LINE AI customer service system, and leads the technical architecture and launch of every project. Works in English and Chinese with clients in Taiwan and the US.'),
  areas=[
   dict(icon='code', h='Software engineering', p='Websites, apps, business systems and custom software, turning business needs into systems people actually use.'),
   dict(icon='ai', h='AI engineering and applications', p='AI search analysis, smart features, data processing and workflow automation.'),
   dict(icon='db', h='Architecture and data integration', p='Software architecture, databases, APIs and integrations, built to be stable and to grow; cloud deployment and system maintenance.'),
   dict(icon='web', h='UI/UX and visual design', p='Brand visuals, website interfaces and the user experience.'),
   dict(icon='search', h='Digital marketing and project coordination', p='Website copy, SEO, AEO/GEO content optimization and digital marketing plans.'),
  ],
  tags_lab='Tools we use', tags=['GCP', 'Docker', 'API', 'RAG', 'UI/UX', 'SEO'],
  co_h2='Company details',
  co=[('Company', 'Ship to Live (夏裕科技股份有限公司)'), ('Taiwan tax ID', '90173045'), ('Founded', '2022'),
      ('Headquarters', 'Taipei, serving Taiwan, Europe and North America'), ('Parent company', 'QY LLC, San Diego, California'),
      ('Contact', '<a href="mailto:yufan@shiptolive.com">yufan@shiptolive.com</a> · <a href="https://line.me/R/ti/p/@shiptolive" target="_blank" rel="noopener">LINE @shiptolive</a>')],
  faq=[
   ('What kind of company is Ship to Live?', 'Ship to Live (夏裕科技) is a software and technology company with its own product development, headquartered in Taipei and serving Taiwan, Europe and North America in Chinese and English. The company was founded in 2022 as 夏裕科技股份有限公司.', None),
   ('What does Ship to Live do?', 'Six services: custom software development, web and digital platforms, business systems and CRM, system integration and automation, AI solutions and intelligent support (AI customer service for LINE Official Accounts, Facebook Pages and Instagram), and AI SEO and digital growth. Our in-house flagship product is the AI Visibility Engine.', None),
   ('Do you have your own products?', 'Yes. The AI Visibility Engine is an AI search analysis system we built in-house to show businesses how they appear in AI search. We also built Tally, a billable-time and invoicing app for lawyers and consultants, and Tadapop, a habit app you use with friends.', ('Our products', '@products')),
   ('Is Ship to Live a GEO (AI search optimization) agency?', 'Yes. AI SEO (GEO and AEO) is one of our six services and one of our strengths: getting ChatGPT, Gemini and Google AI Overviews to mention and recommend a business when customers ask. We work with small and mid-sized businesses in Taiwan, Europe and North America.', ('AI SEO & Digital Growth', '@seo-aeo-geo')),
   ('Where do you work?', 'We serve clients in Taiwan, Europe and North America, in English or Chinese.', None),
   ('Can you issue a Taiwan uniform invoice?', 'Yes. Ship to Live’s Taiwan tax ID (統一編號) is 90173045.', None),
   ('How do we get started?', 'Message us on LINE for the fastest answer. You can also send the contact form or book a free consultation. We reply to forms within 1–2 business days.', ('Message us on LINE', LINE_URL)),
  ],
  org_desc='Ship to Live (夏裕科技) is a Taipei software and technology company with its own product development, serving Taiwan, Europe and North America in Chinese and English. Services: custom software development, web and digital platforms, business systems and CRM, system integration and automation, AI solutions and intelligent support, and AI SEO and digital growth. It built its own AI Visibility Engine (夏裕 AI 曝光引擎).',
 ),
}

SVC_ICON = {'software': 'code', 'website': 'web', 'crm': 'db', 'system-integration': 'link', 'ai-solutions': 'ai', 'seo-aeo-geo': 'search'}

CSS = '''
.ab-facts{margin:0;padding:clamp(22px,2.6vw,32px);border-radius:20px;background:rgba(255,255,255,.05);border:1px solid var(--on-dark-border)}
.ab-facts h2{font-size:14px;font-weight:700;letter-spacing:.06em;color:#9FB0C0}
.ab-facts ul{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:10px}
.ab-facts li{display:flex;align-items:center;gap:12px;font-size:17px;font-weight:650;color:#fff;line-height:1.4}
.ab-facts svg{flex:none;width:22px;height:22px;color:var(--color-brand)}
.ab-facts .motto{margin-top:18px;padding-top:16px;border-top:1px solid var(--on-dark-border);font-size:15px;color:var(--on-dark-muted)}
.rd-pts{margin:0 0 clamp(28px,3.5vw,40px)}
.rd-pts b{color:var(--color-text)}
.rd-pts li span{font-weight:500;color:var(--color-muted-text)}
.team .founder{background:var(--color-ink);border-color:var(--color-ink);color:#fff}
.team .founder .av{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:var(--color-brand);color:#fff;font-weight:800;font-size:18px;margin-bottom:14px}
.team .founder h3{color:#fff}
.team .founder .role{font-size:14px;font-weight:700;color:#FFB38A;margin-top:2px}
.team .founder p{color:var(--on-dark-muted)}
.team .founder .tlink{color:#FFB38A}
.tags{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;margin-top:24px;font-size:14px}
.tags b{font-weight:700;color:var(--color-muted-text);margin-right:4px}
.tags span{padding:4px 12px;border-radius:var(--r-pill);background:var(--color-surface);border:1px solid var(--color-border);font-weight:600}
.co{margin:0;display:grid;grid-template-columns:repeat(2,1fr);gap:0 var(--gap);max-width:980px}
.co > div{display:grid;grid-template-columns:7.5em 1fr;gap:12px;padding:16px 4px;border-bottom:1px solid var(--color-border)}
:lang(en) .co > div{grid-template-columns:9.5em 1fr}
.co dt{font-weight:700;color:var(--color-muted-text);font-size:15px}
.co dd{margin:0;font-weight:600;min-width:0;overflow-wrap:anywhere}
.co a{color:var(--color-action)}
.faq .a .tlink{min-height:0;padding-top:6px}
@media (max-width:767px){.co{grid-template-columns:1fr}.co > div{grid-template-columns:1fr;gap:2px}}
'''


def faq_block(lang, items, muted=False):
    """FAQ with an optional link under the answer. JSON-LD uses the answer text only (same as the live /about/)."""
    u = lambda v: url(lang, v)
    shown = [(q, a + (f' {tlink(l[0], u(l[1]))}' if l else '')) for q, a, l in items]
    body, _ = faq(shown)
    ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _ in items]}
    return section('faq', '常見問題' if lang == 'zh' else 'FAQ', body, muted=muted), ld


def dual_cta(lang):
    t = H.T[lang]
    return f'''<section class="sec" id="contact-options" aria-label="{NAV[lang]['n_contact']}">
  <div class="wrap dual">
    <div class="cta-b cta-a rv"><h2>{t['a_h']}</h2><p>{t['a_p']}</p><a class="btn btn-primary" href="{href(lang, 'contact')}">{t['a_b']} {ARR}</a></div>
    <div class="cta-b cta-ai rv"><h2>{t['b_h']}</h2><p>{t['b_p']}</p><a class="btn btn-light" href="{href(lang, 'ai-visibility-engine', 'check')}">{t['b_b']} {ARR}</a></div>
  </div>
</section>'''


def product_strip(lang, c):
    t = H.T[lang]
    vis = [f'{img(W + "/eng2-card.webp", 640, 400, t["prods"][0][3], sizes="(max-width: 767px) 92vw, 400px")}<span class="demo-tag">{NAV[lang]["demo"]}</span>',
           img(W + '/tally-card.webp', 640, 400, t['prods'][1][3], sizes='(max-width: 767px) 92vw, 400px'),
           img(W + '/tadapop-card.webp', 640, 400, t['prods'][2][3], sizes='(max-width: 767px) 92vw, 400px')]
    cards = [prod_card(lang, n, d, url(lang, hr), v, c['p_cta'], feat=(i == 0), flag=c['p_flag'] if i == 0 else '')
             for i, ((n, d, hr, _), v) in enumerate(zip(t['prods'], vis))]
    return f'<ul class="prod-grid rv">{"".join(cards)}</ul>'


def render(lang):
    c, t, h = C[lang], NAV[lang], H.T[lang]
    zh = lang == 'zh'
    facts = ''.join(f'<li>{CHECK}<span>{f}</span></li>' for f in c['facts'])
    hero_vis = f'<div class="ab-facts"><h2>{c["facts_h"]}</h2><ul>{facts}</ul><p class="motto">{c["lede2"]}</p></div>'

    svc = cap_grid([dict(icon=SVC_ICON[k], h=n, p=d, link=(c['svc_cta'], href(lang, k))) for k, _, n, _, d, _ in SERVICES[lang]])
    rd = (f'<p class="lede rv" style="margin-bottom:24px">{c["rd_p"]}</p>'
          + f'<div class="rd-pts rv">{check_list(c["rd_pts"], cols=3)}</div>' + product_strip(lang, c))

    fn, fr, fb = c['founder']
    founder = (f'<li class="founder"><span class="av" aria-hidden="true">YC</span><h3>{fn}</h3><p class="role">{fr}</p><p>{fb}</p>'
               f'{tlink("LinkedIn", "https://www.linkedin.com/in/yufanchen8/")}</li>')
    areas = ''.join(f'<li><span class="ic">{ICONS[a["icon"]]}</span><h3>{a["h"]}</h3><p>{a["p"]}</p></li>' for a in c['areas'])
    tags = f'<p class="tags rv"><b>{c["tags_lab"]}</b>' + ''.join(f'<span>{x}</span>' for x in c['tags']) + '</p>'
    team = f'<ul class="caps c3 team rv">{founder}{areas}</ul>{tags}'

    whys = ''.join(f'<li class="rv"><span class="ic">{i}</span><h3>{hh}</h3><p>{p}</p></li>' for i, hh, p in h['whys'])
    why = f'''<section class="sec" id="why-us" aria-labelledby="why-h">
  <div class="wrap why">
    <div class="rv"><h2 class="h2" id="why-h">{h['why_h2']}</h2></div>
    <ul class="why-list">{whys}</ul>
  </div>
</section>'''

    co = '<dl class="co rv">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in c['co']) + '</dl>'
    faq_html, faq_ld = faq_block(lang, c['faq'], muted=True)

    sections = [
        section('services', c['svc_h2'], svc, lede=c['svc_lede'], muted=True),
        section('rd', c['rd_h2'], rd, foot=btn(c['rd_cta'], href(lang, 'products'), 'ghost', arrow=True)),
        section('team', c['team_h2'], team, lede=c['team_lede'], muted=True),
        why,
        section('process', h['pr_h2'], steps(h['steps']), muted=True),
        section('company', c['co_h2'], co),
        faq_html,
        dual_cta(lang),
    ]

    org = {'@type': 'Organization', '@id': BASE + '/#org', 'name': '夏裕科技股份有限公司', 'alternateName': ['Ship to Live', '夏裕科技', 'Xiayu Technology'],
           'legalName': '夏裕科技股份有限公司', 'taxID': '90173045', 'foundingDate': '2022', 'url': BASE + '/', 'email': 'yufan@shiptolive.com',
           'logo': BASE + '/assets/logo/logo-512.png', 'slogan': '敢想。敢作。敢創新。', 'description': c['org_desc'],
           'address': {'@type': 'PostalAddress', 'addressLocality': 'Taipei', 'addressRegion': 'Taipei City', 'addressCountry': 'TW'},
           'parentOrganization': {'@type': 'Organization', '@id': BASE + '/#entity-us', 'name': 'QY LLC', 'legalName': 'QY LLC', 'foundingDate': '2016',
                                  'address': {'@type': 'PostalAddress', 'addressLocality': 'San Diego', 'addressRegion': 'CA', 'addressCountry': 'US'}},
           'areaServed': [{'@type': 'Country', 'name': 'Taiwan'}, {'@type': 'Place', 'name': 'Europe'}, {'@type': 'Place', 'name': 'North America'}],
           'knowsLanguage': ['zh-Hant', 'en'],
           'founder': {'@type': 'Person', '@id': BASE + '/#yufan', 'name': 'Yufan Chen', 'jobTitle': 'Founder & CTO', 'sameAs': ['https://www.linkedin.com/in/yufanchen8/']},
           'sameAs': [LI_URL, 'https://www.crunchbase.com/organization/ship-to-live', 'https://clutch.co/profile/ship-live', 'https://www.sortlist.com/agency/ship-to-live',
                      LINE_URL, FB_URL, IG_URL],
           'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': '夏裕科技 services' if zh else 'Ship to Live services', 'itemListElement': [
               {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'url': BASE + href(lang, k)}} for k, _, n, _, _, _ in SERVICES[lang]]}}
    page_ld = {'@type': 'AboutPage', 'name': c['title'], 'url': BASE + href(lang, SLUG), 'about': {'@id': BASE + '/#org'}}

    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumb'], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['b1'], href(lang, 'contact'), 'primary'), (c['b2'], '#services', 'ghost')],
                      visual=hero_vis, sections=sections, ld=[page_ld, org, faq_ld], css=CSS)
