"""/seo/ and /en/seo/: SEO 優化服務 / SEO services (2026-12-30).
Owns the "seo優化 / seo網站優化 / seo優化費用" keywords; /seo-aeo-geo/ keeps "AI SEO". Each page links to the other.
Facts: /website/ (SEO 搜尋優化), /ai-search/seo-company-services/ (the four kinds of work, Google's timeline) and FACTS.md 3-4.
Price wording: one-off work is quoted per project; AI SEO only as 每月 NT$3,900 起（未稅）.
"""
from common import *
from pics import pics

SLUG = 'seo'

C = {
 'zh': dict(
  title='SEO 優化服務：網站 SEO 健檢、關鍵字與內容優化｜台北夏裕科技',
  desc='夏裕科技提供台北企業 SEO 優化服務：網站技術修正、關鍵字規劃、服務頁與文章內容優化、成效追蹤。說明 SEO 優化在做什麼、費用怎麼算、多久看得到效果，以及和 AI SEO 的差別。',
  crumbs=['服務與解決方案', 'SEO 優化服務'],
  h1='SEO 優化服務', en='SEO Services',
  sub='讓正在找您服務的人，在 Google 上找得到您。',
  lede='SEO 優化，是調整網站的技術、內容和架構，讓客人在 Google 搜尋您的服務時更容易找到您。夏裕科技總部在台北，新網站和舊網站都能做：先檢查現況，再決定先改哪幾頁。',
  cta1='討論您的網站', cta2='預約免費諮詢',
  alt='夏裕 AI 曝光引擎成效後台：搜尋造訪、預約點擊與 AI 提及（示意資料）', cap='成效後台：搜尋表現與網站問題一頁看完（示意資料）',
  items_h2='SEO 優化在做什麼？', items_lede='工作分四塊。每一塊都先說明要改什麼，您同意後才更新網站內容。',
  items=[
   dict(icon='tool', h='網站技術修正', p='檢查 Google 有沒有收錄每一頁、手機版、載入速度、網址與轉址、網站地圖和結構化資料，把問題修好。'),
   dict(icon='search', h='關鍵字規劃', p='找出客人真的會搜尋的字和問題，一組關鍵字對應一個頁面，避免自己的頁面互相競爭。'),
   dict(icon='edit', h='頁面與內容優化', p='改寫標題、描述和服務頁第一段，補上客人常問的問題，需要時再寫新文章。'),
   dict(icon='eye', h='成效追蹤', p='用 Google Search Console 看曝光、點擊和排名，比較修改前後，決定下一步先做哪一頁。'),
  ],
  fit_h2='這些情況適合做 SEO 優化',
  fit=['網站做好很久了，但在 Google 上幾乎找不到。', '搜尋公司名稱找得到，搜尋服務名稱找不到。', '每項服務都擠在同一頁，客人看不出重點。', '準備改版，擔心原本的排名掉下來。'],
  cmp_h2='SEO 優化和 AI SEO 有什麼不同？', cmp_lede='兩者的基礎相同：網站讀得到、問題答得清楚。差別在您想出現在哪裡。',
  cmp_head=['', 'SEO 優化', 'AI SEO（AEO／GEO）'],
  cmp=[['想出現在哪裡', 'Google 搜尋結果', 'ChatGPT、Gemini 的回答和 Google AI 摘要'],
       ['主要工作', '技術修正、關鍵字、頁面內容', '把客戶問題答清楚、整理外部資訊、每月檢測 AI 回答'],
       ['看什麼成效', '曝光、點擊、排名', 'AI 有沒有提到您、有沒有引用您的網站'],
       ['適合先做的人', '網站基本功還沒做好', '基本功做好了，想被 AI 推薦']],
  cmp_link=('看 AI SEO 服務與方案', '@seo-aeo-geo'),
  price_h2='SEO 優化費用怎麼算？', price_lede='看網站大小和要改的範圍。我們先看過網站，確認範圍和費用後才開始。',
  price=[
   dict(icon='tool', h='單次網站 SEO 優化', p='依專案報價。適合技術問題多，或服務頁需要重寫的網站。影響費用的是頁數、語言版本、要改寫的內容量，以及網站後台好不好修改。'),
   dict(icon='web', h='新網站或改版一起做', p='基本 SEO 設定包含在網站建置裡：標題、描述、網站地圖和結構化資料，不必上線後再回頭補。', link=('網站設計與改版', '@website')),
   dict(icon='refresh', h='每月持續做 AI SEO', p='想持續追蹤 Google 和 AI 的曝光，可以看 AI SEO 方案，每月 NT$3,900 起（未稅）。', link=('看方案與起價', '@seo-aeo-geo#pricing')),
  ],
  steps_h2='SEO 優化怎麼進行？',
  steps=[
   ('看現況', 'Review', '檢查網站技術狀況、目前被哪些字找到，以及同業出現在哪些搜尋。'),
   ('選關鍵字與頁面', 'Plan', '挑出最接近生意的關鍵字，決定先改哪幾頁、需不需要新增頁面。'),
   ('確認範圍與報價', 'Quote', '把要改的項目、時程與費用寫清楚，您確認後才開始。'),
   ('修改與上線', 'Improve', '先修技術問題，再改服務頁和內容。內容先給您確認才更新。'),
   ('追蹤與調整', 'Track', '用 Search Console 比較前後變化，再決定下一批要改的頁面。'),
  ],
  note=('沒有人能保證 Google 排名第一。', '我們能做的，是把該改的地方改好，並讓您看得到前後變化。'),
  read_h='先了解再決定：', reads=[('SEO 公司在做什麼？', '/ai-search/seo-company-services/'), ('SEO 優化公司推薦怎麼選？', '/ai-search/seo-company-ai/'), ('台灣 GEO 公司比較', '/ai-search/taiwan-geo-companies/')],
  faq=[
   ('SEO 優化多久看得到效果？', '依 Google 的說明，多半需要四個月到一年。技術問題修好後，Google 要重新讀取網站；競爭少的關鍵字通常比較快，競爭激烈的字需要更久。'),
   ('台北有推薦的 SEO 優化服務嗎？', '挑選時先看對方有沒有寫清楚每個月做哪些事、怎麼量測、內容上線前由誰確認。夏裕科技總部在台北，SEO 和 AI SEO 都做，適合中小企業；內容修改先經您同意，成效用 Search Console 前後比較。'),
   ('舊網站可以直接做 SEO 優化嗎？', '多數可以。先檢查網站能不能修改標題、內容和網址。如果後台改不動、手機版不好讀，改版時一起做 SEO 會比較省事。'),
   ('自己做 SEO，還是找公司比較好？', '網站小、有時間寫內容，可以先自己做：改好每頁標題、服務頁第一段和 Google 商家檔案。需要改程式、同業競爭激烈，或做了幾個月沒有進展，再找公司。'),
   ('SEO 優化是月費還是一次性？', '兩種都有。技術修正和服務頁改寫可以一次做完，依專案報價；內容經營和追蹤需要持續做，適合按月。先看網站缺的是哪一種，再決定。'),
   ('做了 SEO，ChatGPT 就會推薦我嗎？', '不一定。SEO 做好，AI 比較容易讀懂您的網站，但 AI 還會參考其他網站怎麼介紹您。想知道現在 AI 有沒有提到您，可以先做免費 AI 曝光檢測。'),
  ],
  form_h2='想知道網站該先改哪裡？',
  form_intro='留下網站網址和最想被找到的服務，我們將於 1–2 個工作天內回覆。',
  form_ph='您的網站網址、最想被搜尋到的服務或關鍵字、目前遇到的問題',
 ),
 'en': dict(
  title='SEO Services in Taipei: Technical SEO, Keywords & Content | Ship to Live',
  desc='SEO services for businesses in Taiwan and abroad: technical fixes, keyword planning, page and content improvements, and tracking. What SEO includes, how it is priced, how long it takes, and how it differs from AI SEO.',
  crumbs=['Services & Solutions', 'SEO Services'],
  h1='SEO Services', en='',
  sub='Be found on Google by people already looking for what you do.',
  lede='SEO improves the technology, content and structure of your website so customers can find you when they search for your service. Ship to Live is based in Taipei and works on new and existing sites, in Chinese and English. We review where you stand first, then decide which pages to fix first.',
  cta1='Discuss your website', cta2='Book a free consultation',
  alt='AI Visibility Engine dashboard: search visits, booking clicks and AI mentions (sample data, Chinese interface)', cap='Results dashboard: search performance and site issues on one page (sample data)',
  items_h2='What SEO includes', items_lede='Four kinds of work. We explain each change first, and site content is updated only after you approve it.',
  items=[
   dict(icon='tool', h='Technical fixes', p='We check indexing, mobile layout, speed, URLs and redirects, the sitemap and structured data, then fix what is wrong.'),
   dict(icon='search', h='Keyword planning', p='We find the words and questions customers really search for, and give each group one page so your pages do not compete with each other.'),
   dict(icon='edit', h='Pages and content', p='We rewrite titles, descriptions and the opening of service pages, answer common questions, and add articles where they are needed.'),
   dict(icon='eye', h='Tracking', p='We use Google Search Console to compare impressions, clicks and rankings before and after, then choose the next page to work on.'),
  ],
  fit_h2='When SEO makes sense',
  fit=['Your site has been live for a while but hardly shows up on Google.', 'People find you by company name, but not by service.', 'All your services share one page and none of them stands out.', 'You are planning a redesign and want to keep the rankings you have.'],
  cmp_h2='SEO or AI SEO?', cmp_lede='Both start from a readable site that answers questions clearly. The difference is where you want to appear.',
  cmp_head=['', 'SEO', 'AI SEO (AEO/GEO)'],
  cmp=[['Where you appear', 'Google search results', 'Answers from ChatGPT and Gemini, and Google AI Overviews'],
       ['Main work', 'Technical fixes, keywords, page content', 'Clear answers to customer questions, consistent outside information, monthly checks of AI answers'],
       ['What we measure', 'Impressions, clicks, rankings', 'Whether AI mentions you and cites your site'],
       ['Start here if', 'The basics are not done yet', 'The basics are done and you want AI to recommend you']],
  cmp_link=('See AI SEO services and plans', '@seo-aeo-geo'),
  price_h2='How SEO is priced', price_lede='It depends on the size of the site and how much needs to change. We look at the site first and agree on scope and cost before starting.',
  price=[
   dict(icon='tool', h='One-off SEO work', p='Quoted per project. Suits sites with technical problems or service pages that need rewriting. Cost depends on pages, languages, how much content changes and how easy the site is to edit.'),
   dict(icon='web', h='With a new site or redesign', p='Basic SEO is part of the build: titles, descriptions, the sitemap and structured data, so nothing has to be added later.', link=('Website design and redesign', '@website')),
   dict(icon='refresh', h='Monthly AI SEO', p='To keep tracking how Google and AI present you, see the AI SEO plans, from NT$3,900 a month (before tax).', link=('See the AI SEO service', '@seo-aeo-geo')),
  ],
  steps_h2='How we work',
  steps=[
   ('Review', '', 'We check the technical state of the site, which searches already find you, and where competitors appear.'),
   ('Choose keywords and pages', '', 'We pick the searches closest to real business and decide which pages to change or add.'),
   ('Agree on scope and cost', '', 'Changes, timeline and cost are written down. Work starts after you approve.'),
   ('Improve and publish', '', 'Technical problems first, then service pages and content. You approve content before it goes live.'),
   ('Track and adjust', '', 'We compare before and after in Search Console and choose the next set of pages.'),
  ],
  note=('Nobody can guarantee first place on Google.', 'What we can do is fix what needs fixing and show you what changed.'),
  read_h='Read first, decide later:', reads=[('What does an SEO company do?', '/en/ai-search/seo-company-services/'), ('How to choose an AI SEO agency', '/en/ai-search/choose-geo-agency/')],
  faq=[
   ('How long does SEO take?', 'Google says most sites need four months to a year. After fixes go live, Google has to read the site again. Less competitive searches usually move sooner.'),
   ('Can you do SEO on my existing website?', 'Usually, yes. We first check whether titles, content and URLs can be edited. If the site is hard to edit or hard to read on phones, it is easier to do SEO as part of a redesign.'),
   ('Should I do SEO myself or hire a company?', 'If the site is small and you have time to write, start yourself: page titles, the first paragraph of each service page, and your Google Business Profile. Hire a company when code needs to change, competition is strong, or months of work show no progress.'),
   ('Is SEO a monthly fee or a one-off cost?', 'Either. Technical fixes and service page rewrites can be done once and are quoted per project. Content and tracking are ongoing and suit a monthly plan.'),
   ('If I do SEO, will ChatGPT recommend me?', 'Not automatically. Good SEO makes your site easier for AI to read, but AI also looks at what other sites say about you. A free AI visibility check shows whether AI mentions you today.'),
  ],
  form_h2='Want to know what to fix first?',
  form_intro='Send your website address and the service you most want to be found for. We reply within 1–2 business days.',
  form_ph='Your website address, the service or keyword you want to be found for, and the problem you see today',
 ),
}


def render(lang):
    c = C[lang]
    u = lambda v: url(lang, v)
    linked = lambda items: [dict(it, link=(it['link'][0], u(it['link'][1]))) if it.get('link') else it for it in items]
    vis = frame(shot('eng', c['alt'], big=True, lazy=False, high=True, sizes='(max-width: 1023px) 92vw, 600px'))
    reads = f'<p><b>{c["read_h"]}</b> ' + ' &nbsp; '.join(tlink(l, u(h)) for l, h in c['reads']) + '</p>'
    faq_html, faq_ld = faq_section(lang, c['faq'])
    sections = [
        section('items', c['items_h2'], cap_grid(pics(lang, c['items'], ['fix', 'kw', 'title', 'gsc']), cols=2), lede=c['items_lede'], muted=True),
        section('fit', c['fit_h2'], check_list(c['fit'], cols=2)),
        section('price', c['price_h2'], cap_grid(linked(c['price'])), lede=c['price_lede'], muted=True),
        section('compare', c['cmp_h2'], table(c['cmp_head'], c['cmp'], c['cmp_h2']), lede=c['cmp_lede'], foot=tlink(c['cmp_link'][0], u(c['cmp_link'][1]))),
        section('process', c['steps_h2'], steps(c['steps']) + note(f'<p><b>{c["note"][0]}</b>{"" if lang == "zh" else " "}{c["note"][1]}</p>{reads}'), muted=True),
        faq_html,
        line_band(lang, muted=True),
        project_form(lang, c['form_h2'], c['form_intro'], 'seo-aeo-geo', c['form_ph'], extra=related(lang, ['seo-aeo-geo', 'website', 'ai-visibility-engine']), muted=False),
    ]
    svc_ld = {'@type': 'Service', '@id': BASE + href(lang, SLUG) + '#service', 'name': c['h1'], 'serviceType': 'Search engine optimization', 'url': BASE + href(lang, SLUG),
              'provider': ORG_REF}
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['cta1'], '#contact', 'primary')] + ([line_link(lang, c['h1'])] if lang == 'zh' else []) + [(c['cta2'], CAL, 'ghost')],
                      visual=vis, caption=c['cap'], sections=sections, ld=[svc_ld, faq_ld])
