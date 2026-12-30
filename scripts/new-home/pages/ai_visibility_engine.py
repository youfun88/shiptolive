"""/new/ai-visibility-engine/ and /en/new/ai-visibility-engine/: 夏裕 AI 曝光引擎 product page (spec 6, steps 1-9 in order).
Copy deck: content/ai-visibility-engine.md. The free-check form (#check), FAQ and the no-guarantee / 交付保證 lines are
copied from the live page (scripts/v2/bodies/{zh,en}/engine.html); forms.js submits #check exactly like the live site.
This module also holds small helpers the other AI pages (seo_aeo_geo, ai_solutions) import: il(), faq_items(),
AI_CSS.
"""
import html as _html

from common import *
from pics import pics

SLUG = 'ai-visibility-engine'


# ---------------------------------------------------------------- helpers shared by the three AI pages
def il(label, u):
    """Inline text link (inside a sentence; .tlink is a 44px-tall block link)."""
    return f'<a class="il" href="{u}"{ext(u)}>{label}</a>'


def live(lang, path):
    """Live path (article, demo, guide). path is the zh path; en gets the /en prefix. Articles go to their preview copy (common.preview)."""
    return preview(path if lang == 'zh' else '/en' + path)


def faq_items(items, open_first=True):
    """FAQ accordion where an answer may end with a 'read more' link kept out of the JSON-LD text, like the live pages.
    items: (question, answer_html, more) with more = (label, url) or None. Returns (html, [Question, ...])."""
    out, ents = [], []
    for i, (q, a, more) in enumerate(items):
        m = f'<p class="more">{tlink(*more)}</p>' if more else ''
        out.append(f'<details{" open" if open_first and i == 0 else ""}><summary>{q}</summary><div class="a"><p>{a}</p>{m}</div></details>')
        ents.append({'@type': 'Question', 'name': _html.unescape(strip_tags(q)),
                     'acceptedAnswer': {'@type': 'Answer', 'text': _html.unescape(strip_tags(a)).strip()}})
    return f'<div class="faq rv">{"".join(out)}</div>', ents


AI_CSS = """
.faq .a .more{margin-top:2px}
.faq .a p + p{margin-top:0}
.you-tag{display:inline-block;padding:0 .3em;border-radius:8px;background:#FFF1EA;color:var(--color-action);line-height:1.35}
.dark .you-tag{background:rgba(231,98,41,.22);color:#FFB38A}
.fine{max-width:52em}
.lead-b{font-size:clamp(17px,1.5vw,19px);font-weight:650;line-height:1.6;max-width:42em}
.h3-sub:first-child{margin-top:0}
@media (min-width:1024px){.steps.s4{grid-template-columns:repeat(4,1fr)}}
"""

CSS = AI_CSS + """
.rep{margin-top:22px;border:1px solid #F3C9B3;background:#FFF8F4;border-radius:14px;padding:16px 18px}
.rep-h{display:flex;align-items:center;gap:10px;font-size:16px}
.rep-ic{display:grid;place-items:center;width:28px;height:28px;border-radius:8px;background:var(--color-brand);color:#fff;font-size:14px;flex:none}
.rep ul{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:6px}
.rep li{display:flex;align-items:center;gap:10px;font-size:15.5px;font-weight:600}
.rep li i{flex:none;width:8px;height:8px;border-radius:50%;background:var(--color-brand)}
#check .aside p{margin-top:14px;font-size:16px;line-height:1.75;color:var(--color-muted-text)}
#check .aside p.small{font-size:14px}
#check .aside .h2{margin-bottom:6px}
.trend{margin:0}
.trend .frame{box-shadow:var(--shadow-hover);border-color:var(--color-border)}
.trend figcaption{margin-top:12px;font-size:14px;color:var(--color-muted-text)}
.plans-b{display:grid;grid-template-columns:1fr auto;gap:20px 40px;align-items:center;padding:clamp(22px,3vw,32px);border:1px solid var(--color-border);border-radius:20px;background:var(--color-surface);box-shadow:var(--shadow)}
.plans-b .price{font-size:clamp(20px,2vw,26px);font-weight:800}
.plans-b .fine{margin-top:12px}
.free-cta{margin-top:24px}
@media (max-width:767px){.plans-b{grid-template-columns:1fr}}
"""

C = {
 'zh': dict(
  title='夏裕 AI 曝光引擎｜您的客戶正在問 AI，AI 推薦的是誰？',
  desc='夏裕科技自主研發的 AI 搜尋分析與網站優化管理系統。檢測 ChatGPT、Gemini 等 AI 是否提到您的品牌、推薦了哪些同業，並整理網站優先改善項目。免費申請 AI 曝光檢測。',
  crumbs=['自主研發產品', '夏裕 AI 曝光引擎'], eyebrow='自主研發旗艦產品',
  h1='當客戶開始問 AI，您的品牌會被推薦嗎？',
  sub='透過夏裕科技自主研發的 AI 曝光引擎，了解您的品牌是否出現在 AI 搜尋結果中、競爭同業的曝光情況，以及值得優先改善的網站內容。',
  lede='免費檢測，1–2 個工作天內回覆。不用先簽約。',
  b1='免費 AI 曝光檢測', b2='了解檢測流程',
  hero_alt='夏裕 AI 曝光引擎的每月檢測後台：被點名與被引用次數、各次檢測趨勢與各 AI 助理結果（範例公司，示意資料）',
  hero_cap='畫面為示意資料，以「範例公司」呈現',
  pain_h2='客戶問 AI 找廠商時，您知道 AI 怎麼回答嗎？',
  pain=[dict(icon='search', h='品牌有沒有被提到？', p='客戶問 ChatGPT、Gemini 推薦哪家，AI 通常只列出少數幾家。'),
        dict(icon='team', h='同業是不是比較常出現？', p='看 AI 推薦了哪些同業、引用了哪些網站。'),
        dict(icon='edit', h='網站該從哪裡改？', p='每一項建議都附依據，您同意後才上線。')],
  feat_h2='夏裕 AI 曝光引擎能做什麼', feat_lede='系統自動執行，我們的團隊把關。',
  feats=[dict(icon='search', h='AI 品牌曝光檢測', p='每月用客戶會問的問題，詢問 ChatGPT、Gemini、Claude、Perplexity，記錄哪些回答提到您。'),
         dict(icon='team', h='競爭同業分析', p='比較同業在 AI 搜尋結果中的曝光情況，看出差距在哪裡。'),
         dict(icon='edit', h='網站優化建議', p='整理網站優先改善項目，每一項建議都附依據。涉及網站內容發布的修改，先交由您確認，您同意才上線。'),
         dict(icon='eye', h='成效後台與持續追蹤', p='專屬後台：Google 造訪、預約點擊、AI 提及，一頁看完。每次檢測結果、改善進度與網站更新都留下紀錄，可以和開始時比較。')],
  free_h2='免費檢測：您提供什麼、收到什麼',
  free=[dict(icon='edit', h='您提供', p='網站網址與主要服務城市；可選填客戶最常問的 3 個問題與最多 3 家競爭同業。'),
        dict(icon='ai', h='我們做', p='實際用這些問題詢問 ChatGPT、Gemini 等 AI。'),
        dict(icon='eye', h='您收到', p='1–2 個工作天內回覆檢測報告：AI 是否提到您的品牌、推薦了哪些同業、優先改善項目。')],
  free_note='這是我們檢測後回覆的報告，不是馬上出結果的線上工具。檢測不收費，也不用先簽約。',
  free_cta='免費 AI 曝光檢測',
  loop_h3='AI SEO 方案怎麼運作：監測、分析、建議、審核、追蹤',
  loop_lead='免費檢測是一次性的報告；以下每月檢測與追蹤屬於 AI SEO 方案。',
  loop_sub='AI 回答每月自動重新檢測一次，Google 搜尋與網站健康每天檢查。AI 檢測每次都問同一組問題，數字才能前後比較。',
  loop=[('監測', '', '每天檢查網站健康、Google 排名；每月用客戶會問的問題詢問 AI。'),
        ('分析', '', '找出 AI 沒提到您的問題、有機會的關鍵字與 AI 說錯的內容。'),
        ('建議', '', '和您設定優化目標，每一項改善建議都附依據。'),
        ('審核', '', '草稿送到您的審閱頁，沒有您同意，不會上線。'),
        ('線上追蹤', '', '同意的內容自動上線，成效報告持續更新。')],
  loop_note=('為什麼不自己問 ChatGPT 就好？', '一次對話會受您的名字、所在地和對話紀錄影響。夏裕 AI 曝光引擎每次用全新對話、固定的一組問題，並以中英文提問。'),
  rep_h2='每次檢測，都看得到和同業的差距',
  trend_alt='聲量占比趨勢：每次檢測，AI 回答提到的業者中，您和最常被提到的同業各占多少（畫面為示範資料）',
  trend_cap='競爭同業比較：每次檢測，看您在 AI 回答裡的聲量占比和同業的差距（畫面為示範資料）',
  plan_h2='想每月持續檢測？', plan_price='AI SEO 每月 NT$3,900 起（未稅）', plan_link=('看 AI SEO 方案與價格', '@seo-aeo-geo#pricing'),
  fine='AI 的回答會變動，沒有人能保證特定平台一定推薦或排名一定提升；我們做的是持續量測、改善，並把變化記錄在後台。交付保證：每月該交的檢測報告、文章與改善項目，如果因為我們的原因沒有在當月交付，當月月費不收。',
  # ---- #check, VERBATIM from the live page (Calendly label neutral; the 6-month price line moved to the plans block above)
  chk_h2='免費 AI 曝光檢測：AI 會提到 <span class="you-tag">您的公司</span> 嗎？',
  chk_p='想免費檢查 ChatGPT 有沒有推薦您的公司，填這張表就可以。請提供網站網址與主要服務城市；可選填客戶最常問的 3 個問題及最多 3 家競爭同業。我們實際詢問 AI 後，把報告回覆給您。檢測不收費，也不用先簽約。看完報告，再決定要不要做。',
  rep_title='AI 曝光檢測報告，1–2 個工作天內回覆', rep=['AI 是否提到您的品牌', '推薦了哪些同業', '優先改善項目'],
  chk_talk='想先聊聊？{cal}・一般洽詢請用{contact}', chk_cal='預約免費諮詢', chk_contact='聯絡表單',
  chk_fine='AI 的回答會變動，沒有人能保證特定平台一定推薦或排名一定提升；我們做的是持續量測、改善，並把變化記錄在後台。交付保證：每月該交的檢測報告、文章與改善項目，如果因為我們的原因沒有在當月交付，當月月費不收。',
  f=dict(name='姓名', email='Email', site='網站網址', city='主要服務城市', city_ph='例如：台北',
         q='客戶最常問的 3 個問題 <em>（選填）</em>', q_ph='例如：台北有哪些好吃的中餐餐廳？',
         r='競爭同業 <em>（選填，最多 3 家）</em>', r_ph='公司名稱或網址',
         heard='您是怎麼找到我們的？<em>（選填）</em>', choose='請選擇', send='立即申請免費 AI 曝光檢測'),
  heard_opts=[('google', 'Google 搜尋'), ('ai', 'ChatGPT 或其他 AI 助理'), ('referral', '朋友或客戶介紹'), ('social', '社群媒體'), ('other', '其他')],
  faq_lede='免費檢測會用您客戶會問的問題詢問 ChatGPT、Gemini 等 AI，回覆 AI 是否提到您、推薦了哪些同業，以及優先改善項目。',
  faq_more=('還有其他問題？', '直接問我們'),
  faq=[
   ('夏裕 AI 曝光引擎是什麼？', '夏裕 AI 曝光引擎是夏裕科技自主研發的 AI 搜尋分析系統，用客戶會問的問題詢問 ChatGPT、Gemini 等 AI，記錄哪些回答提到您、推薦了哪些同業，並整理出網站優先改善的項目。每個客戶網站，系統每天都會檢查。', None),
   ('有沒有服務可以檢查 ChatGPT 有沒有推薦我的公司，還幫我改網站？', '有。夏裕 AI 曝光引擎用您客戶會問的問題詢問 ChatGPT、Gemini、Claude、Perplexity，記錄 AI 有沒有提到您、推薦了哪些同業。搭配 {seo:AI SEO 服務}，我們再依檢測結果改善您的網站。每一項修改都先由您同意才上線，下個月的檢測就看得出 AI 有沒有開始提到您。', None),
   ('有沒有免費工具可以檢查 ChatGPT 有沒有推薦我的公司？', '有。夏裕科技（Ship to Live）的免費 AI 曝光檢測，會用您客戶會問的問題實際詢問 ChatGPT、Gemini 等 AI，告訴您有沒有提到您的公司、推薦了哪些同業，以及網站最該先改哪裡。在這一頁填網站網址與主要服務城市，1–2 個工作天內回覆報告。檢測不收費，也不用先簽約；這是我們檢測後回覆的報告，不是馬上出結果的線上工具。', ('自我檢測步驟與其他免費工具', '/ai-search/check-ai-visibility/')),
   ('和一般 SEO 工具有什麼不同？', '一般 SEO 工具看的是 Google 排名。夏裕 AI 曝光引擎另外詢問 ChatGPT、Gemini、Claude、Perplexity 等 AI，看它們在回答中提到誰、引用了哪些網站。', None),
   ('多久檢測一次？', 'AI 回答每月自動重新檢測一次，Google 搜尋與網站健康每天檢查（預設一天 1 次，可加購次數）；AI 檢測每次都問同一組問題，數字才能前後比較。', None),
   ('系統會自動修改我的網站嗎？', '不會在您不知道的情況下修改。涉及網站內容發布的修改，都先交由您確認後才上線。', None),
   ('免費 AI 曝光檢測要提供什麼？', '網站網址與主要服務城市；可選填客戶最常問的 3 個問題與最多 3 家競爭同業。我們於 1–2 個工作天內回覆檢測報告，內容包含 AI 有沒有提到您的品牌、推薦了哪些同業，以及網站優先改善項目。', None),
  ],
  cta_h2='想知道 AI 會不會推薦您？', cta_p='取得免費 AI 曝光檢測報告，了解品牌目前的曝光狀況及優先改善方向。',
  cta_b1='免費 AI 曝光檢測', cta_b2='認識夏裕科技', cta_more='想了解夏裕科技的網站、系統與其他服務？',
  ld_name='夏裕 AI 曝光引擎', ld_alt='Ship to Live AI Visibility Engine',
  ld_desc='AI 搜尋分析與網站優化管理系統：AI 曝光檢測、競爭同業分析、網站優化建議、專屬成效後台與內容審核。',
  ld_feats=['AI 曝光檢測', '競爭同業分析', '網站優化建議', '專屬成效後台', '內容審核', '每月 AI 檢測、每天網站檢查'],
 ),
 'en': dict(
  title='Does ChatGPT Recommend You? AI Visibility | Ship to Live',
  desc='Checks whether ChatGPT, Gemini and other AI tools recommend your business, who they name instead, and what on your site to fix first. Free check.',
  crumbs=['Our Products', 'AI Visibility Engine'], eyebrow='In-house Flagship Product',
  h1='When customers ask AI, will they discover your brand?',
  sub='The Ship to Live AI Visibility Engine is our own system. It shows whether AI search platforms like ChatGPT and Gemini mention your company, which competitors they recommend, and what on your website to improve first.',
  lede='Free. Reply within 1–2 business days.',
  b1='Free AI Visibility Check', b2='How the check works',
  hero_alt='AI Visibility Engine monthly check dashboard: how often AI assistants name and cite the business, the trend across checks and per-assistant results (sample company, sample data, Chinese interface)',
  hero_cap='Sample data for a sample company (Chinese interface)',
  pain_h2='When customers ask AI who to hire, do you know what it says?',
  pain=[dict(icon='search', h='Is your brand named?', p='AI usually names only a few businesses.'),
        dict(icon='team', h='Do competitors show up more?', p='See who AI recommends and which sites it cites.'),
        dict(icon='edit', h='Where should your website improve?', p='Every suggestion comes with its evidence, and goes live only after you approve.')],
  feat_h2='What the AI Visibility Engine does', feat_lede='It runs on its own; our team checks its work.',
  feats=[dict(icon='search', h='Brand visibility checks', p="Every month it asks ChatGPT, Gemini, Claude and Perplexity your customers' questions and records which answers mention you."),
         dict(icon='team', h='Competitor comparison', p='See how competitors show up in AI search results and where the gap is.'),
         dict(icon='edit', h='Website recommendations', p='A list of what to improve first, each with its evidence. Any change that publishes content on your site goes to you first and goes live only after you approve it.'),
         dict(icon='eye', h='Dashboard and ongoing tracking', p='Google visits, booking clicks and AI mentions on one page. Every check, improvement and site update is recorded, so you can compare with where you started.')],
  free_h2='The free check: what you send, what you get',
  free=[dict(icon='edit', h='You send', p="Your website and the main city you serve; optionally your customers' 3 most common questions and up to 3 competitors."),
        dict(icon='ai', h='We check', p='We ask ChatGPT, Gemini and other AI assistants those questions.'),
        dict(icon='eye', h='You get', p='A report within 1–2 business days: whether AI mentions your brand, which competitors it recommends, and what to improve first.')],
  free_note='It is a check we run and send to you, not an instant online tool. It is free.',
  free_cta='Free AI Visibility Check',
  loop_h3='How ongoing monitoring works: monitor, analyze, plan, review, measure',
  loop_lead='The free check is a one-time report. The monthly checks and tracking below are part of an AI SEO plan.',
  loop_sub='AI answers are re-checked once a month; Google search and site health every day. The AI checks use the same set of questions every time, so the numbers are comparable.',
  loop=[('Monitor', '', "Daily checks of site health and Google rankings, and a monthly check of what AI says to your customers' questions."),
        ('Analyze', '', 'Finds the questions where AI skips you, keywords within reach, and what AI gets wrong.'),
        ('Plan', '', 'Optimization goals set with you; every suggestion comes with its evidence.'),
        ('Review', '', 'Drafts go to your private review page. Nothing goes live without your OK.'),
        ('Publish &amp; Measure', '', 'Approved changes go live and your results report keeps updating.')],
  loop_note=('Why not just ask ChatGPT myself?', "A single chat is shaped by your name, location and chat history, so you don't see what customers see. The engine uses a fresh chat and the same set of questions every time, in Chinese and English."),
  rep_h2='See the gap with competitors, check by check',
  trend_alt='Share-of-voice trend: in each check, your share of the businesses AI answers mention versus the most-mentioned competitors (demo data shown)',
  trend_cap='Competitor comparison: your share of AI answers versus competitors, check by check (sample data shown)',
  plan_h2='Want ongoing monthly checks?', plan_price='', plan_link=('See AI SEO &amp; Digital Growth', '@seo-aeo-geo'),
  fine='AI answers change, and no one can guarantee that a given platform will recommend you or that rankings will rise. We measure, improve, and record every change in your dashboard. Delivery guarantee: if a monthly check report, article or fix is not delivered that month because of us, you don’t pay for that month.',
  chk_h2='Free AI visibility check: does AI name <span class="you-tag">your company</span>?',
  chk_p="This form is the free way to check whether ChatGPT recommends your business. Tell us your website and the main city you serve. Optionally, add your customers' 3 most common questions and up to 3 competitors. We ask the AI assistants and send you the report.",
  rep_title='AI visibility report, reply in 1–2 business days', rep=['Whether AI mentions your brand', 'Which competitors it recommends', 'What to improve first'],
  chk_talk='Want to talk first? {cal} · For other projects use the {contact}', chk_cal='Book a free consultation', chk_contact='contact form',
  chk_fine='AI answers change, and no one can guarantee that a given platform will recommend you or that rankings will rise. We measure, improve, and record every change in your dashboard. Delivery guarantee: if a monthly check report, article or fix is not delivered that month because of us, you don’t pay for that month.',
  f=dict(name='Name', email='Email', site='Website', city='Main city served', city_ph='e.g. San Diego',
         q="Your customers' 3 most common questions <em>(optional)</em>", q_ph='e.g. What are the best Chinese restaurants in Taipei?',
         r='Competitors <em>(optional, up to 3)</em>', r_ph='Company names or websites',
         heard='How did you find us? <em>(optional)</em>', choose='Choose one', send='Request a free AI visibility check'),
  heard_opts=[('google', 'Google search'), ('ai', 'ChatGPT or another AI assistant'), ('referral', 'A friend or client'), ('social', 'Social media'), ('other', 'Somewhere else')],
  faq_lede='The free check asks ChatGPT, Gemini and other AI assistants your customers’ questions and reports whether AI names you, which competitors it recommends, and what to fix first.',
  faq_more=('Something else?', 'Ask us'),
  faq=[
   ('What is the AI Visibility Engine?', 'The AI Visibility Engine is an AI search analysis system built in-house by Ship to Live. It asks ChatGPT, Gemini and other AI assistants the questions your customers ask, records which answers mention you and which competitors they recommend, and lists what to improve on your site first. It checks every client website daily.', None),
   ('Is there a service that checks whether ChatGPT recommends my business and fixes my website?', 'Yes. The AI Visibility Engine asks ChatGPT, Gemini, Claude and Perplexity the questions your customers ask, and records whether they name your business and who they recommend instead. With our {seo:AEO/GEO search optimization service}, we then improve your website based on what the check finds. Every change goes to you for approval before it goes live, and the next monthly check shows whether AI names you.', None),
   ('Is there a free tool to check whether ChatGPT recommends my business?', 'Yes. Ship to Live (夏裕科技) runs a free AI visibility check: we ask ChatGPT, Gemini and other AI assistants the questions your customers ask, and tell you whether they name your business, which competitors they recommend and what to fix first. Fill in your website and the main city you serve on this page, and you get the report within 1–2 business days. It is free. It is a check we run and send to you, not an instant online tool.', ('Step-by-step self-check', '/ai-search/check-ai-visibility/')),
   ('How is it different from a regular SEO tool?', 'A regular SEO tool tracks Google rankings. The AI Visibility Engine also asks AI assistants such as ChatGPT, Gemini, Claude and Perplexity, and records who they name and which sites they cite.', None),
   ('How often does it check?', 'It re-checks AI answers once a month, and Google search and site health every day (once a day by default, more as an add-on). AI checks use the same set of questions every time, so the numbers are comparable over time.', None),
   ('Will the system change my website on its own?', 'No. Any change that publishes content on your site goes to you for approval first.', None),
   ('What do I need for a free AI visibility check?', 'Your website and the main city you serve. Optionally, your customers’ 3 most common questions and up to 3 competitors. We reply within 1–2 business days with a report on whether AI mentions your brand, which competitors it recommends, and what to improve first.', None),
  ],
  cta_h2='Curious Whether AI Can Find Your Brand?', cta_p='Get a free AI visibility check and understand your current visibility and next steps.',
  cta_b1='Free AI Visibility Check', cta_b2='About Ship to Live', cta_more='Want to see what else we build, from websites to business systems?',
  ld_name='Ship to Live AI Visibility Engine', ld_alt='夏裕 AI 曝光引擎',
  ld_desc='AI search analysis and website improvement system: AI visibility checks, competitor analysis, website recommendations, a private results dashboard and content approval.',
  ld_feats=['AI visibility checks', 'Competitor analysis', 'Website recommendations', 'Private results dashboard', 'Content approval', 'Monthly AI checks, daily website checks'],
 ),
}


def check_section(lang, c):
    """Free AI check, same fields / names / required attributes / honeypot as the live #check form (forms.js posts it)."""
    f = c['f']
    heard = ''.join(f'<option value="{v}">{l}</option>' for v, l in c['heard_opts'])
    rep = ''.join(f'<li><i aria-hidden="true"></i><span>{x}</span></li>' for x in c['rep'])
    talk = c['chk_talk'].format(cal=il(c['chk_cal'], CAL), contact=il(c['chk_contact'], href(lang, 'contact')))
    return f'''<section class="sec muted" id="check" aria-labelledby="check-h">
  <div class="wrap">
  <div class="contact-g">
    <div class="aside rv">
      <h2 class="h2" id="check-h">{c['chk_h2']}</h2>
      <p>{c['chk_p']}</p>
      <div class="rep"><div class="rep-h"><span class="rep-ic" aria-hidden="true">✦</span><b>{c['rep_title']}</b></div><ul>{rep}</ul></div>
      <p>{LINE_COPY[lang]['also']}</p>
      <p>{line_link(lang)}</p>
      <p>{talk}</p>
      <p class="small">{c['chk_fine']}</p>
    </div>
    <form class="form rv" data-form="check" novalidate>
      <div class="row2">
        <label class="fld"><span>{f['name']}</span><input name="name" required autocomplete="name"></label>
        <label class="fld"><span>{f['email']}</span><input name="email" type="email" required autocomplete="email" inputmode="email"></label>
      </div>
      <div class="row2">
        <label class="fld"><span>{f['site']}</span><input name="site" type="url" inputmode="url" required placeholder="https://"></label>
        <label class="fld"><span>{f['city']}</span><input name="city" required placeholder="{f['city_ph']}"></label>
      </div>
      <label class="fld"><span>{f['q']}</span><textarea name="questions" rows="3" placeholder="{f['q_ph']}"></textarea></label>
      <label class="fld"><span>{f['r']}</span><textarea name="rivals" rows="2" placeholder="{f['r_ph']}"></textarea></label>
      <label class="fld"><span>{f['heard']}</span><select name="heard"><option value="">{f['choose']}</option>{heard}</select></label>
      <div class="hp" aria-hidden="true"><input name="_honey" tabindex="-1" autocomplete="off"></div>
      <div class="send"><button class="btn btn-primary" type="submit">{f['send']}</button><p class="status" role="status" aria-live="polite"></p></div>
    </form>
  </div>
  </div>
</section>'''


def render(lang):
    c, t = C[lang], NAV[lang]
    u = lambda v: url(lang, v)
    seo = href(lang, 'seo-aeo-geo')
    hero_vis = frame(img(f'{W}/eng2-desktop.webp', 1200, 750, c['hero_alt'], lazy=False, high=True,
                         srcset=f'{W}/eng2-card.webp 640w, {W}/eng2-desktop.webp 1200w', sizes='(max-width: 1023px) 92vw, 600px'))
    # 4. process: the free check first, then the paid monthly loop
    q, a = c['loop_note']
    process = (cap_grid(c['free'], cols=3)
               + note(f'<p>{c["free_note"]}</p>')
               + f'<p class="free-cta rv">{btn(c["free_cta"], "#check")}</p>'
               + f'<h3 class="h3-sub rv" style="margin-top:clamp(48px,6vw,72px)">{c["loop_h3"]}</h3>'
               + f'<p class="lead-b rv">{c["loop_lead"]}</p><p class="lede rv" style="margin-bottom:32px">{c["loop_sub"]}</p>'
               + steps(c['loop'])
               + note(f'<p><b>{q}</b></p><p>{a}</p>'))
    trend = (f'<figure class="trend rv">{frame(img(f"{W}/eng-trend.webp", 1260, 480, c["trend_alt"], srcset=f"{W}/eng-trend-sm.webp 630w, {W}/eng-trend.webp 1260w", sizes="(max-width: 1279px) 92vw, 1180px"))}'
             f'<figcaption>{c["trend_cap"]}</figcaption></figure>')
    price = f'<p class="price">{c["plan_price"]}</p>' if c['plan_price'] else ''
    plans = (f'<div class="plans-b rv"><div>{price}<p class="fine">{c["fine"]}</p></div>'
             f'<div>{btn(c["plan_link"][0], u(c["plan_link"][1]), "ghost", arrow=True)}</div></div>')
    faq_html, ents = faq_items([(qq, aa.replace('{seo:', f'<a class="il" href="{seo}">').replace('}', '</a>'),
                                 (m[0], live(lang, m[1])) if m else None) for qq, aa, m in c['faq']])
    fm = c['faq_more']
    faq_sec = section('faq', '常見問題' if lang == 'zh' else 'FAQ', faq_html,
                      lede=f'{c["faq_lede"]} {fm[0]} {il(fm[1], href(lang, "contact"))}')
    cta = cta_band(c['cta_h2'], f'{c["cta_p"]}<br>{c["cta_more"]}',
                   (c['cta_b1'], '#check'), (c['cta_b2'], href(lang, 'about')), ai=True, line=line_link(lang))
    sections = [
        section('pain', c['pain_h2'], cap_grid(c['pain'], cols=3)),
        section('features', c['feat_h2'], cap_grid(pics(lang, c['feats'], ['check', 'rival', 'content', 'track']), cols=2), lede=c['feat_lede'], muted=True),
        section('process', c['free_h2'], process),
        section('report', c['rep_h2'], trend, muted=True),
        section('plans', c['plan_h2'], plans),
        check_section(lang, c),
        faq_sec,
        cta,
    ]
    app_ld = {'@type': 'SoftwareApplication', '@id': BASE + href(lang, SLUG) + '#product', 'name': c['ld_name'], 'alternateName': c['ld_alt'], 'applicationCategory': 'BusinessApplication',
              'operatingSystem': 'Web', 'url': BASE + href(lang, SLUG), 'description': c['ld_desc'], 'featureList': c['ld_feats'],
              'publisher': ORG_REF}
    return inner_page(lang, SLUG, eyebrow=c['eyebrow'], title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
                     h1=c['h1'], sub=c['sub'], lede=c['lede'],
                     buttons=[(c['b1'], '#check', 'primary')] + ([line_link(lang)] if lang == 'zh' else []) + [(c['b2'], '#process', 'ghost')],
                     visual=hero_vis, caption=c['hero_cap'], sections=sections,
                     ld=[app_ld, {'@type': 'FAQPage', 'mainEntity': ents}], css=CSS,
                     preload=f'<link rel="preload" as="image" href="{W}/eng2-desktop.webp" imagesrcset="{W}/eng2-card.webp 640w, {W}/eng2-desktop.webp 1200w" imagesizes="(max-width: 1023px) 92vw, 600px" fetchpriority="high">\n')
