"""/new/case-studies/ and /en/new/case-studies/: 成功案例 / Case Studies (spec 4 S05, 5).
Copy: content/case-studies.md. Only work already public on the live site (/website/#work, /software/#work, /line-ai/).
Labels: 客戶專案 (client), 網站作品 (Azure Waves + SHX, neutral until Yufan confirms), 自有產品, 內部系統.
No Travis / TalentSmartEQ / LEADx, no results numbers, no 「為什麼沒有成效數字？」 FAQ (REVIEW must-fix).
Logo wall = same set as the home (home.LOGOS).
"""
from common import *
import home as H

SLUG = 'case-studies'

C = {
 'zh': dict(
  title='成功案例：網站、軟體系統、App 與 AI 應用｜夏裕科技',
  desc='夏裕科技設計建置的網站、自主開發的軟體系統與 App，以及我們實際使用的 AI 客服設定。網站作品都還在線上，可以直接打開看。',
  crumb='成功案例', h1='成功案例', en='Case Studies',
  sub='用技術解決真實的商業問題。', lede='探索我們如何將商業需求轉化為網站、系統與數位產品。',
  b1='預約專案諮詢', b2='預約免費諮詢',
  hero_alt='Jeanify：聖地牙哥房地產經紀人 Jean Riley 的網站首頁，由夏裕科技設計建置',
  filter='作品分類', chips=[('web', '網站'), ('systems', '軟體系統'), ('apps', 'App'), ('ai', 'AI 應用')],
  web_h2='網站', web_lede='以下是我們設計建置、目前仍在線上的網站。點開可以直接看。', go_web='查看網站',
  web=[
   ('客戶專案・網站', 'Jeanify（Jean Riley）', '聖地牙哥房地產經紀人網站。', 'https://www.soldbyjean.com/', 'jean', 'Jeanify：聖地牙哥房地產經紀人 Jean Riley 的網站首頁'),
   ('網站作品', 'Azure Waves Realty', '聖地牙哥物業管理公司網站。', 'https://www.azwrealty.com/', 'azw', 'Azure Waves Realty 網站首頁'),
   ('網站作品', 'SHX 夏裕企業顧問', 'ESG 企業訓練網站。', 'https://www.shxtraining.com/', 'shx', 'SHX 夏裕企業顧問：ESG 企業訓練網站首頁'),
   ('自有產品・網站', 'Tally 官網', '計時與請款 App 官網（英文）。', TALLY_URL, 'tally', 'Tally 官網首頁'),
   ('自有產品・網站', 'Tadapop 官網', '習慣挑戰 App 官網（英文）。', TADAPOP_URL, 'tadapop', 'Tadapop 官網首頁'),
  ],
  web_more=('了解網站設計與數位平台', '@website'),
  sys_h2='軟體系統', go_sys='了解產品', go_sw='了解軟體開發',
  systems=[
   ('自有產品・軟體系統', '夏裕 AI 曝光引擎', 'AI 搜尋分析與成效後台，客戶登入就能看到檢測結果。', '@ai-visibility-engine', 'eng2', '夏裕 AI 曝光引擎後台：每月檢測趨勢與各 AI 助理結果（範例公司，示意資料）', True),
   ('內部系統・軟體', '線上合約簽署系統', '線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約。', '@software#work', 'con', '線上合約簽署系統：甲乙雙方簽名與用印畫面（示意資料）', True),
   ('內部系統・軟體', 'Tadapop 營運後台', 'App 的即時營運後台：用戶、挑戰、回報與閃退，一個畫面看完。', '@software#work', 'tadapop-admin', 'Tadapop 營運後台：用戶、挑戰、回報與閃退', False),
  ],
  apps_h2='App', go_app='前往網站',
  apps=[
   ('自有產品・App', 'Tally', '給律師與顧問的工時記錄與請款 App（iPhone、Mac 與網頁版）。', TALLY_URL, 'phone', 'Tally App 計時畫面（示意資料）', True),
   ('自有產品・App', 'Tadapop', '和朋友一起養成習慣的 App（iPhone、iPad 與 Android）。', TADAPOP_URL, 'tadapop', 'Tadapop 官網：和朋友一起養成習慣的 App', False),
  ],
  ai_h2='AI 應用', ai_cat='自有產品・AI 客服', ai_name='夏裕科技 LINE 官方帳號 AI 客服',
  ai_p='我們自己的 LINE 官方帳號用的就是這套設定：AI 幾秒內回覆，用中文問就回中文，用英文問就回英文；問到報價、合約或付款，或想找真人，負責人收到通知後親自回覆。',
  ai_b1='加 LINE 親自問問看', ai_b2='了解 AI 應用與智慧客服', ai_cap='示意圖',
  ai_note='夏裕 AI 曝光引擎也用到 AI：請見', ai_note_l='軟體系統',
  logos_h2='合作客戶',
  faq=[
   ('這些作品可以直接看嗎？', '可以。網站作品都還在線上，點開就能看；自有產品附官網連結。系統畫面因為含客戶資料，以示意資料呈現。'),
   ('我的產業不在這裡，也能做嗎？', '可以。我們依照企業實際需求，設計及開發網站、系統與 App。先把需求談清楚，確認範圍、時程與費用後再開始，依專案報價。'),
  ],
 ),
 'en': dict(
  title='Case Studies: Websites, Software, Apps and AI | Ship to Live',
  desc='Websites we designed and built, software and apps we develop and run, and the AI customer service we use ourselves. Every live site is one click away.',
  crumb='Case Studies', h1='Case Studies', en='',
  sub='Technology That Solves Real Business Problems.', lede='Explore how we turn business needs into websites, systems and digital products.',
  b1='Discuss Your Project', b2='Book a free consultation',
  hero_alt='Jeanify: home page of San Diego Realtor Jean Riley, designed and built by Ship to Live',
  filter='Categories', chips=[('web', 'Websites'), ('systems', 'Software systems'), ('apps', 'Apps'), ('ai', 'AI solutions')],
  web_h2='Websites', web_lede='Live sites we designed and built. Open any of them to look around.', go_web='Visit website',
  web=[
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
   ('Internal system · Software', 'Tadapop Mission Control', 'Live operations dashboard for the app: users, challenges, reports and crashes on one screen.', '@software#work', 'tadapop-admin', 'Tadapop Mission Control: users, challenges, reports and crashes', False),
  ],
  apps_h2='Apps', go_app='Visit website',
  apps=[
   ('Our product · App', 'Tally', 'A billable-time and invoicing app for lawyers and consultants (iPhone, Mac and web).', TALLY_URL, 'phone', 'Tally app timer screen (sample data)', True),
   ('Our product · App', 'Tadapop', 'A habit app you use with friends (iPhone, iPad and Android).', TADAPOP_URL, 'tadapop', 'Tadapop website: a habit app you use with friends', False),
  ],
  ai_h2='AI solutions', ai_cat='Our product · AI customer service', ai_name="Ship to Live's own LINE Official Account",
  ai_p='Our own LINE Official Account runs this exact setup. The AI replies in seconds, in the language you write in; quotes, contracts, payments or a request for a person go to the owner, who replies on LINE.',
  ai_b1='Add us on LINE', ai_b2='AI Solutions & Intelligent Support', ai_cap='Illustration',
  ai_note='The AI Visibility Engine also runs on AI: see', ai_note_l='Software systems',
  logos_h2='Clients',
  faq=[
   ('Can I see the work?', 'Yes. The websites are live, so you can open them. Our own products link to their sites. System screens use sample data because the real ones contain client information.'),
   ("My industry isn't here. Can you still help?", 'Yes. We design and build websites, systems and apps around your needs. We agree on scope, timeline and cost first, and quote per project.'),
  ],
 ),
}

CSS = '''
.cs-filter{background:var(--color-surface);border-bottom:1px solid var(--color-border)}
.cs-filter ul{list-style:none;margin:0;padding:14px 0;display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.cs-filter b{font-size:14px;font-weight:700;color:var(--color-muted-text);margin-right:6px}
.cs-filter a{display:inline-flex;align-items:center;min-height:44px;padding:8px 18px;border-radius:var(--r-pill);border:1.5px solid var(--color-border);color:var(--color-text);font-weight:650;font-size:15px;text-decoration:none}
.cs-filter a:hover{border-color:var(--color-action);color:var(--color-action)}
.sec[id]{scroll-margin-top:calc(var(--hdr) + 8px)}
.case .vis .phv{position:relative;height:100%;background:linear-gradient(180deg,#EEF1F4,#F8F9FB)}
.case .vis .phv img{position:absolute;top:6%;left:50%;transform:translateX(-50%);width:auto;height:88%;object-fit:contain;border-radius:14px;border:4px solid #0B1118;background:#0B1118}
.ai-txt .cat{font-size:13.5px;font-weight:700;color:var(--color-action)}
.ai-txt h3{font-size:clamp(20px,1.8vw,24px);font-weight:750;line-height:1.3;margin-top:6px}
.ai-txt p{color:var(--color-muted-text);margin-top:10px}
.ai-txt .btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.ai-vis{margin:0;border-radius:var(--r);overflow:hidden;border:1px solid var(--color-border)}
.ai-vis svg{display:block;width:100%;height:auto}
.ai-cap{margin-top:12px}
.cs-logos{margin-top:0;padding-top:0;border-top:0}
@media (max-width:767px){.ai-txt .btns .btn{flex:1 1 auto}}
'''


def render(lang):
    c, t = C[lang], NAV[lang]
    u = lambda v: url(lang, v)
    sz = '(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 600px'
    hero_vis = frame(img(f'{W}/jean-desktop.webp', 1200, 750, c['hero_alt'], lazy=False, high=True, srcset=f'{W}/jean-card.webp 640w, {W}/jean-desktop.webp 1200w', sizes='(max-width: 1023px) 86vw, 560px'), bar='soldbyjean.com')
    chips = ''.join(f'<li><a href="#{k}">{n}</a></li>' for k, n in c['chips'])
    filt = f'<nav class="cs-filter" aria-label="{c["filter"]}"><div class="wrap"><ul><li><b>{c["filter"]}</b></li>{chips}</ul></div></nav>'

    web = case_grid([case_card(cat, n, d, shot(k, alt, sizes=sz, big=(i == 0)), lk, c['go_web']) for i, (cat, n, d, lk, k, alt) in enumerate(c['web'])], cols=2, feature_first=True)

    def sys_vis(k, alt):
        if k == 'con':
            return img(f'{W}/con-mobile.webp', 720, 450, alt, sizes=sz)
        return shot(k, alt, sizes=sz)
    systems = case_grid([case_card(cat, n, d, sys_vis(k, alt), u(hr), c['go_sys'] if k == 'eng2' else c['go_sw'], t['demo'] if demo else '')
                         for cat, n, d, hr, k, alt, demo in c['systems']], cols=3)

    def app_vis(k, alt):
        if k == 'phone':
            return f'<div class="phv">{img(W + "/tally-phone.webp", 480, 1069, alt, sizes="200px")}</div>'
        return shot(k, alt, sizes=sz)
    apps = case_grid([case_card(cat, n, d, app_vis(k, alt), hr, c['go_app'], t['demo'] if demo else '') for cat, n, d, hr, k, alt, demo in c['apps']], cols=2)

    ai_txt = (f'<div class="ai-txt"><span class="cat">{c["ai_cat"]}</span><h3>{c["ai_name"]}</h3><p>{c["ai_p"]}</p>'
              f'<div class="btns">{btn(c["ai_b1"], LINE_URL)}{btn(c["ai_b2"], href(lang, "ai-solutions"), "ghost")}</div>'
              f'<p>{c["ai_note"]} <a class="tlink" href="#systems">{c["ai_note_l"]} {ARR}</a></p></div>')
    ai_vis = f'<figure class="ai-vis">{V_AI}</figure><p class="ai-cap"><span class="demo-tag" style="position:static">{c["ai_cap"]}</span></p>'

    logos = ''.join(f'<li><img src="{IMG}/clients/{k}.webp" width="{w}" height="{h}" style="--h:{hh}px" alt="{a}" loading="lazy" decoding="async"></li>' for k, w, h, hh, a in H.LOGOS)
    logo_wall = f'<div class="logos cs-logos rv"><ul>{logos}</ul></div>'
    faq_html, faq_ld = faq_section(lang, c['faq'], muted=True)
    hh = H.T[lang]

    sections = [
        filt,
        section('web', c['web_h2'], web, lede=c['web_lede'], muted=True, foot=btn(c['web_more'][0], u(c['web_more'][1]), 'ghost', arrow=True)),
        section('systems', c['sys_h2'], systems),
        section('apps', c['apps_h2'], apps, muted=True),
        section('ai', c['ai_h2'], split(ai_txt, ai_vis)),
        section('clients', c['logos_h2'], logo_wall, muted=True, center=True),
        section('process', hh['pr_h2'], steps(hh['steps'])),
        faq_html,
        cta_band(hh['a_h'], hh['a_p'], (hh['a_b'], href(lang, 'contact')), (c['b2'], CAL)),
    ]
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumb'], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['b1'], href(lang, 'contact'), 'primary'), (c['b2'], CAL, 'ghost')],
                      visual=hero_vis, sections=sections, ld=[faq_ld], css=CSS,
                      preload=f'<link rel="preload" as="image" href="{W}/jean-desktop.webp" imagesrcset="{W}/jean-card.webp 640w, {W}/jean-desktop.webp 1200w" imagesizes="(max-width: 1023px) 86vw, 560px" fetchpriority="high">\n')
