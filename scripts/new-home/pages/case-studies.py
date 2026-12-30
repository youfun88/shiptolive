"""/new/case-studies/ and /en/new/case-studies/: 客戶案例 / Case Studies (spec 4 S05, 5).
Copy: content/case-studies.md. Only work already public on the live site (/website/#work, /software/#work).
Spec v1.2 5.3: the AI 應用 group (our own LINE account as a case) is removed for now, with its filter chip.
Labels: 客戶專案 (client), 網站作品 (Azure Waves + SHX, neutral until Yufan confirms; same label on /website/ and the home), 自有產品, 內部系統.
LEADx: page card only (Yufan 2026-12-30: they made leadx.org/eq3/); don't claim the test system or results.
No TalentSmartEQ case, no results numbers, no 「為什麼沒有成效數字？」 FAQ (REVIEW must-fix).
TIVA: Yufan built it; the association agreed to be shown (2026-12-30).
Logo wall = same set as the home (home.LOGOS).
"""
from common import *
import home as H

SLUG = 'case-studies'

C = {
 'zh': dict(
  title='客戶案例：網站、軟體系統與 App｜夏裕科技',
  desc='夏裕科技設計建置的網站，以及自主開發的軟體系統與 App。網站作品都還在線上，可以直接打開看。',
  crumb='客戶案例', h1='客戶案例', en='Case Studies',
  sub='用技術解決真實的商業問題。', lede='探索我們如何將商業需求轉化為網站、系統與數位產品。',
  b1='預約專案諮詢', b2='預約免費諮詢',
  hero_alt='Travis Bradberry 博士的網站首頁：新書 The New Emotional Intelligence 的介紹與訂閱欄，由夏裕科技設計建置',
  filter='作品分類', chips=[('web', '網站'), ('systems', '軟體系統'), ('apps', 'App')],
  web_h2='網站', web_lede='以下是我們設計建置、目前仍在線上的網站。點開可以直接看。', go_web='查看網站',
  web=[
   ('客戶專案・網站', 'Travis Bradberry', '暢銷書《Emotional Intelligence 2.0》共同作者 Travis Bradberry 博士的新書官網，含電子報訂閱。', 'https://www.travisbradberry.com/', 'tb', 'Travis Bradberry 博士新書官網首頁'),
   ('客戶專案・網站', '台灣智匯願景協會 TIVA', '推動健康、教育與環境永續的公益社團法人官網，介紹協會理念與行動計劃，並分享最新消息、活動成果與文章。', 'https://www.tiva-esg.org/', 'tiva', '台灣智匯願景協會 TIVA 網站首頁'),
   ('客戶專案・網站', 'LEADx', '領導力發展公司 LEADx 的情緒智商測驗頁，搭配書籍《The New Emotional Intelligence》。', 'https://leadx.org/eq3/', 'leadx', 'LEADx 情緒智商測驗頁 The Emotional Intelligence Test 的標題與測驗按鈕'),
   ('客戶專案・網站', 'WU LAW INTL', '法律事務所網站，中英雙語。', 'https://wulawintl.com/', 'wulaw', 'WU LAW INTL 法律事務所網站首頁'),
   ('客戶專案・網站', 'Jeanify（Jean Riley）', '聖地牙哥房地產經紀人網站。', 'https://www.soldbyjean.com/', 'jean', 'Jeanify：聖地牙哥房地產經紀人 Jean Riley 的網站首頁'),
   ('網站作品', 'Azure Waves Realty', '聖地牙哥物業管理公司網站。', 'https://www.azwrealty.com/', 'azw', 'Azure Waves Realty 網站首頁'),
   ('網站作品', 'SHX 夏裕企業顧問', 'ESG 企業訓練網站。', 'https://www.shxtraining.com/', 'shx', 'SHX 夏裕企業顧問：ESG 企業訓練網站首頁'),
   ('自有產品・網站', 'Tally 官網', '計時與請款 App 官網（中英文）。', TALLY_URL, 'tally', 'Tally 官網首頁'),
   ('自有產品・網站', 'Tadapop 官網', '習慣挑戰 App 官網（中英文）。', TADAPOP_URL, 'tadapop', 'Tadapop 官網首頁'),
  ],
  web_more=('了解網站設計與數位平台', '@website'),
  sys_h2='軟體系統', go_sys='了解產品', go_sw='了解軟體開發',
  systems=[
   ('自有產品・軟體系統', '夏裕 AI 曝光引擎', 'AI 搜尋分析與成效後台，客戶登入就能看到檢測結果。', '@ai-visibility-engine', 'eng2', '夏裕 AI 曝光引擎後台：每月檢測趨勢與各 AI 助理結果（範例公司，示意資料）', True),
   ('內部系統・軟體', '線上合約簽署系統', '線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約。', '@software#work', 'con', '線上合約簽署系統：甲乙雙方簽名與用印畫面（示意資料）', True),
   ('內部系統・軟體', 'Tadapop 營運後台', 'App 的營運後台：每天多少人在用、新用戶有沒有留下來、系統有沒有出錯，打開就知道。', '@software#work', 'tadapop-admin', '', True),
  ],
  apps_h2='App', go_app='前往網站',
  apps=[
   ('自有產品・App', 'Tally', '給律師與顧問的工時記錄與請款 App（iPhone、Mac 與網頁版）。', TALLY_URL, 'phone', 'Tally App 計時畫面（示意資料）', True),
   ('自有產品・App', 'Tadapop', '和朋友一起養成習慣的 App（iPhone、iPad 與 Android）。', TADAPOP_URL, 'tadapop', 'Tadapop 官網：和朋友一起養成習慣的 App', True),
  ],
  logos_h2='合作客戶',
  faq=[
   ('這些作品可以直接看嗎？', '可以。網站作品都還在線上，點開就能看；自有產品附官網連結。系統畫面以示意資料呈現，不含真實客戶資料。'),
   ('我的產業不在這裡，也能做嗎？', '可以。我們依照企業實際需求，設計及開發網站、系統與 App。先把需求談清楚，確認範圍、時程與費用後再開始，依專案報價。'),
  ],
 ),
 'en': dict(
  title='Case Studies: Websites, Software and Apps | Ship to Live',
  desc='Websites we designed and built, and software and apps we develop and run. Every live site is one click away.',
  crumb='Case Studies', h1='Case Studies', en='',
  sub='Technology That Solves Real Business Problems.', lede='Explore how we turn business needs into websites, systems and digital products.',
  b1='Discuss Your Project', b2='Book a free consultation',
  hero_alt='Home page of Dr. Travis Bradberry’s website, with the book The New Emotional Intelligence and a sign-up box, designed and built by Ship to Live',
  filter='Categories', chips=[('web', 'Websites'), ('systems', 'Software systems'), ('apps', 'Apps')],
  web_h2='Websites', web_lede='Live sites we designed and built. Open any of them to look around.', go_web='Visit website',
  web=[
   ('Client project · Website', 'Travis Bradberry', 'Book site for Dr. Travis Bradberry, coauthor of the bestseller Emotional Intelligence 2.0, with newsletter sign-up.', 'https://www.travisbradberry.com/', 'tb', 'Home page of Dr. Travis Bradberry\'s book site'),
   ('Client project · Website', 'LEADx', 'Emotional intelligence test page for LEADx, a leadership development company. It accompanies the book The New Emotional Intelligence.', 'https://leadx.org/eq3/', 'leadx', 'LEADx page The Emotional Intelligence Test: title and test buttons'),
   ('Client project · Website', 'WU LAW INTL', 'Law firm website in English and Chinese.', 'https://wulawintl.com/', 'wulaw-en', 'WU LAW INTL law firm website home page'),
   ('Client project · Website', 'TIVA (Taiwan Intelligence and Vision Association)', 'Chinese-language website for a Taiwanese nonprofit that promotes health, education and sustainability.', 'https://www.tiva-esg.org/', 'tiva', 'Home page of the Taiwan Intelligence and Vision Association (TIVA) website'),
   ('Client project · Website', 'Jeanify (Jean Riley)', 'San Diego real estate website.', 'https://www.soldbyjean.com/', 'jean', 'Jeanify: home page of San Diego Realtor Jean Riley'),
   ('Website', 'Azure Waves Realty', 'San Diego property management website.', 'https://www.azwrealty.com/', 'azw', 'Azure Waves Realty website home page'),
   ('Website', 'SHX Corporate Consulting', 'ESG corporate training website.', 'https://www.shxtraining.com/', 'shx', 'SHX Corporate Consulting: ESG corporate training website home page'),
   ('Our product · Website', 'Tally website', 'Time tracking and invoicing app website.', TALLY_URL, 'tally', 'Tally website home page'),
   ('Our product · Website', 'Tadapop website', 'Habit challenge app website.', TADAPOP_URL, 'tadapop', 'Tadapop website home page'),
  ],
  web_more=('Web & Digital Platforms', '@website'),
  sys_h2='Software systems', go_sys='Explore the product', go_sw='About custom software',
  systems=[
   ('Our product · Software', 'AI Visibility Engine', 'AI search analysis and a results dashboard clients sign in to.', '@ai-visibility-engine', 'eng2', 'AI Visibility Engine dashboard: monthly check trend and per-assistant results (sample company, sample data, Chinese interface)', True),
   ('Internal system · Software', 'Online contract signing', 'Online signatures, company seals and a signing record; the full contract is emailed once both sides sign.', '@software#work', 'con', 'Online contract signing system: both parties sign and apply seals (sample data)', True),
   ('Internal system · Software', 'Tadapop Admin', 'The admin behind the app: daily users, whether new users stay, and any errors, all in one place.', '@software#work', 'tadapop-admin', '', True),
  ],
  apps_h2='Apps', go_app='Visit website',
  apps=[
   ('Our product · App', 'Tally', 'A billable-time and invoicing app for lawyers and consultants (iPhone, Mac and web).', TALLY_URL, 'phone', 'Tally app timer screen (sample data)', True),
   ('Our product · App', 'Tadapop', 'A habit app you use with friends (iPhone, iPad and Android).', TADAPOP_URL, 'tadapop', 'Tadapop website: a habit app you use with friends', True),
  ],
  logos_h2='Clients',
  faq=[
   ('Can I see the work?', 'Yes. The websites are live, so you can open them. Our own products link to their sites. System screens use sample data, with no real client data.'),
   ("My industry isn't here. Can you still help?", 'Yes. We design and build websites, systems and apps around your needs. We agree on scope, timeline and cost first, and quote per project.'),
  ],
 ),
}

CSS = '''
.sec[id]{scroll-margin-top:calc(var(--hdr) + 8px)}
.case .vis .phv{position:relative;height:100%;background:linear-gradient(180deg,#EEF1F4,#F8F9FB)}
.case .vis .phv img{position:absolute;top:6%;left:50%;transform:translateX(-50%);width:auto;height:88%;object-fit:contain;border-radius:14px;border:4px solid #0B1118;background:#0B1118}
.cs-logos{margin-top:0;padding-top:0;border-top:0}
'''


def render(lang):
    c, t = C[lang], NAV[lang]
    u = lambda v: url(lang, v)
    sz = '(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 600px'
    hero_vis = frame(img(f'{W}/tb-desktop.webp', 1200, 750, c['hero_alt'], lazy=False, high=True, srcset=f'{W}/tb-card.webp 640w, {W}/tb-desktop.webp 1200w', sizes='(max-width: 1023px) 86vw, 560px'), bar='travisbradberry.com')
    chips = ''.join(f'<li><a href="#{k}">{n}</a></li>' for k, n in c['chips'])
    filt = f'<nav class="cs-filter" aria-label="{c["filter"]}"><div class="wrap"><ul><li><b>{c["filter"]}</b></li>{chips}</ul></div></nav>'

    web = case_grid([case_card(cat, n, d, H.site_pic(k, lang) if k in ('tally', 'tadapop') else shot(k, alt, sizes=sz, big=(i == 0)), lk, c['go_web'], t['demo'] if k in ('tally', 'tadapop') else '') for i, (cat, n, d, lk, k, alt) in enumerate(c['web'])], cols=2, feature_first=True)

    def sys_vis(k, alt):
        if k == 'con':
            return contract_still(lang)
        if k == 'eng2':
            return engine_still(lang)
        if k == 'tadapop-admin':
            return tada_admin(lang, still=True)  # the card is a link
        return shot(k, alt, sizes=sz)
    systems = case_grid([case_card(cat, n, d, sys_vis(k, alt), u(hr), c['go_sys'] if k == 'eng2' else c['go_sw'], t['demo'] if demo else '')
                         for cat, n, d, hr, k, alt, demo in c['systems']], cols=3)

    def app_vis(k, alt):
        if k == 'phone':
            return f'<div class="phv">{img(W + "/tally-phone.webp", 480, 1069, alt, sizes="200px")}</div>'
        if k == 'tadapop':
            return H.tada_wide(lang)
        return shot(k, alt, sizes=sz)
    apps = case_grid([case_card(cat, n, d, app_vis(k, alt), hr, c['go_app'], t['demo'] if demo else '') for cat, n, d, hr, k, alt, demo in c['apps']], cols=2)

    marquee = H.logo_marquee('aria-labelledby="clients-h"')
    logo_wall = f'<div class="logos cs-logos rv">{marquee}</div>'
    faq_html, faq_ld = faq_section(lang, c['faq'])
    hh = H.T[lang]

    sections = [
        filt,
        section('web', c['web_h2'], web, lede=c['web_lede'], muted=True, foot=btn(c['web_more'][0], u(c['web_more'][1]), 'ghost', arrow=True)),
        section('systems', c['sys_h2'], systems),
        section('apps', c['apps_h2'], apps, muted=True),
        section('clients', c['logos_h2'], logo_wall, center=True),
        section('process', hh['pr_h2'], steps(hh['steps']), muted=True),
        faq_html,
        cta_band(hh['a_h'], hh['a_p'], (hh['a_b'], href(lang, 'contact')), (c['b2'], CAL)),
    ]
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumb'], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['b1'], href(lang, 'contact'), 'primary'), (c['b2'], CAL, 'ghost')],
                      visual=hero_vis, sections=sections, ld=[faq_ld], css=CSS,
                      preload=f'<link rel="preload" as="image" href="{W}/tb-desktop.webp" imagesrcset="{W}/tb-card.webp 640w, {W}/tb-desktop.webp 1200w" imagesizes="(max-width: 1023px) 86vw, 560px" fetchpriority="high">\n')
