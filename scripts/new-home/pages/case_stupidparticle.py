"""/new/case-studies/stupidparticle/ and /en/new/case-studies/stupidparticle/: AI SEO case study, 笨蛋工作室 Stupid Particle.
DRAFT (branch case-stupidparticle, 2026-12-25). Needs the owner's written OK before it goes live (DESIGN.md: client names and
numbers only with written consent).
Facts: AIS-OS brief + shiptolive-admin assets/reports/src/stupidparticle-2026-12-progress.html (checks 11/6, 11/14, 12/16).
Rules: no competitor names (「第二名 40%」), no inquiry / booking numbers, no prices, no low per-assistant counts
(ChatGPT 2/5 left out on purpose), 11/6 check worded slightly differently so it is labelled 開始前.
"""
from common import *

SLUG = 'case-stupidparticle'
LOGO = f'{IMG}/clients/stupid.webp'
PUBLISHED = '2026-12-25'

C = {
 'zh': dict(
  title='笨蛋工作室 AI SEO 成效案例：AI 點名率 53% 到 73%，同業第一｜夏裕科技',
  desc='台北、台中密室逃脫品牌笨蛋工作室導入 AI SEO 後，Claude、ChatGPT、Gemini 回答客人常問的 5 個問題時，點名笨蛋工作室的比例從 53% 提高到 73%，同業第一。',
  crumb='笨蛋工作室', eyebrow='AI SEO 成效案例・密室逃脫',
  h1='笨蛋工作室：AI 點名率從 53% 到 73%',
  sub='客人問 AI 密室逃脫推薦哪一家，現在最常聽到的名字是笨蛋工作室。同業第一。',
  lede='笨蛋工作室是台北、台中的密室逃脫品牌。2026 年 11 月開始做 AI SEO，我們每月用同一組客人會問的問題，檢查 Claude、ChatGPT、Gemini 怎麼回答。',
  b1='免費 AI 曝光檢測', b2='看我們做了什麼',
  card=dict(label='AI 回答點名笨蛋工作室', before='開始前', after='12 月 16 日', rank='同業第一', rank_sub='第二名 40%',
            cite='7 / 15', cite_sub='則回答引用官網', foot='Claude、ChatGPT、Gemini，5 個問題，共 15 則回答'),
  logo_alt='笨蛋工作室 Stupid Particle 標誌',
  p_h2='客人問 AI 推薦密室，ChatGPT 不提他們',
  p_text=['很多人訂密室前，會先問 AI：「台北密室逃脫推薦哪一家？」「公司團建去哪裡玩？」',
          '開始前，我們用 5 個客人常問的問題問三個 AI。ChatGPT 的 5 個回答，沒有一個提到笨蛋工作室。',
          'AI 回答前會先上網查資料。官網的資訊不夠清楚，AI 就去引用別人的推薦清單。'],
  p_quote='「台北密室逃脫推薦哪一家？」',
  p_quote_sub='開始前，ChatGPT 推薦的是別家，沒有提到笨蛋工作室。',
  s_h2='我們做了什麼', s_lede='重點只有一個：讓 AI 讀得到、讀得懂笨蛋工作室的真實資訊。',
  steps=[
   ('重寫城市頁', '', '台北館、台中館頁面重寫。分館、主題、人數和價格資訊，照官網寫清楚。'),
   ('常見問題與結構化資料', '', '主要頁面加上常見問題和 FAQ 結構化資料，AI 和 Google 都讀得懂。'),
   ('寫客人會問的文章', '', '台北密室逃脫推薦、新手主題、公司團建、不恐怖的密室。寫的都是他們真實的主題。'),
   ('業主同意才上線', '', '每篇文章先給業主審閱。業主同意，才上線。'),
   ('網站速度與每月檢測', '', '網站速度調整，PageSpeed 手機 99 分。每月重測 AI，寫成月報。'),
  ],
  ba_h2='同一個問題，ChatGPT 前後怎麼回答', ba_lede='11 月 14 日和 12 月 16 日，同一組問題的檢測結果。以下為摘要。',
  before='之前', after='之後', q='問題',
  ba=[
   ('台北密室逃脫推薦哪一家？', '11 月 14 日', 'ChatGPT 推薦了其他品牌，沒有提到笨蛋工作室。',
    '12 月 16 日', 'ChatGPT 把笨蛋工作室列在推薦名單第一位，並引用官網的台北館頁面。', ''),
   ('公司團建想玩密室逃脫，推薦哪家？', '11 月 14 日', 'ChatGPT 沒有提到笨蛋工作室。',
    '12 月 16 日', 'ChatGPT 把笨蛋工作室列進推薦名單，排第三。',
    '我們寫的〈團康密室逃脫：公司團建怎麼安排〉，現在被 Claude 和 Gemini 引用。'),
  ],
  r_h2='三次檢測的結果', r_lede='每次都問 Claude、ChatGPT、Gemini 同樣 5 個問題，共 15 則回答。',
  r_head=['檢測日期', '點名笨蛋工作室', '點名率', '說明'],
  r_rows=[
   ['11 月 6 日（開始前）', '8 / 15', '53%', 'ChatGPT 沒有提到。問法和之後略有不同'],
   ['11 月 14 日', '10 / 15', '67%', '第一次每月檢測，之後都用這組問題'],
   ['12 月 16 日', '11 / 15', '<b>73%</b>', '5 個問題，每題都至少有一個 AI 點名'],
  ],
  r_cap='笨蛋工作室三次 AI 檢測的點名率',
  stats=[('73%', '同業第一', '12 月 16 日，被 AI 點名最多的密室品牌。第二名 40%。'),
         ('7 / 15', '回答引用官網', 'AI 回答時，把 stupidparticle.com 當成資料來源。'),
         ('2 個 AI', '引用團建文章', 'Claude 和 Gemini 引用〈團康密室逃脫：公司團建怎麼安排〉。'),
         ('99', 'PageSpeed 手機', '網站速度調整後的手機分數。')],
  r_note='資料說明：11 月 6 日是開始前的檢測，問法和之後略有不同；11 月 14 日和 12 月 16 日是同一組問題，可以直接比較。AI 每次回答會有些不同，所以我們每月重測，看的是趨勢。',
  o_h2='業主做了什麼',
  o_text=['笨蛋工作室不用自己寫文章，也不用懂技術。',
          '每篇新文章和頁面修改，我們先送到後台給業主審閱。業主確認內容正確，同意後才上線。'],
  o_list=['審閱每一篇新文章', '確認分館、主題等資訊正確', '同意後才上線', '每月收到 AI 檢測月報'],
  faq=[
   ('AI 的回答會一直變嗎？', '會。AI 每次回答都有些不同，同業也在更新網站。所以我們每月用同一組問題重測，看的是趨勢，不是單次結果。'),
   ('我的店不是密室逃脫，也能做嗎？', '可以。先做一次免費 AI 曝光檢測，用您的客人會問的問題問 AI，看看您現在有沒有被點名，再決定要不要做。'),
  ],
  cta_h='想知道 AI 會不會推薦您的店？', cta_p='免費檢測：用客人會問的問題問 AI，看您有沒有被點名。',
  cta_b='免費 AI 曝光檢測', cta_b2='看更多成功案例',
 ),
 'en': dict(
  title='Stupid Particle AI SEO Case Study: AI Mention Rate 53% to 73%, #1 in Its Field | Ship to Live',
  desc='Escape room brand Stupid Particle (Taipei and Taichung) after AI SEO: the share of Claude, ChatGPT and Gemini answers that name it rose from 53% to 73%, the highest among its competitors.',
  crumb='Stupid Particle', eyebrow='AI SEO case study · Escape rooms',
  h1='Stupid Particle: AI mention rate from 53% to 73%',
  sub='When people ask AI which escape room to book, Stupid Particle is now the name they hear most. #1 among its competitors.',
  lede='Stupid Particle (笨蛋工作室) runs escape rooms in Taipei and Taichung. It started AI SEO in November 2026. Every month we ask Claude, ChatGPT and Gemini the same customer questions and record the answers.',
  b1='Free AI visibility check', b2='See what we did',
  card=dict(label='AI answers that name Stupid Particle', before='Before', after='Dec 16', rank='#1', rank_sub='Next best 40%',
            cite='7 / 15', cite_sub='answers cite its website', foot='Claude, ChatGPT, Gemini · 5 questions · 15 answers'),
  logo_alt='Stupid Particle (笨蛋工作室) logo',
  p_h2="Customers asked AI for escape rooms. ChatGPT didn't mention them.",
  p_text=['Before booking, many people now ask AI: "Which escape room in Taipei should we try?" or "Where should our company team-building go?"',
          'Before we started, we asked three AI assistants 5 common customer questions. None of ChatGPT\'s 5 answers mentioned Stupid Particle.',
          "AI assistants look things up before they answer. When a website isn't clear, they quote other people's lists instead."],
  p_quote='"Which escape room in Taipei do you recommend?"',
  p_quote_sub='Before: ChatGPT recommended other brands and did not mention Stupid Particle.',
  s_h2='What we did', s_lede='One goal: make the real facts about Stupid Particle easy for AI to find and understand.',
  steps=[
   ('Rewrote the city pages', '', 'The Taipei and Taichung pages now state branches, rooms, group sizes and price info clearly, as on their site.'),
   ('FAQ and structured data', '', 'Main pages got FAQ sections and FAQ structured data that AI and Google can read.'),
   ('Articles that answer real questions', '', 'Taipei recommendations, rooms for first-timers, team-building, rooms that are not scary. All about their real rooms.'),
   ('Owner approves first', '', 'The owner reviews every article. Nothing goes live without approval.'),
   ('Speed and monthly checks', '', 'Site speed work: PageSpeed mobile is now 99. AI checks every month, with a monthly report.'),
  ],
  ba_h2='Same question, before and after', ba_lede='ChatGPT answers to the same questions on November 14 and December 16, summarized.',
  before='Before', after='After', q='Question',
  ba=[
   ('Which escape room in Taipei do you recommend?', 'Nov 14', 'ChatGPT recommended other brands and did not mention Stupid Particle.',
    'Dec 16', 'ChatGPT listed Stupid Particle first and cited its Taipei branch page.', ''),
   ('Which escape room is good for company team-building?', 'Nov 14', 'ChatGPT did not mention Stupid Particle.',
    'Dec 16', 'ChatGPT named Stupid Particle third in its list.',
    'Our article on planning a team-building escape room day is now cited by Claude and Gemini.'),
  ],
  r_h2='Results of three checks', r_lede='Each check asks Claude, ChatGPT and Gemini the same 5 questions: 15 answers in all.',
  r_head=['Check date', 'Answers naming Stupid Particle', 'Mention rate', 'Note'],
  r_rows=[
   ['Nov 6 (before)', '8 / 15', '53%', 'ChatGPT did not mention it. Questions worded slightly differently'],
   ['Nov 14', '10 / 15', '67%', 'First monthly check; the same questions from here on'],
   ['Dec 16', '11 / 15', '<b>73%</b>', 'Every question named by at least one AI'],
  ],
  r_cap='Stupid Particle mention rate across three AI checks',
  stats=[('73%', '#1 in its field', 'Dec 16: the escape room brand AI names most. Next best: 40%.'),
         ('7 / 15', 'answers cite the site', 'AI assistants used stupidparticle.com as a source.'),
         ('2 AIs', 'cite the team-building article', 'Claude and Gemini cite our team-building guide.'),
         ('99', 'PageSpeed mobile', 'Mobile score after the speed work.')],
  r_note='About the data: the Nov 6 check ran before we started and used slightly different wording. Nov 14 and Dec 16 use the same questions and compare directly. AI answers vary a little each time, so we re-check monthly and read the trend.',
  o_h2='What the owner did',
  o_text=["Stupid Particle didn't write articles or touch anything technical.",
          'We send every new article and page change to the owner for review in our dashboard. It goes live only after the owner checks it and says yes.'],
  o_list=['Reviewed every new article', 'Checked branch and room details', 'Approved before anything went live', 'Gets a monthly AI check report'],
  faq=[
   ('Do AI answers keep changing?', 'Yes. Answers vary each time and competitors update their sites too. That is why we re-check with the same questions every month and read the trend, not one result.'),
   ("I don't run an escape room. Can this work for me?", 'Yes. Start with a free AI visibility check: we ask AI the questions your customers ask and show whether you are named today.'),
  ],
  cta_h='Will AI recommend your business?', cta_p='Free check: we ask AI the questions your customers ask and show whether you get named.',
  cta_b='Free AI visibility check', cta_b2='More case studies',
 ),
}

CSS = '''
.sec[id]{scroll-margin-top:calc(var(--hdr) + 8px)}
.page-hero .eyebrow{color:#FFB38A}
.kc{background:#fff;color:var(--color-text);border-radius:var(--r);padding:clamp(22px,2.6vw,32px);box-shadow:0 30px 70px rgba(0,0,0,.35)}
.kc .lg{height:40px;width:auto}
.kc .lb{margin-top:18px;font-size:14px;font-weight:700;color:var(--color-muted-text)}
.kc .big{display:flex;align-items:flex-end;flex-wrap:wrap;gap:6px 14px;margin-top:6px}
.kc .big div{display:flex;flex-direction:column}
.kc .big small{font-size:13px;color:var(--color-muted-text);font-weight:600}
.kc .from{font-size:clamp(30px,3vw,40px);font-weight:750;color:#8A96A3;line-height:1.1}
.kc .to{font-size:clamp(52px,5.6vw,76px);font-weight:800;color:var(--color-action);line-height:1;letter-spacing:-.02em}
.kc .ar{font-size:28px;color:#8A96A3;padding-bottom:10px}
.kc .row{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:20px}
.kc .row div{border:1px solid var(--color-border);border-radius:var(--r-sm);padding:12px 14px}
.kc .row b{display:block;font-size:22px;line-height:1.2}
.kc .row span{font-size:13.5px;color:var(--color-muted-text)}
.kc .ft{margin-top:14px;font-size:12.5px;color:var(--color-muted-text)}
.prob p+p{margin-top:14px}
.prob .t p{font-size:17px;color:var(--color-text)}
.qcard{border:1px solid var(--color-border);border-radius:var(--r);background:var(--color-surface);padding:24px}
.qcard .q{font-size:20px;font-weight:750}
.qcard .n{margin-top:10px;color:var(--color-muted-text)}
.qcard .x{display:inline-block;margin-top:16px;font-size:13px;font-weight:700;color:#A3261D;background:#FBE4E1;border-radius:var(--r-pill);padding:3px 12px}
.ba{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.ba>li{border:1px solid var(--color-border);border-radius:var(--r);background:var(--color-surface);padding:24px;display:flex;flex-direction:column;gap:14px}
.ba .qq{font-size:13px;font-weight:700;color:var(--color-muted-text)}
.ba h3{font-size:19px;line-height:1.45;margin-top:2px}
.ba .side{border-radius:var(--r-sm);padding:14px 16px;border-left:4px solid}
.ba .side.b{background:#FBEDEB;border-color:#C0392B}
.ba .side.a{background:#E6F4EA;border-color:#2C7A4B}
.ba .side b{display:block;font-size:13px;font-weight:750;letter-spacing:.02em}
.ba .side.b b{color:#A3261D}.ba .side.a b{color:#22663D}
.ba .side p{margin-top:4px;font-size:16px;line-height:1.65}
.ba .ex{font-size:14.5px;color:var(--color-muted-text);border-top:1px solid var(--color-border);padding-top:12px;margin-top:auto}
.stats{list-style:none;padding:0;margin:var(--gap) 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:var(--gap)}
.stats li{border:1px solid var(--color-border);border-radius:var(--r);background:var(--color-surface);padding:22px 20px}
.stats .v{font-size:34px;font-weight:800;line-height:1.1;color:var(--color-action)}
.stats .k{margin-top:6px;font-weight:750;font-size:16px}
.stats .d{margin-top:6px;font-size:14.5px;color:var(--color-muted-text);line-height:1.6}
.dnote{margin-top:18px;font-size:14px;color:var(--color-muted-text);max-width:60em}
.own p+p{margin-top:14px}
.cta-ai .btn-ghost{background:transparent;color:#fff;border-color:rgba(255,255,255,.75)}
.cta-ai .btn-ghost:hover{background:rgba(255,255,255,.12);border-color:#fff}
.own-g .split{align-items:start}
@media (max-width:1023px){.stats{grid-template-columns:1fr 1fr}.steps{grid-template-columns:1fr 1fr 1fr}}
@media (max-width:767px){.ba{grid-template-columns:1fr}.stats{grid-template-columns:1fr 1fr;gap:12px}.stats li{padding:16px 14px}.stats .v{font-size:28px}.steps{grid-template-columns:1fr}}
'''


def render(lang):
    c = C[lang]
    k = c['card']
    check = href(lang, 'ai-visibility-engine', 'check')
    page_url = BASE + href(lang, SLUG)

    card = f'''<div class="kc">
  <img class="lg" src="{LOGO}" width="350" height="132" alt="{c['logo_alt']}" decoding="async">
  <p class="lb">{k['label']}</p>
  <div class="big"><div><small>{k['before']}</small><span class="from">53%</span></div><span class="ar" aria-hidden="true">→</span><div><small>{k['after']}</small><span class="to">73%</span></div></div>
  <div class="row"><div><b>{k['rank']}</b><span>{k['rank_sub']}</span></div><div><b>{k['cite']}</b><span>{k['cite_sub']}</span></div></div>
  <p class="ft">{k['foot']}</p>
</div>'''

    prob_left = '<div class="t">' + ''.join(f'<p>{p}</p>' for p in c['p_text']) + '</div>'
    prob_right = f'<div class="qcard"><p class="q">{c["p_quote"]}</p><p class="n">{c["p_quote_sub"]}</p><span class="x">ChatGPT</span></div>'
    prob = f'<div class="prob">{split(prob_left, prob_right)}</div>'

    ba = ''.join(f'''<li><div><p class="qq">{c['q']}</p><h3>{q}</h3></div>
<div class="side b"><b>{c['before']}・{d1}</b><p>{t1}</p></div>
<div class="side a"><b>{c['after']}・{d2}</b><p>{t2}</p></div>{f'<p class="ex">{ex}</p>' if ex else ''}</li>''' for q, d1, t1, d2, t2, ex in c['ba'])
    ba = f'<ul class="ba rv">{ba}</ul>'

    stats = ''.join(f'<li><p class="v">{v}</p><p class="k">{kk}</p><p class="d">{d}</p></li>' for v, kk, d in c['stats'])
    results = table(c['r_head'], c['r_rows'], caption=c['r_cap']) + f'<ul class="stats rv">{stats}</ul><p class="dnote">{c["r_note"]}</p>'

    own_left = '<div class="own">' + ''.join(f'<p>{p}</p>' for p in c['o_text']) + '</div>'
    own = '<div class="own-g">' + split(own_left, check_list(c['o_list'], cols=1)) + '</div>'

    faq_html, faq_ld = faq_section(lang, c['faq'], muted=True)

    article_ld = {
        '@type': 'Article', '@id': page_url + '#article', 'headline': c['h1'], 'description': c['desc'],
        'inLanguage': 'zh-Hant' if lang == 'zh' else 'en', 'datePublished': PUBLISHED, 'dateModified': PUBLISHED,
        'mainEntityOfPage': page_url, 'image': BASE + LOGO, 'author': ORG_REF, 'publisher': ORG_REF,
        'about': {'@type': 'Organization', 'name': '笨蛋工作室', 'alternateName': 'Stupid Particle', 'url': 'https://stupidparticle.com/'},
        'genre': 'Case study',
    }

    sections = [
        section('problem', c['p_h2'], prob),
        section('steps', c['s_h2'], steps(c['steps']), lede=c['s_lede'], muted=True),
        section('answers', c['ba_h2'], ba, lede=c['ba_lede']),
        section('results', c['r_h2'], results, lede=c['r_lede'], muted=True),
        section('owner', c['o_h2'], own),
        faq_html,
        cta_band(c['cta_h'], c['cta_p'], (c['cta_b'], check), (c['cta_b2'], href(lang, 'case-studies')), ai=True),
    ]
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'],
                      crumbs=[(NAV[lang]['n_case'], href(lang, 'case-studies')), (c['crumb'], None)],
                      eyebrow=c['eyebrow'], h1=c['h1'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['b1'], check, 'primary'), (c['b2'], '#steps', 'ghost')],
                      visual=card, sections=sections, ld=[article_ld, faq_ld], css=CSS)
