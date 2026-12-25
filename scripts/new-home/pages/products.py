"""/new/products/ and /en/new/products/: 自主研發產品 / Our Products (spec 1, 4 S04, 5).
Copy: content/products.md (live /software/#work, /about/#rd, /ai-visibility-engine/ FAQ, home S04).
Only our own products and internal systems; no Hatchy, no skills shop (REVIEW decision Q1). No user counts or ratings.
FAQ 3 avoids 「試用」 wording (REVIEW must-fix).
"""
from common import *

SLUG = 'products'

C = {
 'zh': dict(
  title='自主研發產品：夏裕 AI 曝光引擎、Tally、Tadapop｜夏裕科技',
  desc='夏裕科技自主研發的軟體產品：AI 搜尋分析平台「夏裕 AI 曝光引擎」、律師與顧問的工時與請款 App「Tally」、和朋友一起養成習慣的 App「Tadapop」，以及我們每天使用的內部系統。',
  crumbs=['自主研發產品'], h1='自主研發產品', en='Our Products',
  sub='我們不只開發軟體，也打造自己的產品。',
  lede='從產品構想、系統架構、介面設計到正式上線，我們將技術轉化為實際運作的數位產品。',
  b1='討論您的專案', b2='看軟體開發服務',
  hero_alt='夏裕 AI 曝光引擎後台：每月檢測趨勢與各 AI 助理結果（範例公司，示意資料）', hero_cap='畫面為示意資料，以「範例公司」呈現',
  eng_flag='旗艦產品', eng_h2='夏裕 AI 曝光引擎', eng_one='AI 搜尋分析與品牌能見度管理平台',
  eng_p='用客戶會問的問題詢問 ChatGPT、Gemini 等 AI，記錄哪些回答提到您、推薦了哪些同業，並整理出網站優先改善的項目。客戶登入就能看到檢測結果。',
  eng_feats=['AI 品牌曝光檢測', '競爭同業分析', '網站優化建議', '持續追蹤與成效報告'],
  eng_b1='探索產品', eng_b2='免費 AI 曝光檢測',
  eng_alt='夏裕 AI 曝光引擎：檢測時間軸逐次點開的畫面（範例公司，名稱已匿名，示意資料）',
  tally_one='專為律師及專業顧問打造的工時與請款系統', tally_p='給律師與顧問的工時記錄與請款 App，iPhone、Mac 與網頁版。',
  tally_alt='Tally 官網：給律師與顧問的計時與請款 App',
  tada_one='結合社群互動與目標管理的習慣養成 App', tada_p='和朋友一起養成習慣的 App，iPhone、iPad 與 Android。',
  tada_alt='Tadapop 官網：和朋友一起養成習慣的 App',
  go='探索產品', own='自有產品',
  int_h2='我們每天使用的內部系統', int_lede='以下是我們自己開發、目前正在使用的系統。',
  internal=[
   ('內部系統', '線上合約簽署系統', '線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約。', 'con', '線上合約簽署系統：甲乙雙方簽名與用印畫面（示意資料）', True),
   ('內部系統', 'Tadapop 營運後台', 'App 的即時營運後台：用戶、挑戰、回報與閃退，一個畫面看完。', 'tadapop-admin', 'Tadapop 營運後台：用戶、挑戰、回報與閃退', False),
  ],
  how_h2='自己設計、自己開發、自己維護',
  how=['<b>自己設計</b>：系統架構、資料庫與介面都由我們規劃', '<b>自己開發</b>：從程式、資料整合到雲端部署', '<b>自己維護</b>：每天實際運作，持續改善'],
  how_p='我們也將自主研發累積的技術經驗運用於客戶專案，提供更符合實際需求的解決方案。', how_link=('客製化軟體開發', '@software'),
  faq=[
   ('這些產品是夏裕科技自己開發的嗎？', '是。夏裕 AI 曝光引擎、Tally 和 Tadapop 都是夏裕科技自主研發的產品，從系統架構、程式開發到雲端部署都由我們自己做，也由我們維護。'),
   ('可以幫我們開發類似的系統或 App 嗎？', '可以。我們依照企業需求開發企業系統、App、預約與會員平台，先把需求談清楚，確認功能範圍、時程與費用後再開始，依專案報價。'),
   ('可以先免費看看 AI 怎麼介紹我的公司嗎？', '可以先申請免費 AI 曝光檢測：提供網站網址與主要服務城市，1–2 個工作天內回覆報告，告訴您 AI 有沒有提到您、推薦了哪些同業、最該先改善的地方。'),
  ],
  cta_h='有產品構想，想找人一起做出來？', cta_p='告訴我們您的需求，我們會在 1–2 個工作天內回覆。', cta1='討論您的專案', cta2='預約免費諮詢',
 ),
 'en': dict(
  title='Our Products: AI Visibility Engine, Tally, Tadapop | Ship to Live',
  desc='Software we built and run ourselves: the AI Visibility Engine for AI search analytics, Tally for billable time and invoicing, Tadapop for building habits with friends, and the internal systems we use every day.',
  crumbs=['Our Products'], h1='Our Products', en='',
  sub="We don't just build software. We build our own products.",
  lede='From concept and architecture to interface design and launch, we turn technology into working digital products.',
  b1='Discuss Your Project', b2='Custom software development',
  hero_alt='AI Visibility Engine dashboard: monthly check trend and per-assistant results (sample company, sample data, Chinese interface)', hero_cap='Sample data for a sample company (Chinese interface)',
  eng_flag='Flagship', eng_h2='AI Visibility Engine', eng_one='AI Search Analytics & Brand Visibility Platform',
  eng_p='It asks ChatGPT, Gemini and other AI assistants the questions your customers ask, records which answers mention you and which competitors they recommend, and lists what to improve on your site first. Clients sign in to see the results.',
  eng_feats=['Brand Visibility Analysis', 'Competitor Insights', 'Website Recommendations', 'Ongoing Monitoring & Reports'],
  eng_b1='Explore Product', eng_b2='Free AI Visibility Check',
  eng_alt='AI Visibility Engine: clicking through the check timeline (sample company, names anonymized, sample data)',
  tally_one='Time Tracking & Billing for Legal and Professional Services', tally_p='A billable-time and invoicing app for lawyers and consultants (iPhone, Mac and web).',
  tally_alt='Tally website: a billable time and invoicing app for lawyers and consultants',
  tada_one='Social Habit-Building App', tada_p='A habit app you use with friends (iPhone, iPad and Android).',
  tada_alt='Tadapop website: a habit app you use with friends',
  go='Explore Product', own='Our product',
  int_h2='Internal systems we use every day', int_lede='Systems we built ourselves and use today.',
  internal=[
   ('Internal system', 'Online contract signing', 'Online signatures, company seals and a signing record; the full contract is emailed once both sides sign.', 'con', 'Online contract signing system: both parties sign and apply seals (sample data)', True),
   ('Internal system', 'Tadapop Mission Control', 'Live operations dashboard for the app: users, challenges, reports and crashes on one screen.', 'tadapop-admin', 'Tadapop Mission Control: users, challenges, reports and crashes', False),
  ],
  how_h2='How we build products',
  how=['<b>Designed in-house</b>: architecture, database and interface', '<b>Built in-house</b>: from code and data integration to cloud deployment', '<b>Run every day</b>: and improved as we use it'],
  how_p='What we learn building our own products goes straight into client work, so the solutions fit real needs.', how_link=('Custom Software Development', '@software'),
  faq=[
   ('Did Ship to Live build these products?', 'Yes. The AI Visibility Engine, Tally and Tadapop are our own products. We design, build and maintain them ourselves, from architecture and code to cloud deployment.'),
   ('Can you build a similar system or app for us?', 'Yes. We build business systems, apps, and booking and membership platforms. We agree on scope, timeline and cost first, and quote per project.'),
   ('Can I see what AI says about my company for free?', 'Yes, with the free AI visibility check: send your website and the main city you serve, and you get a report within 1–2 business days showing whether AI mentions you, which competitors it recommends and what to fix first.'),
  ],
  cta_h='Have a product idea you want built?', cta_p='Tell us what you need. We reply within 1–2 business days.', cta1='Discuss Your Project', cta2='Book a free consultation',
 ),
}

CSS = '''
.pr-txt .tag-f{margin-bottom:14px}
.pr-txt .one{font-size:clamp(18px,1.6vw,21px);font-weight:700;margin-top:10px;line-height:1.45}
.pr-txt .desc{color:var(--color-muted-text);margin-top:12px}
.pr-txt .feats{margin:22px 0 26px}
.pr-txt .btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.pr-vis{margin:0;position:relative}
.pr-vis .frame{width:100%}
.pr-vis figcaption{margin-top:14px}
.pr-vis .demo-tag{position:static}
.how-p{margin-top:20px;max-width:46em;color:var(--color-muted-text)}
@media (max-width:767px){'''


def render(lang):
    c, t = C[lang], NAV[lang]
    u = lambda v: url(lang, v)
    sizes = '(max-width: 1023px) 92vw, 680px'
    hero_vis = frame(img(f'{W}/eng2-desktop.webp', 1200, 750, c['hero_alt'], lazy=False, high=True, srcset=f'{W}/eng2-card.webp 640w, {W}/eng2-desktop.webp 1200w', sizes='(max-width: 1023px) 86vw, 560px'))

    # flagship
    eng_pic = (f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="{W}/eng2-card.webp"><img src="{W}/eng-anim.webp" width="960" height="600" alt="{c["eng_alt"]}" loading="lazy" decoding="async"></picture>')
    eng_txt = (f'<div class="pr-txt"><span class="tag-f">{c["eng_flag"]}</span><p class="one">{c["eng_one"]}</p><p class="desc">{c["eng_p"]}</p>'
               f'{check_list(c["eng_feats"])}<div class="btns">{btn(c["eng_b1"], href(lang, "ai-visibility-engine"))}{btn(c["eng_b2"], href(lang, "ai-visibility-engine", "check"), "ghost")}</div></div>')
    eng_vis = f'<figure class="pr-vis">{frame(eng_pic)}<figcaption class="demo-tag">{t["demo"]}</figcaption></figure>'

    def product(one, p, go_url, vis):
        txt = (f'<div class="pr-txt"><span class="tag-f">{c["own"]}</span><p class="one">{one}</p><p class="desc">{p}</p>'
               f'<div class="btns">{btn(c["go"], go_url)}</div></div>')
        return txt, vis

    tally_vis = (f'<figure class="pr-vis">{frame(shot("tally", c["tally_alt"], sizes=sizes, big=True), bar="tallybillable.com")}'
                 '</figure>')
    tada_vis = f'<figure class="pr-vis">{frame(shot("tadapop", c["tada_alt"], sizes=sizes, big=True), bar="tadapop.app")}</figure>'
    tl, tr = product(c['tally_one'], c['tally_p'], TALLY_URL, tally_vis)
    dl, dr = product(c['tada_one'], c['tada_p'], TADAPOP_URL, tada_vis)

    internal = case_grid([case_card(cat, n, d, (img(f'{W}/con-mobile.webp', 720, 450, alt, sizes='(max-width: 767px) 92vw, 600px') if k == 'con'
                                                else shot(k, alt, sizes='(max-width: 767px) 92vw, 600px')), demo=t['demo'] if demo else '')
                          for cat, n, d, k, alt, demo in c['internal']], cols=2)
    how = check_list(c['how'], cols=3) + f'<p class="how-p rv">{c["how_p"]} {tlink(c["how_link"][0], u(c["how_link"][1]))}</p>'
    faq_html, faq_ld = faq_section(lang, c['faq'])

    sections = [
        section('engine', c['eng_h2'], split(eng_txt, eng_vis), muted=True),
        section('tally', 'Tally', split(tl, tr)),
        section('tadapop', 'Tadapop', split(dl, dr, flip=True), muted=True),
        section('internal', c['int_h2'], internal, lede=c['int_lede']),
        section('how', c['how_h2'], how, muted=True),
        faq_html,
        cta_band(c['cta_h'], c['cta_p'], (c['cta1'], href(lang, 'contact')), (c['cta2'], CAL)),
    ]
    apps = [
        {'@type': 'SoftwareApplication', '@id': BASE + href(lang, 'ai-visibility-engine') + '#product', 'name': '夏裕 AI 曝光引擎' if lang == 'zh' else 'Ship to Live AI Visibility Engine', 'applicationCategory': 'BusinessApplication',
         'operatingSystem': 'Web', 'url': BASE + href(lang, 'ai-visibility-engine'), 'description': c['eng_one']},
        {'@type': 'SoftwareApplication', 'name': 'Tally', 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'iOS, macOS, Web', 'url': TALLY_URL, 'description': c['tally_one']},
        {'@type': 'SoftwareApplication', 'name': 'Tadapop', 'applicationCategory': 'LifestyleApplication', 'operatingSystem': 'iOS, iPadOS, Android', 'url': TADAPOP_URL, 'description': c['tada_one']},
    ]
    for a in apps:
        a['publisher'] = {'@id': BASE + '/#org'}
    item_list = {'@type': 'ItemList', 'name': c['h1'], 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': a} for i, a in enumerate(apps)]}
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['b1'], href(lang, 'contact'), 'primary'), (c['b2'], href(lang, 'software'), 'ghost')],
                      visual=hero_vis, caption=c['hero_cap'], sections=sections, ld=[item_list, faq_ld], css=CSS,
                      preload=f'<link rel="preload" as="image" href="{W}/eng2-desktop.webp" imagesrcset="{W}/eng2-card.webp 640w, {W}/eng2-desktop.webp 1200w" imagesizes="(max-width: 1023px) 86vw, 560px" fetchpriority="high">\n')
