"""/new/system-integration/ and /en/new/system-integration/: 系統整合與流程自動化 / System Integration & Automation (spec 4 S03 card 4, 5).
No live page exists. Copy: content/system-integration.md; every capability traces to a live line (/software/, /crm/, /line-ai/#addon).
REVIEW fix: the work section shows OUR OWN systems and says so in the heading (no client-integration claim); each card
says what is connected. Tadapop Mission Control left out (no stated integration). No ERP vendor names, no Zapier/n8n.
"""
from common import *

SLUG = 'system-integration'

C = {
 'zh': dict(
  title='系統整合與流程自動化：API 串接、資料整合、工作流程｜夏裕科技',
  desc='夏裕科技串接現有軟體、資料庫及 API，讓不同系統之間可以交換資料；也協助資料轉移、網站表單與 LINE、CRM 串接，以及 AI 流程自動化，減少重複作業與人工處理。依專案報價。',
  crumbs=['服務與解決方案', '系統整合與流程自動化'], h1='系統整合與流程自動化', en='System Integration & Automation',
  sub='串接不同系統與資料來源，減少重複作業及人工處理流程。',
  lede='資料不用手動搬，同一件事不用在三個系統各打一次。我們把您現有的工具接起來，能沿用的就不重做。',
  cta1='討論您的整合需求', cta2='預約免費諮詢', hero_cap='示意圖：實際串接項目依您的系統與需求規劃。',
  items_h2='服務項目', items_lede='API、資料、LINE 與 CRM，以及 AI 流程，依您現有的工具規劃。',
  items=[
   dict(icon='link', h='API 與系統串接', p='串接現有軟體、資料庫及 API，讓不同系統之間可以交換資料。'),
   dict(icon='move', h='資料整合與轉移', p='把舊系統的資料整批轉進新系統，文章、圖片、商品和門市資料都能搬，不用一筆一筆重打。'),
   dict(icon='refresh', h='網站、LINE 與 CRM 串接', p='網站表單、LINE 官方帳號、CRM 與夏裕 AI 曝光引擎互相串接，資料不用手動搬。內容改一次，網站、LINE、CRM 都同步。', link=('企業系統與 CRM', '@crm')),
   dict(icon='search', h='讓 AI 查您的系統', p='客人問「這款還有貨嗎？」「週六還有空位嗎？」，AI 直接查您的系統回答。可串接 Google 試算表，以及 Shopline、Shopify、91APP、WooCommerce、iCHEF、Google 日曆等網店、POS 或預約系統；只做唯讀查詢，不碰客人資料，也不自己下單或收款。', link=('LINE AI 客服的系統串接', '@line-ai#addon')),
   dict(icon='ai', h='AI 流程自動化', p='將 AI 技術導入文件處理、資料整理及日常工作流程，例如文件整理、客服回覆、資料比對。', link=('AI 應用與智慧客服', '@ai-solutions')),
  ],
  dia_h2='多個系統，一個後台', dia_lede='資料在同一個地方整理好，再送到需要的地方。',
  dia_left=['網站表單', 'LINE 官方帳號', 'CRM 客戶管理', 'POS／ERP', '網站'], dia_core='後台／API', dia_core_sub='資料整合',
  dia_right=['資料同步，不用複製貼上', '客人問題由 AI 即時回答', '負責人收到 Email 通知'],
  dia_label='整合示意：網站表單、LINE 官方帳號、CRM、POS／ERP 與網站串到同一個後台，資料同步、AI 回答客人、負責人收到 Email 通知',
  dia_note='示意圖：實際串接項目依您的系統與需求規劃。',
  fit_h2='這些狀況，適合先從整合開始',
  fit=['同一筆客戶資料，要在網站、LINE 和 Excel 各打一次。', '換新系統，舊資料不知道怎麼搬。', '客人常問庫存、名額、空位，員工每次都要去查。', '現有工具其實夠用，只是彼此沒接起來。'],
  work_h2='我們自己的系統，也是這樣串起來的', work_lede='以下是我們自己開發、每天實際運作的系統，以及它們串接了什麼。',
  work=[
   ('自有產品', 'LINE AI 客服', 'LINE 官方帳號接上 AI，AI 依 Q&A 與 Google 試算表即時資料回答客人；問到報價、合約或付款，系統通知負責人，並寄出附上對話內容的 Email。', 'ai', '@ai-solutions', '了解 AI 應用與智慧客服', ''),
   ('自有產品', '夏裕 AI 曝光引擎成效後台', 'Google 造訪、預約點擊、AI 提及，一頁看完。', 'eng2', '@ai-visibility-engine', '了解產品', '夏裕 AI 曝光引擎成效後台（範例公司，示意資料）'),
   ('內部系統', '線上合約簽署系統', '線上簽名、用印與簽署紀錄，雙方簽完自動寄出完整合約。我們的 AI SEO 合作流程也用它：合約在線上簽署，雙方簽完後，系統會把完整合約 Email 寄給您。', 'con', None, '', '線上合約簽署系統：甲乙雙方簽名與用印畫面（示意資料）'),
  ],
  steps_h2='怎麼做：先盤點，再串接',
  steps=[
   ('需求訪談與流程盤點', 'Discovery', '了解目前怎麼做事、哪裡重複或容易出錯，盤點現有的工具與資料。'),
   ('功能規格與報價', 'Scope & Quote', '整理功能範圍與優先順序，確認時程與費用後再開始，依專案報價。'),
   ('分階段開發', 'Staged Development', '每個階段都提供可以試用的版本，您邊用邊回饋，方向隨時可以調整。'),
   ('測試、資料轉移與上線', 'Testing & Launch', '完整測試，把舊資料轉進新系統，確認無誤後正式上線。'),
   ('維護與擴充', 'Support & Growth', '依需求持續維護、升級，或在既有系統上加新功能。'),
  ],
  faq=[
   ('可以串接我們現在用的系統嗎？', '多數情況可以。我們串接現有軟體、資料庫及 API，讓不同系統之間可以交換資料；先盤點您現有的工具與資料，再確認做法。', None),
   ('舊系統的資料可以搬過來嗎？', '可以。我們完整測試後，把舊資料轉進新系統，確認無誤再正式上線。', None),
   ('整合會動到客人的個資嗎？', 'AI 查詢您的系統時只做唯讀查詢、只讀需要的欄位，不碰客人資料。其他整合的權限與範圍，規劃時和您一起確認。', None),
   ('費用怎麼算？', '依專案報價。先把需求談清楚，確認功能範圍、時程與費用後再開始。LINE AI 客服的系統串接有公開價格。', ('LINE AI 客服方案', '@line-ai#pricing')),
  ],
  form_h2='有想串起來的系統嗎？',
  form_intro='先聊需求，確認功能範圍、時程與費用後再開始，依專案報價。告訴我們您現在用哪些工具、哪裡要重複輸入，我們將於 1–2 個工作天內回覆。',
  form_ph='您現在用的系統或工具、哪些資料要重複輸入、希望串起來的地方',
 ),
 'en': dict(
  title='System Integration & Automation: APIs, Data, Workflows | Ship to Live',
  desc='We connect your existing software, databases and APIs so systems can share data, move data from old systems, link website forms, LINE and your CRM, and bring AI into everyday workflows. Quoted per project.',
  crumbs=['Services & Solutions', 'System Integration & Automation'], h1='System Integration & Automation', en='',
  sub='Connect systems and data sources to reduce repetitive tasks and manual workflows.',
  lede="Stop moving data by hand and typing the same thing into three systems. We connect the tools you already have, and don't rebuild what can be reused.",
  cta1='Discuss your integration', cta2='Book a free consultation', hero_cap='Illustration only. The actual connections depend on your systems and needs.',
  items_h2='What we do', items_lede='APIs, data, LINE and CRM connections, and AI workflows, planned around the tools you already use.',
  items=[
   dict(icon='link', h='APIs and system integration', p='Connect your existing software, databases and APIs so different systems can share data.'),
   dict(icon='move', h='Data integration and migration', p='Move your existing data into the new system in bulk (posts, images, products and stores too). Nobody retypes anything.'),
   dict(icon='refresh', h='Website, LINE and CRM connections', p='Website forms, LINE Official Account, your CRM and the AI Visibility Engine talk to each other. Change content once and the site, LINE and your CRM stay in sync.', link=('Business Systems & CRM', '@crm')),
   dict(icon='search', h='Let AI look things up in your systems', p='Customers ask "Is this in stock?" or "Any slots left on Saturday?" and the AI checks your system: Google Sheets, plus online shop, POS and booking systems such as Shopline, Shopify, 91APP, WooCommerce, iCHEF and Google Calendar. Lookups are read-only; the AI never touches customer records, places orders or takes payments.', link=('LINE AI system lookups', '@line-ai#addon')),
   dict(icon='ai', h='AI workflow automation', p='Bring AI into document handling, data cleanup and everyday workflows, such as sorting documents, customer replies and data matching.', link=('AI Solutions & Intelligent Support', '@ai-solutions')),
  ],
  dia_h2='Many systems, one back end', dia_lede='Data is organized in one place, then sent where it is needed.',
  dia_left=['Web forms', 'LINE Official Account', 'CRM', 'POS / ERP', 'Website'], dia_core='Admin / API', dia_core_sub='Data integration',
  dia_right=['Data in sync, no copy and paste', 'Customer questions answered by AI', 'Owner notified by email'],
  dia_label='Integration illustration: web forms, LINE Official Account, CRM, POS / ERP and the website connect to one back end; data stays in sync, AI answers customers and the owner is notified by email',
  dia_note='Illustration only. The actual connections depend on your systems and needs.',
  fit_h2='When to start with integration',
  fit=['The same customer record is typed into the website, LINE and a spreadsheet.', 'A new system, and no clear way to move the old data.', 'Customers keep asking about stock or open spots, and staff look it up every time.', "The tools you have are fine, they just don't talk to each other."],
  work_h2='Our own systems, connected the same way', work_lede='Systems we built and run every day, and what each one connects.',
  work=[
   ('Our product', 'LINE AI customer service', 'A LINE Official Account connected to AI that answers from your Q&A and live Google Sheet data; quotes, contracts or payments notify the owner by email with the chat attached.', 'ai', '@ai-solutions', 'AI Solutions & Intelligent Support', ''),
   ('Our product', 'AI Visibility Engine dashboard', 'Google visits, booking clicks and AI mentions on one page.', 'eng2', '@ai-visibility-engine', 'Explore the product', 'AI Visibility Engine dashboard (sample company, sample data, Chinese interface)'),
   ('Internal system', 'Online contract signing', 'Online signatures, company seals and a signing record; the full contract is emailed once both sides sign. Our own AI SEO contracts use it.', 'con', None, '', 'Online contract signing system: both parties sign and apply seals (sample data)'),
  ],
  steps_h2='How we work: map first, then connect',
  steps=[
   ('Discovery and workflow review', '', 'We learn how your work runs today, where it repeats or breaks, and which tools and data you already have.'),
   ('Spec and quote', '', 'We set the feature scope and priorities, then agree on timeline and cost before work starts. Quoted per project.'),
   ('Staged development', '', 'Every stage ships a version you can try, so you give feedback as we go and can change direction.'),
   ('Testing, data migration and launch', '', 'Full testing, your existing data moved into the new system, then go-live.'),
   ('Maintenance and growth', '', 'Ongoing maintenance and upgrades, or new features on the system you have.'),
  ],
  faq=[
   ('Can you connect the systems we use now?', 'In most cases, yes. We connect existing software, databases and APIs so systems can share data. We look at your current tools and data first, then confirm the approach.', None),
   ('Can you move our data from the old system?', 'Yes. After full testing, we move your existing data into the new system and go live once it checks out.', None),
   ('Will integration touch customer data?', 'When the AI looks things up in your system it only reads, only the fields it needs, and never touches customer data. For other integrations we agree on access and scope with you during planning.', None),
   ('How is it priced?', 'Quoted per project, after we agree on scope, timeline and cost. LINE AI system lookups have published prices.', ('LINE AI pricing', '@line-ai#pricing')),
  ],
  form_h2='Have systems you want connected?',
  form_intro="Let's talk through what you need. We agree on scope, timeline and cost first, and quote per project. Tell us which tools you use and where data gets typed twice; we reply within 1–2 business days.",
  form_ph='The systems or tools you use now, what gets typed in twice, and what you want connected',
 ),
}

CSS = '''
.si-vis{background:#F4F6F8;border-radius:12px;overflow:hidden}
.si-vis svg{display:block;width:100%;height:auto}
.faq .a .tlink{min-height:0;padding-top:6px}
'''


def render(lang):
    c, t = C[lang], NAV[lang]
    u = lambda v: url(lang, v)
    hero_vis = frame(f'<div class="si-vis" role="img" aria-label="{c["dia_label"]}">{V_INT}</div>', bar='admin / API')
    items = cap_grid([dict(it, link=(it['link'][0], u(it['link'][1]))) if it.get('link') else it for it in c['items']])
    dia = hub(c['dia_core'], c['dia_core_sub'], c['dia_left'], c['dia_right'], c['dia_label']) + note(f'<p>{c["dia_note"]}</p>')

    def wvis(k, alt):
        if k == 'ai':
            return V_AI
        if k == 'con':
            return img(f'{W}/con-mobile.webp', 720, 450, alt, sizes='(max-width: 767px) 92vw, 400px')
        return shot(k, alt, sizes='(max-width: 767px) 92vw, 400px')
    work = case_grid([case_card(cat, n, d, wvis(k, alt), u(lk) if lk else None, go, t['demo'] if k in ('eng2', 'con') else '')
                      for cat, n, d, k, lk, go, alt in c['work']], cols=3)

    shown = [(q, a + (f' {tlink(l[0], u(l[1]))}' if l else '')) for q, a, l in c['faq']]
    faq_body, _ = faq(shown)
    faq_ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _ in c['faq']]}

    sections = [
        section('items', c['items_h2'], items, lede=c['items_lede'], muted=True),
        section('diagram', c['dia_h2'], dia, lede=c['dia_lede']),
        section('fit', c['fit_h2'], check_list(c['fit'], cols=2), muted=True),
        section('work', c['work_h2'], work, lede=c['work_lede']),
        section('process', c['steps_h2'], steps(c['steps']), muted=True),
        section('faq', '常見問題' if lang == 'zh' else 'FAQ', faq_body),
        project_form(lang, c['form_h2'], c['form_intro'], 'system-integration', c['form_ph'],
                     extra=related(lang, ['software', 'crm', 'ai-solutions'])),
    ]
    svc_ld = {'@type': 'Service', 'name': c['h1'], 'serviceType': 'System integration and workflow automation', 'url': BASE + href(lang, SLUG),
              'provider': {'@type': 'Organization', 'name': t['brand'], 'url': BASE + '/'}}
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['cta1'], '#contact', 'primary'), (c['cta2'], CAL, 'ghost')],
                      visual=hero_vis, caption=c['hero_cap'], sections=sections, ld=[svc_ld, faq_ld], css=CSS)
