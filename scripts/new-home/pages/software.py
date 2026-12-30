"""/new/software/ and /en/new/software/: 客製化軟體開發 / Custom Software Development (spec 5).
Copy reused from the live page (scripts/v2/bodies/{zh,en}/software.html). Links: '@key' = route in common.NEW/LIVE.
"""
from common import *
from home import tada_wide, tally_wide
from pics import pics

SLUG = 'software'

C = {
 'zh': dict(
  title='台北軟體開發公司：客製化軟體、企業內部系統與 App｜夏裕科技',
  desc='夏裕科技是台北的軟體開發公司，依您的流程開發企業內部系統、App、預約與會員平台，也做系統整合與既有系統維護。先談清楚需求、時程與費用再開始，分階段交付，依專案報價。',
  crumbs=['服務與解決方案', '客製化軟體開發'],
  h1='客製化軟體開發', en='Custom Software Development',
  sub='讓軟體配合您的工作，而不是讓工作配合軟體。',
  lede='夏裕科技是台北的軟體開發公司，依照企業實際需求，設計及開發內部管理系統、App 與商業應用軟體。無論是建立新系統、整合現有工具，還是改善老舊系統，都能找到適合的做法。',
  fit_h2='什麼時候適合客製化開發？',
  fit=['現成軟體不合用，流程只好遷就軟體。', '同樣的資料要在好幾個地方重複輸入。', '想把服務做成 App，讓客戶直接預約、管理會員。', '舊系統還在用，但越來越難維護。'],
  cta1='討論您的開發需求', cta2='預約免費諮詢',
  hero_alt='夏裕科技開發的線上合約簽署系統，簽名、用印與簽署紀錄（示意資料）',
  hero_cap='我們開發的系統：線上合約簽署系統與 Tally App（示意資料）',
  items_h2='服務項目', items_lede='新系統、既有系統、App 與流程自動化，依您的情況選擇做法。',
  items=[
   dict(icon='full', h='企業內部系統開發', p='我們做過許多企業的內部系統。依公司營運流程建立管理系統，減少重複作業，讓資訊管理更有效率。', link=('企業管理系統與 CRM', '@crm')),
   dict(icon='app', h='App 開發', p='依照使用需求開發行動應用程式，提供完整的操作介面與後台管理功能。'),
   dict(icon='cal', h='預約與會員平台', p='開發線上預約、會員管理、客戶資料及服務管理系統。'),
   dict(icon='link', h='系統整合', p='串接現有軟體、資料庫及 API，讓不同系統之間可以交換資料。', link=('系統整合與流程自動化', '@system-integration')),
   dict(icon='tool', h='既有系統維護', p='協助維護、升級及改善現有系統，不需要每次都重新開發。'),
   dict(icon='ai', h='AI 流程自動化', p='將 AI 技術導入文件處理、資料整理及日常工作流程。', link=('AI 智慧客服', '@ai-solutions')),
  ],
  work_h2='軟體作品', work_lede='以下是我們自己開發、目前正在使用的系統與 App。',
  work=[
   dict(key='eng', cat='自有產品', name='夏裕 AI 曝光引擎', desc='AI 搜尋分析與成效後台，客戶登入就能看到檢測結果。', alt='夏裕 AI 曝光引擎：AI 搜尋分析與成效後台（示意資料）', url='@ai-visibility-engine', go='了解產品', demo=True),
   dict(key='con', cat='內部系統', name='線上合約簽署系統', desc='線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約。', alt='線上合約簽署系統：線上簽名、用印與簽署紀錄（示意資料）', demo=True),
   dict(key='tally', cat='自有產品', name='Tally', desc='給律師與顧問的工時記錄與請款 App（iPhone、Mac 與網頁版）。', alt='Tally：給律師與顧問的工時記錄與請款 App', url=TALLY_URL, go='前往網站', demo=True),
   dict(key='tadapop', cat='自有產品', name='Tadapop', desc='和朋友一起養成習慣的 App（iPhone、iPad 與 Android）。', alt='Tadapop：和朋友一起養成習慣的 App', url=TADAPOP_URL, go='前往網站', demo=True),
   dict(key='tadapop-admin', cat='內部系統', name='Tadapop 營運後台', desc='App 的營運後台：每天多少人在用、新用戶有沒有留下來、系統有沒有出錯，打開就知道。', demo=True),
  ],
  work_more=('查看所有客戶案例', '@case-studies'), work_prod=('自主研發產品總覽', '@products'),
  how_h2='服務特色', how_lede='先談清楚、分段交付、能沿用的就不重做。',
  how=[
   dict(h='先把需求談清楚', p='規劃功能、開發方式及費用，確認後再開始。'),
   dict(h='開發進度看得見', p='分階段開發，定期提供可以操作的版本。'),
   dict(h='不花不必要的錢', p='現有工具能解決的問題，就不必全部重新開發。'),
   dict(h='開發效率與品質兼顧', p='運用 AI 工具提升效率，並由工程師進行程式審查與功能測試。'),
  ],
  steps_h2='軟體怎麼做：分階段交付，每一步都看得到',
  steps=[
   ('需求訪談與流程盤點', 'Discovery', '了解目前怎麼做事、哪裡重複或容易出錯，盤點現有的工具與資料。'),
   ('功能規格與報價', 'Scope & Quote', '整理功能範圍與優先順序，確認時程與費用後再開始，依專案報價。'),
   ('分階段開發', 'Staged Development', '每個階段都提供可以試用的版本，您邊用邊回饋，方向隨時可以調整。'),
   ('測試、資料轉移與上線', 'Testing & Launch', '完整測試，把舊資料轉進新系統，確認無誤後正式上線。'),
   ('維護與擴充', 'Support & Growth', '依需求持續維護、升級，或在既有系統上加新功能。'),
  ],
  note=('也能把 AI 接進您的流程：文件整理、客服回覆、資料比對。', ('了解 AI 智慧客服', '@ai-solutions')),
  guide=('第一次找人開發系統？先看每個步驟要做什麼、費用看哪些項目。', ('軟體開發流程與費用', '/software/development-process/')),
  faq=[
   ('現成軟體不好用，該找人客製化開發嗎？', '先看差距有多大。只差一兩個功能，或只是資料沒有互通，通常先做系統整合就好；如果每天的工作都要繞過軟體，或同樣的資料要重複輸入好幾次，才值得客製。我們會先盤點您現有的工具，能沿用的就不重做。'),
   ('台北有推薦的軟體開發公司嗎？', '台北的軟體開發公司很多，先看三件事：有沒有做過類似的系統、能不能分階段看到可操作的版本、上線後誰維護。夏裕科技是其中一家，總部在台北，做過許多企業的內部系統，也自主研發夏裕 AI 曝光引擎、Tally 和 Tadapop，適合現成軟體不合用、需要客製系統或 App 的公司。'),
   ('軟體開發公司和接案工程師差在哪？', '接案工程師適合範圍小、需求明確的工作。軟體開發公司適合需要規劃、設計、測試和長期維護的系統。不論找誰，簽約前都要確認原始碼和帳號歸誰、上線後由誰維護。'),
   ('軟體開發費用怎麼算？', '依專案報價。費用主要看功能多少、使用者角色、要串接哪些系統、舊資料要不要轉移，以及是否需要 App。我們先談清楚需求，規劃功能、開發方式及費用，您確認後再開始。'),
   ('開發過程中看得到進度嗎？', '看得到。我們分階段開發，定期提供可以操作的版本。'),
   ('可以開發 iPhone 和 Android App 嗎？', '可以。我們用同一套程式開發 iPhone 與 Android 版本，並協助上架。'),
   ('可以接手維護既有系統嗎？', '可以。我們協助維護、升級及改善現有系統，不需要每次都重新開發。'),
   ('開發時會使用 AI 嗎？', '會。我們運用 AI 工具提升開發效率，並由工程師進行程式審查與功能測試。'),
  ],
  form_h2='有想建立或改善的系統嗎？',
  form_intro='告訴我們目前的工作流程、想改善的地方與希望的時程，我們將於 1–2 個工作天內回覆。確認功能範圍、時程與費用後再開始，依專案報價。',
  form_ph='您的網站或系統現況、想解決的問題、希望的時程',
 ),
 'en': dict(
  title='Software Development Company in Taipei: Custom Systems & Apps | Ship to Live',
  desc='Business systems, apps, booking and membership platforms, system integration and AI workflow automation for clients in Taiwan, Europe and North America. Scope agreed first, quoted per project.',
  crumbs=['Services & Solutions', 'Custom Software Development'],
  h1='Custom Software Development', en='',
  sub='Software that fits the way you work, not the other way around.',
  lede="Ship to Live is a software development company in Taipei. We build internal business systems, mobile apps and management systems tailored to your operations. Whether it's a new system, connecting the tools you already use, or fixing an aging one, we find the approach that fits.",
  fit_h2='When custom software makes sense',
  fit=["Off-the-shelf software doesn't fit, so your process bends around it.", 'The same data gets typed into several places.', 'You want an app where customers book and manage their membership.', "An old system still runs, but it's getting harder to maintain."],
  cta1='Discuss Your Project', cta2='Book a free consultation',
  hero_alt='An online contract signing system built by Ship to Live: signatures, company seals and a signing record (sample data)',
  hero_cap='Software we built: an online contract signing system and the Tally app (sample data)',
  items_h2='What we build', items_lede='New systems, existing systems, apps and workflow automation, with the approach that fits your situation.',
  items=[
   dict(icon='full', h='Internal business systems', link=('Management Systems & CRM', '@crm'), p='We have built internal systems for many companies: management systems that match how your company runs, with less repetitive work and better-organized information.'),
   dict(icon='app', h='App development', p='Mobile apps built around how people will use them, with a full interface and an admin back end.'),
   dict(icon='cal', h='Booking and membership platforms', p='Online booking, membership, customer records and service management.'),
   dict(icon='link', h='System integration', p='Connect your existing software, databases and APIs so different systems can share data.', link=('System Integration & Automation', '@system-integration')),
   dict(icon='tool', h='Existing system maintenance', p='Maintain, upgrade and improve the systems you already have, without rebuilding every time.'),
   dict(icon='ai', h='AI workflow automation', p='Bring AI into document handling, data cleanup and everyday workflows.', link=('AI Customer Support', '@ai-solutions')),
  ],
  work_h2='Software we built', work_lede='Systems and apps we built ourselves and use today.',
  work=[
   dict(key='eng', cat='Our product', name='AI Visibility Engine', desc='AI search analysis and a results dashboard clients sign in to.', alt='AI Visibility Engine: AI search analysis and results dashboard (sample data, Chinese interface)', url='@ai-visibility-engine', go='Explore the product', demo=True),
   dict(key='con', cat='Internal system', name='Online contract signing', desc='Online signatures, company seals and a signing record; the full contract is emailed once both sides sign.', alt='Online contract signing system: signatures, seals and a signing record (sample data)', demo=True),
   dict(key='tally', cat='Our product', name='Tally', desc='A billable-time and invoicing app for lawyers and consultants (iPhone, Mac and web).', alt='Tally: a billable-time and invoicing app for lawyers and consultants', url=TALLY_URL, go='Visit website', demo=True),
   dict(key='tadapop', cat='Our product', name='Tadapop', desc='A habit app you use with friends (iPhone, iPad and Android).', alt='Tadapop: a habit app you use with friends', url=TADAPOP_URL, go='Visit website', demo=True),
   dict(key='tadapop-admin', cat='Internal system', name='Tadapop Admin', desc='The admin behind the app: daily users, whether new users stay, and any errors, all in one place.', demo=True),
  ],
  work_more=('View all case studies', '@case-studies'), work_prod=('All products', '@products'),
  how_h2='How we work', how_lede='Scope agreed first, delivered in stages, and nothing rebuilt that can be reused.',
  how=[
   dict(h='Scope first', p='We agree on features, approach and cost before work starts.'),
   dict(h='Progress you can see', p='We build in stages and share working versions regularly.'),
   dict(h='No unnecessary spend', p="If an existing tool solves the problem, we don't rebuild it."),
   dict(h='Speed and quality', p='AI tools speed up development, and engineers review the code and test every feature.'),
  ],
  steps_h2='How we build software: in stages you can see',
  steps=[
   ('Discovery and workflow review', '', 'We learn how your work runs today, where it repeats or breaks, and which tools and data you already have.'),
   ('Spec and quote', '', 'We set the feature scope and priorities, then agree on timeline and cost before work starts. Quoted per project.'),
   ('Staged development', '', 'Every stage ships a version you can try, so you give feedback as we go and can change direction.'),
   ('Testing, data migration and launch', '', 'Full testing, your existing data moved into the new system, then go-live.'),
   ('Maintenance and growth', '', 'Ongoing maintenance and upgrades, or new features on the system you have.'),
  ],
  note=('We can also bring AI into your workflow: document handling, customer replies, data matching.', ('About AI Customer Support', '@ai-solutions')),
  faq=[
   ('Our software does not fit. Should we go custom?', 'It depends on the gap. If one or two features are missing, or data does not flow between tools, integration is usually enough. Custom software is worth it when daily work has to go around the software or the same data is typed in several times. We review your current tools first and keep what works.'),
   ('Software company or freelance developer?', 'A freelancer suits a small, clearly defined job. A company suits systems that need planning, design, testing and long-term maintenance. Either way, agree before signing on who owns the source code and accounts, and who maintains the system after launch.'),
   ('How much does custom software cost?', 'We quote per project. Cost depends mainly on the number of features, user roles, systems to connect, data to migrate, and whether you need a mobile app. We agree on features, approach and cost before any work starts.'),
   ('Will I see progress during the build?', 'Yes. We build in stages and share working versions regularly.'),
   ('Can you build iPhone and Android apps?', 'Yes. We build the iPhone and Android versions from one codebase and help you publish them.'),
   ('Can you take over an existing system?', 'Yes. We maintain, upgrade and improve existing systems so you don’t have to rebuild from scratch.'),
   ('Do you use AI in development?', 'Yes. We use AI tools to work faster, and engineers review the code and test every feature.'),
  ],
  form_h2='Have a system to build or improve?',
  form_intro='Share how your workflow runs today, what you want to improve and your timeline. We reply within 1–2 business days. We agree on scope, timeline and cost first, and quote per project.',
  form_ph='Your current website or system, the problem you want to solve, and your timeline',
 ),
}

ENG_PIC = (f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="{W}/eng2-card.webp"><img src="{W}/eng-anim.webp" width="960" height="600" alt="{{alt}}" loading="lazy" decoding="async"></picture>')
CON_PIC = f'{W}/con-mobile.webp'


def work_vis(lang, w, big=False):
    if w['key'] == 'tadapop-admin':
        return tada_admin(lang)
    if w['key'] == 'tadapop':
        return tada_wide(lang)
    if w['key'] == 'tally':
        return tally_wide(lang)
    if w['key'] == 'eng':
        return ENG_PIC.replace('{alt}', w['alt'])
    if w['key'] == 'con':  # close-up crop; the hero already shows the full screen
        return img(CON_PIC, 720, 450, w['alt'], sizes='(max-width: 767px) 92vw, 600px')
    return shot(w['key'], w['alt'], sizes='(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 600px', big=big)


def render(lang):
    c, t = C[lang], NAV[lang]
    u = lambda v: url(lang, v)
    hero_vis = (frame(img(f'{W}/con-desktop.webp', 1200, 750, c['hero_alt'], lazy=False, high=True, srcset=f'{W}/con-card.webp 640w, {W}/con-desktop.webp 1200w', sizes='(max-width: 1023px) 86vw, 560px'), cls='w90', bar=('線上合約簽署系統' if lang == 'zh' else 'Contract signing system'))
                + phone(f'{W}/tally-phone.webp', 480, 1069, 'Tally App 計時畫面（示意資料）' if lang == 'zh' else 'Tally app timer screen (sample data)'))
    items = cap_grid(pics(lang, [dict(it, link=(it['link'][0], u(it['link'][1]))) if it.get('link') else it for it in c['items']], ['flow', 'app', 'book', 'link', 'live', 'sort']))
    work = case_grid([case_card(w['cat'], w['name'], w['desc'], work_vis(lang, w, i == 0), u(w['url']) if w.get('url') else None, w.get('go', ''), t['demo'] if w.get('demo') else '')
                      for i, w in enumerate(c['work'])], cols=2, feature_first=True)
    how = cap_grid(c['how'], cols=4)
    txt, l1 = c['note']
    note_html = note(f'<p><b>{txt}</b></p><p>{tlink(l1[0], u(l1[1]))}</p>')
    if c.get('guide'):
        g, gl = c['guide']
        note_html += note(f'<p><b>{g}</b></p><p>{tlink(gl[0], u(gl[1]))}</p>')
    faq_html, faq_ld = faq_section(lang, c['faq'])
    sections = [
        section('items', c['items_h2'], items, lede=c['items_lede'], muted=True),
        section('fit', c['fit_h2'], check_list(c['fit'], cols=2)),
        section('work', c['work_h2'], work, lede=c['work_lede'], muted=True, foot=btn(c['work_more'][0], u(c['work_more'][1]), 'ghost', arrow=True) + ' ' + btn(c['work_prod'][0], u(c['work_prod'][1]), 'ghost', arrow=True)),
        section('features', c['how_h2'], how, lede=c['how_lede']),
        section('process', c['steps_h2'], steps(c['steps']) + note_html, muted=True),
        faq_html,
        line_band(lang),
        project_form(lang, c['form_h2'], c['form_intro'], 'software', c['form_ph'],
                     extra=related(lang, ['crm', 'system-integration', 'website'])),
    ]
    svc_ld = {'@type': 'Service', '@id': BASE + href(lang, SLUG) + '#service', 'name': c['h1'], 'serviceType': 'Custom software development', 'url': BASE + href(lang, SLUG),
              'provider': ORG_REF}
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['cta1'], '#contact', 'primary')] + ([line_link(lang, c['h1'])] if lang == 'zh' else []) + [(c['cta2'], CAL, 'ghost')],
                      visual=hero_vis, caption=c['hero_cap'], sections=sections, ld=[svc_ld, faq_ld],
                      preload=f'<link rel="preload" as="image" href="{W}/con-desktop.webp" imagesrcset="{W}/con-card.webp 640w, {W}/con-desktop.webp 1200w" imagesizes="(max-width: 1023px) 86vw, 560px" fetchpriority="high">\n')
