"""/new/seo-aeo-geo/ and /en/new/seo-aeo-geo/: AI SEO 與數位成長 / AI SEO & Digital Growth (service 6).
Copy deck: content/seo-aeo-geo.md. Method, #pricing (plans, conditions, price FAQ) and the main FAQ are the live text
(scripts/v2/bodies/{zh,en}/seo-aeo-geo.html); FAQPage JSON-LD is built from the visible FAQ. Only edits: no
「AI 搜尋優化」 in visible copy, consult buttons say 「預約免費諮詢」, the 5-step loop links to the engine page, and the
「除了 AI SEO…」 FAQ lists the six services (deck, pending Yufan).
Time-limited: the FAQ about the NT$699 limited-time offer shows only while the offer runs (common.PROMO_ATTR / PROMO_JS)
and is left out of the FAQPage JSON-LD. The article count (N_ARTS) is counted from the live hub at build time.
"""
import importlib

from common import *
from pics import pics
from pages.ai_visibility_engine import AI_CSS, il, live, faq_items

SLUG = 'seo-aeo-geo'

CSS = AI_CSS + """
/* hero: AI answer illustration (decorative; the figure has an aria-label) */
.sx{margin:0;position:relative;min-width:0}
.sx-card{background:#fff;color:var(--color-text);border-radius:16px;box-shadow:0 30px 70px rgba(0,0,0,.35);overflow:hidden}
.sx-top{display:flex;align-items:center;gap:6px;height:34px;padding:0 14px;background:#EEF1F4;border-bottom:1px solid var(--color-border);font-size:12.5px;color:#5B6875}
.sx-top i{width:9px;height:9px;border-radius:50%;background:#CBD3DB}
.sx-top span{margin-left:8px;font-weight:600}
.sx-top em{margin-left:auto;font-style:normal;font-size:11.5px;font-weight:700;color:var(--color-action);background:#FFF1EA;border-radius:999px;padding:1px 8px}
.sx-in{padding:18px 18px 20px;display:grid;gap:14px}
.sx-q{justify-self:end;max-width:85%;background:#131C26;color:#fff;border-radius:16px 16px 4px 16px;padding:10px 14px;font-size:15px;font-weight:600}
.sx-a{display:grid;grid-template-columns:32px 1fr;gap:12px;align-items:start}
.sx-av{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:#FFF1EA;color:var(--color-brand)}
.sx-av svg{width:18px;height:18px;fill:currentColor}
.sx-ln{display:block;height:8px;border-radius:4px;background:#E7EBEF;margin-bottom:8px}
.sx-ln.w2{width:72%}
.sx-a ol{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:8px}
.sx-a li{display:flex;align-items:center;gap:10px;padding:9px 12px;border:1px solid var(--color-border);border-radius:10px;font-size:14.5px;font-weight:650}
.sx-a li .n{flex:none;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;background:#EEF1F4;font-size:12px;font-weight:750}
.sx-a li.you{border-color:var(--color-brand);background:#FFF8F4}
.sx-a li.you .n{background:var(--color-brand);color:#fff}
.sx-a li.you .you-tag{background:var(--color-brand);color:#fff;font-size:13.5px;padding:1px 8px}
.sx-a li .bar{flex:1;height:6px;border-radius:3px;background:#EEF1F4}
.sx-a li .cite{flex:none;font-size:12px;font-weight:700;color:#1E7A45;background:#E3F3E8;border-radius:999px;padding:2px 8px}
.sx-src{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:10px;font-size:12.5px;color:var(--color-muted-text)}
.sx-src b{font-weight:650;border:1px solid var(--color-border);border-radius:999px;padding:1px 9px}
.sx-src b.on{border-color:var(--color-brand);color:var(--color-action);background:#FFF8F4}
.sx-c3{display:flex;gap:8px;padding:0 18px 18px}
.sx-c3 span{flex:1;text-align:center;font-size:13px;font-weight:750;letter-spacing:.04em;border-radius:8px;padding:6px 0;background:#F4F6F8}
.sx figcaption{margin-top:14px;background:rgba(255,255,255,.08);color:var(--on-dark-muted);border-color:var(--on-dark-border)}
/* pain quotes */
.quotes{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:var(--gap)}
.quotes li{position:relative;padding:22px 24px 22px 56px;border-radius:var(--r);border:1px solid var(--color-border);background:var(--color-surface);font-size:17px;font-weight:650;line-height:1.6}
.quotes li::before{content:"\\201C";position:absolute;left:20px;top:10px;font-size:44px;line-height:1;color:var(--color-brand);font-family:Georgia,serif}
.pain-a{margin-top:28px;font-size:clamp(17px,1.5vw,19px);font-weight:650;max-width:44em}
/* SEO / AEO / GEO */
.spec3{margin:22px 0;display:grid;gap:12px}
.spec3 > div{display:grid;grid-template-columns:150px 1fr;gap:16px;align-items:center;padding:16px 18px;border-radius:14px;background:var(--color-surface);border:1px solid var(--color-border)}
.spec3 dt{font-size:22px;font-weight:800;color:var(--color-action);line-height:1.2}
.spec3 dt span{display:block;font-size:13px;font-weight:650;color:var(--color-muted-text);margin-top:4px}
.spec3 dd{margin:0;font-size:16px;line-height:1.65}
.prose p{font-size:17px;line-height:1.8}
.prose p + p{margin-top:14px}
/* ladder */
.ladder{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:10px;max-width:760px}
.ladder li{display:grid;grid-template-columns:170px 1fr;gap:16px;padding:14px 18px;border-radius:12px;background:var(--color-surface);border:1px solid var(--color-border);font-size:15.5px;line-height:1.6}
.ladder li b{font-weight:750}
.ladder li span{color:var(--color-muted-text)}
.ladder li.mark{display:block;border:0;background:none;padding:2px 18px;font-size:14px;font-weight:700;color:var(--color-muted-text)}
.ladder li.mark.us{color:var(--color-action)}
.ladder li.top{border-color:var(--color-brand);background:#FFF8F4}
/* proof chart (static sample) */
.mc{margin:0}
.mc .frame{box-shadow:var(--shadow-hover);border-color:var(--color-border)}
.mc-b{padding:18px 20px 20px;background:#fff;color:var(--color-text);font-size:14px}
.mc-t{font-weight:750;font-size:15px}
.mc-badge{display:inline-block;font-size:11.5px;font-weight:700;background:#EEF1F4;border-radius:999px;padding:1px 8px;margin-left:6px;color:var(--color-muted-text)}
.mc-sum{margin-top:10px;font-size:14.5px}
.mc-sum small{display:block;color:var(--color-muted-text);font-size:13px}
.mc-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:14px}
.mc-cards div{border:1px solid var(--color-border);border-radius:10px;padding:10px 12px;display:grid;gap:2px}
.mc-cards div.on{border-color:var(--color-brand);background:#FFF8F4}
.mc-cards span{font-size:12px;color:var(--color-muted-text);font-weight:600}
.mc-cards b{font-size:26px;font-weight:800;line-height:1.1}
.mc-cards small{font-size:12px;color:var(--color-muted-text)}
.mc-svg{display:block;width:100%;height:auto;margin-top:14px}
.mc-svg .g{stroke:#E1E6EB}.mc-svg .ln{fill:none;stroke:var(--color-brand);stroke-width:3}.mc-svg circle{fill:#fff;stroke:var(--color-brand);stroke-width:2.5}
.mc-svg text{font-size:13px;fill:#536273;font-family:inherit}.mc-svg .v{font-weight:700;fill:#192630}
.mc-tbl{width:100%;border-collapse:collapse;margin-top:10px;font-size:13px}
.mc-tbl th,.mc-tbl td{text-align:left;padding:6px 4px;border-bottom:1px solid var(--color-border)}
.mc-tbl th{color:var(--color-muted-text);font-weight:650}
.mc-tbl .up{color:#1E7A45;font-weight:650}
.mc figcaption{margin-top:12px}
/* plans */
.plans{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap)}
.plan{position:relative;display:flex;flex-direction:column;padding:28px 24px 24px;border-radius:20px;background:var(--color-surface);border:1px solid var(--color-border)}
.plan.hot{border:2px solid var(--color-brand);box-shadow:var(--shadow-hover)}
.plan .tag{position:absolute;top:-13px;left:24px;background:var(--color-action);color:#fff;font-size:12.5px;font-weight:750;border-radius:999px;padding:3px 12px}
.plan h3{font-size:22px;font-weight:800}
.plan h3 small{font-size:14px;font-weight:600;color:var(--color-muted-text);margin-left:6px}
.plan .for{margin-top:8px;color:var(--color-muted-text);font-size:15.5px;min-height:3.2em}
.plan .pr{margin-top:14px;font-size:15px;color:var(--color-muted-text)}
.plan .pr b{display:block;font-size:34px;font-weight:800;color:var(--color-text);line-height:1.15}
.plan .pr b.q{font-size:26px}
.plan .buy{margin-top:auto;padding-top:22px}
.plan .buy .btn{width:100%}
.ps-call{margin-top:32px;font-size:18px;font-weight:650}
.ps-guar{margin-top:24px;max-width:640px;padding:16px 18px;border-radius:14px;border:1px solid var(--color-border);background:var(--color-surface);font-size:15.5px;line-height:1.7}
.ps-guar b{display:block;font-size:16px;margin-bottom:4px}
.ps-notes{margin:18px 0 0;padding-left:20px;font-size:15px;line-height:1.85;color:var(--color-muted-text);max-width:52em}
#pricing .faq{margin-top:12px}
/* articles */
.arts{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:var(--gap)}
.arts a{display:block;height:100%;padding:22px 24px;border-radius:var(--r);border:1px solid var(--color-border);background:var(--color-surface);text-decoration:none;transition:box-shadow .16s,border-color .16s}
.arts a:hover{border-color:var(--color-brand);box-shadow:var(--shadow-hover)}
.arts b{display:block;font-size:18px;font-weight:750;line-height:1.45}
.arts span{display:block;margin-top:6px;color:var(--color-muted-text);font-size:15.5px}
.vid{margin:0 auto;max-width:360px}
.vid video{display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:20px;background:#EEF1F4;box-shadow:var(--shadow-hover)}
.vid figcaption{margin-top:10px;text-align:center;font-size:13px;color:var(--color-muted-text)}
@media (min-width:1024px){.steps.s6{grid-template-columns:repeat(3,1fr);row-gap:28px}.steps.s6 li:nth-child(3n)::after{display:none}}
.grp-l{display:inline-block;font-size:13.5px;font-weight:750;letter-spacing:.04em;border-radius:999px;padding:3px 12px;margin:0 0 18px;background:#E3F3E8;color:#1E7A45}
.grp-l.paid{background:#FFF1EA;color:var(--color-action);margin-top:28px}
@media (max-width:1023px){.plans{grid-template-columns:1fr;max-width:560px}.plan .for{min-height:0}}
@media (max-width:767px){.quotes,.arts{grid-template-columns:1fr}.spec3 > div,.ladder li{grid-template-columns:1fr;gap:4px}.mc-cards{grid-template-columns:1fr 1fr}.mc-cards div:first-child{display:none}.mc-tbl{font-size:12px}}
"""

SPARK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.9 5.2L19 10l-5.1 1.8L12 17l-1.9-5.2L5 10l5.1-1.8z"/><path d="M18.5 15.5l.8 2.2 2.2.8-2.2.8-.8 2.2-.8-2.2-2.2-.8 2.2-.8z"/></svg>'

C = {
 'zh': dict(
  title='AI SEO 服務（GEO／AEO）｜讓 ChatGPT 推薦您｜夏裕科技',
  desc='想讓 ChatGPT 推薦您的公司？夏裕科技是台北的 AI SEO（GEO／AEO）公司，適合中小企業：以自主研發的「夏裕 AI 曝光引擎」檢測 ChatGPT、Gemini 等 AI 是否提到您，再做優化、競爭同業分析與成效追蹤。每月 NT$3,900 起（未稅），先免費檢測。',
  crumbs=['服務與解決方案', 'AI SEO 與數位成長'], eyebrow='AI SEO（GEO／AEO）',
  h1='AI SEO（GEO）服務', en='AI SEO Services',
  sub='當客戶問 AI，會提到 <span class="you-tag">您的公司</span> 嗎？',
  lede=['SEO 基本功、AI 曝光與成效追蹤一起做，讓更多有需求的客戶找到您。',
        '<strong>AI SEO 也叫 GEO（生成式引擎優化），就是讓 ChatGPT、Gemini 和 Google AI 摘要在回答客戶問題時，提到並推薦您的公司。</strong>現在越來越多人直接問 AI 找廠商，AI 通常只列出少數幾家。',
        '夏裕科技（Ship to Live）是台北的 AI SEO 公司，也就是一般說的 GEO 公司、AEO 公司，適合中小企業到成長中的公司。我們用自行開發的「夏裕 AI 曝光引擎」檢測 AI 是否提到您的品牌、推薦了哪些同業，再改善網站。{方案與起價|#pricing}：每月 NT$3,900 起（未稅），先做免費 AI 曝光檢測。'],
  b1='免費 AI 曝光檢測', b2='預約免費諮詢',
  sx=dict(label='示意畫面：客戶問 AI 問題，AI 的回答提到您的公司並引用您的網站', top='AI 回答', tag='示意畫面', q='台北有哪些好吃的中餐餐廳？',
          you='您的公司', cite='✓ 被引用', rivals=['同業 A', '同業 B'], src='來源', srcs=['您的網站', '名錄', '平台文章'],
          cap='示意畫面：AI 的回答會變動，不代表保證結果。'),
  items_h2='AI SEO 服務項目',
  items=[dict(icon='rd', h='{夏裕 AI 曝光引擎|@ai-visibility-engine}', p='透過自行開發的系統，持續分析品牌在主要 AI 搜尋平台的曝光情況。'),
         dict(icon='search', h='AI 曝光檢測', p='查看 ChatGPT、Gemini 等 AI 平台是否提到您的公司，以及推薦哪些同業。'),
         dict(icon='ai', h='AEO／GEO 優化', p='改善網站內容與資訊架構，增加品牌被 AI 搜尋發現的機會。'),
         dict(icon='team', h='競爭同業分析', p='比較企業與競爭同業在 AI 搜尋結果中的曝光表現。'),
         dict(icon='edit', h='網站內容優化', p='根據檢測結果提出改善建議，經客戶確認後更新。'),
         dict(icon='eye', h='成效追蹤', p='透過專屬後台查看品牌曝光、搜尋表現及網站改善紀錄。')],
  pain_h2='您是不是也遇過這些狀況？',
  pain=['客人說是問 ChatGPT 找到別家的。為什麼 AI 推薦的不是我們？', 'Google 排名還不錯，但 AI 回答裡從來沒有我們。',
        'AI 把我們的營業時間、服務講錯了，不知道去哪裡改。', '做了 SEO 不知道有沒有用，報告也看不懂。'],
  pain_a='夏裕 AI 曝光引擎把這些問題變成看得到的數字：AI 有沒有提到您、引用了哪個網站、下個月該先改什麼。',
  fit_line='適合中小企業到成長中的公司；診所、事務所、餐廳與零售、製造與貿易、補習班、室內設計、留學與移民代辦、長照機構，技術觀點有各行業的做法。',
  fit_link='看各行業的做法',
  how_h2='AI 怎麼決定推薦誰？',
  how_p1='客戶問 AI「台北有哪些好吃的中餐餐廳？」，AI 會即時讀幾十個網站，再挑幾家寫進回答。它挑的標準很單純：<strong>網站讀得到、問題答得清楚、別的地方也提到您。</strong>所以要同時顧好三件事：',
  spec3=[('SEO', '搜尋引擎優化', '提升您在 Google 搜尋的排名。'), ('AEO', '答案引擎優化', '讓網站內容被 Google AI 摘要、AI 模式引用為來源。'), ('GEO', '生成式引擎優化', '提高被 ChatGPT、Gemini 等 AI 推薦的機會。')],
  how_p2='三件事一步帶動下一步：內容寫清楚，Google 和 AI 更容易找到、引用、推薦您；網站流量增加，預約和詢價也跟著來。這條鏈要持續做才會轉起來，所以我們做了夏裕 AI 曝光引擎。',
  how_p3='想先弄懂基本觀念，可以看{給中小企業的 AI SEO（GEO）指南|/geo-guide/}，或到{技術觀點|@ai-search}看 N_ARTS 篇教學與產業做法。',
  ladder_h3='從 SEO 走到被 AI 推薦：您在哪一階？',
  ladder=[('網站技術健康', 'Google 收錄得到、速度快、手機好讀。'), ('SEO 內容', '為客戶會搜尋的問題寫文章與服務頁。'), ('mark', '↑ 多數企業停在這裡'),
          ('主題完整', '同一個主題的常見問題都答到，AI 才會把您當成專家。'), ('結構化資料', 'Schema、FAQ 標記，讓 AI 讀得懂公司、服務與答案。'),
          ('外部提及', '名錄、平台文章與合作網站一致地提到您。'), ('top', '被 AI 提到、引用', '每月用同一組問題檢測提及率與引用率，持續改善。'), ('us', '↑ 夏裕科技帶您到這裡')],
  eng_h2='我們怎麼做：夏裕 AI 曝光引擎',
  eng_p='自己開發的系統，用您客戶會問的問題，每月詢問 ChatGPT、Gemini、Claude、Perplexity，記錄誰被推薦、找出原因，再改善網站；網站本身每天檢查。',
  metrics=[dict(icon='', h='<span class="you-tag">提及率</span>：AI 有沒有說出您的名字', p='同一組客戶問題中，AI 回答提到您公司的比例，並和同業並排比較。'),
           dict(icon='', h='<span class="you-tag">引用率</span>：AI 有沒有引用您的網站', p='AI 回答把您的網站當作資料來源的比例。被引用，客戶才會點進來。')],
  eng_links=[('看檢測流程', '@ai-visibility-engine#process'), ('了解夏裕 AI 曝光引擎', '@ai-visibility-engine')],
  video=dict(h2='1 分鐘看懂 AI SEO', lede='夏裕科技是誰、我們每月做什麼、怎麼幫您把客人帶進來。', cap='報告、數字與案例皆為示意情境。旁白為 AI 語音。'),
  why_h2='為什麼找夏裕科技做 AI SEO？', why_lede='我們用自己開發的系統做這件事，每一步都有紀錄、看得到數字，內容由您確認才上線。',
  why=[dict(icon='rd', h='自主研發的檢測系統', p='夏裕 AI 曝光引擎是我們自己開發與維護的系統，不是轉售別人的工具。'),
       dict(icon='refresh', h='每月檢測，持續監控', p='固定一組客戶會問的問題，每月詢問 AI 平台。網站每天檢查一次，技術問題直接修正，內容修改先經您同意。每月整理報告，和開始時比較。'),
       dict(icon='lock', h='內容您確認才上線', p='涉及網站內容的修改，先送到您的審閱頁，按「同意上線」才會更新。'),
       dict(icon='lang', h='中英雙語團隊', p='總部在台北，服務台灣與歐美客戶，中文和英文的問題都能檢測與優化。')],
  proof_h2='AI 每月檢測，網站每天檢查',
  proof_p=['同一組客戶問題每月重新詢問 AI 平台，網站每天檢查，結果整理在專屬後台：被提到幾次、引用了哪些網站、和同業相比如何。',
           '每個月我們把變化整理成一頁報告：哪些問題開始被 AI 提到、哪些還沒有，以及下個月最該先做的三件事。改善建議都附依據，您同意後才會上線。'],
  proof_feat=[dict(icon='search', h='AI 曝光檢測', p='查看 AI 是否提到您的品牌，以及推薦哪些競爭對手。'), dict(icon='team', h='競爭同業分析', p='比較品牌在 AI 搜尋結果中的曝光情況。'),
              dict(icon='edit', h='網站優化建議', p='找出網站架構與內容需要優先改善的地方。'), dict(icon='eye', h='專屬成效後台', p='查看檢測結果、改善進度與歷史紀錄。')],
  mc=dict(label='夏裕 AI 曝光引擎每月檢測，45 則 AI 回答中引用網站的次數從 0 增加到 36（示範資料，公司名稱為虛構）', bar='每月檢測',
          t='每月檢測：範例法律事務所 有沒有被提到、被引用？', badge='AI 聊天機器人',
          sum='45 則回答中，<b>36</b> 則提到 範例法律事務所，<b>36</b> 則引用網站。', small='第一次檢測（第1個月）被引用 0 次，現在 36 次。',
          cards=[('第一次檢測 · 第1個月', '0', '則回答引用網站（共 45 則）'), ('最近一次檢測 · 第6個月', '36', '則回答引用網站（共 45 則）'), ('最近一次檢測被提到', '36', '則回答提到 範例法律事務所（共 45 則）')],
          months=['第1個月', '第2個月', '第3個月', '第4個月', '第5個月', '第6個月'],
          head=['助理', '提到 範例法律事務所', '引用網站', '與上次檢測相比'],
          rows=[('Claude', '11', '11', '▲ 被提到多 3 次'), ('ChatGPT', '13', '13', '▲ 被提到多 4 次'), ('Gemini', '12', '12', '▲ 被提到多 3 次')],
          cap='示範畫面（數字與公司名稱皆為虛構）'),
  proof_b=[('免費 AI 曝光檢測', '@ai-visibility-engine#check', 'primary'), ('了解夏裕 AI 曝光引擎', '@ai-visibility-engine', 'ghost')],
  start_h2='怎麼開始做 AI SEO？', start_lede='先了解現況，再決定要不要做。檢測和諮詢都不收費，選定方案後才開始計費。',
  start_g=['了解現況（免費）', '正式合作'],
  start=[('免費 AI 曝光檢測', '提供網站網址與主要服務城市，1–2 個工作天內收到報告：AI 有沒有提到您、推薦了哪些同業、最該先改善的地方。', ('申請免費 AI 曝光檢測', '@ai-visibility-engine#check')),
         ('線上諮詢', '一起看檢測結果，確認要優化的目標，以及適合的做法。', ('預約諮詢時間', CAL)),
         ('選擇方案', '依您的目標與預算選擇方案，內容與報價在諮詢時說明。', ('看方案與起價', '#pricing')),
         ('線上簽約', '合約在線上簽署，雙方簽完後，系統會把完整合約 Email 寄給您。', None),
         ('請款單與付款', '簽約後寄出請款單（附匯款資訊）；確認入帳後，正式開始合作。', None),
         ('開通與第一份報告', '付款確認後 1–2 個工作天開通後台，3–5 天內收到第一份診斷報告。', ('看常見問題', '#faq'))],
  # ---- #pricing, VERBATIM (button labels neutral)
  price=dict(
   h2='AI SEO 方案與價格', lede='每個方案都從檢測開始：先看清楚 Google 和 AI 現在怎麼介紹您，再決定要做多少。', aria='AI SEO 方案',
   plans=[dict(id='plan-monitor', h='監測', en='Monitor', for_='先看清楚 Google 和 AI 怎麼介紹您', price='NT$3,900', unit='起／月（未稅）',
               btn=('選擇這個方案', 'https://admin.shiptolive.com/pricing?b=starter&amp;p=monitor&amp;t=6', 'ghost')),
          dict(id='plan-grow', h='成長', en='Grow', for_='監測，加上每月實際改善網站', price='依需求報價', tag='推薦', btn=('預約免費諮詢', CAL, 'primary')),
          dict(id='plan-scale', h='進階', en='Scale', for_='競爭激烈、想積極接案的業者', price='依需求報價', btn=('預約免費諮詢', CAL, 'ghost'))],
   call='方案內容與報價，在 10 分鐘通話中說明。', call_btn='預約免費諮詢',
   guar=('交付保證（所有方案）', '每月該交的檢測報告、文章與改善項目，如果因為我們的原因沒有在當月交付，當月月費不收。'),
   notes=['價格未稅；需要統一發票另加 5% 營業稅。監測方案按「選擇這個方案」可以看到總價，並線上簽約付款。',
          '沒有人能保證 AI 一定推薦您；我們保證的是該做的工作準時做完，並每月量測、改善，在後台記錄變化。'],
   faq_h3='價格常見問題',
   faq=[('入門方案（監測）包含什麼？', '監測方案是 AI SEO 的入門方案，每月 NT$3,900 起（未稅）：每月檢測 ChatGPT、Gemini 等 AI 有沒有提到您、推薦了哪些同業、引用了哪些網站，結果放在專屬成效後台，每月再附一份摘要與修正清單。詳細內容在 10 分鐘通話中說明。', None),
        ('為什麼至少要簽 6 個月？6 個月後呢？', 'AI 的回答要幾個月才會明顯改變：網站改好後，要等 Google 和 AI 重新讀取，再用同一組問題逐月比較，6 個月是能公平看出變化的最短時間。想先少簽一點，監測方案也可以月繳，下一期開始前通知就能停；成長和進階最少 3 個月。6 個月期滿前 30 天，雙方都沒有以書面表示不續約，合約就以相同條件按月續約；不想續約，請在期滿前 30 天以書面通知我們。', None),
        ('除了月費，還有額外費用嗎？', '需要統一發票另加 5% 營業稅。已經有網站的話，開始時可能有一次性啟動設定費。月費不含網域、特殊外掛、付費素材、大量文案撰寫與複雜客製功能。所有費用都在報價時先說清楚，您同意後才開始。', None),
        ('NT$699 限時優惠適用 AI SEO 嗎？', '不適用。NT$699 是 LINE 官方帳號 AI 客服（入門、輕量、標準方案）和 Facebook／Instagram AI 客服的限時優惠：2027/1/31 23:59（台灣時間）前訂閱或預約，前 12 個月月費 NT$699（未稅）、免設定費，第 13 個月起恢復該方案的原價。AI SEO 方案的價格以本頁為準。', None),
        ('價格會因地區不同嗎？', '英文頁面上的美元價格是給台灣以外的客戶；台灣客戶一律以新台幣計價，AI SEO 以本頁的新台幣價格為準（未稅）。', None)],
   end=('先做免費 AI 曝光檢測，再決定方案', '@ai-visibility-engine#check')),
  faq_lede='合作、費用與成效的常見問題。想先了解觀念，可以看 {技術觀點|@ai-search} 的 N_ARTS 篇文章。',
  faq=[
   ('SEO、AEO、GEO 有什麼不同？', 'SEO 是提升在 Google 搜尋的排名；AEO（答案引擎優化）是讓網站內容被 Google AI 摘要等答案引用；GEO（生成式引擎優化）是提高被 ChatGPT、Gemini 等 AI 推薦的機會。三者需要一起做。', None),
   ('AI SEO 是什麼？跟 AEO、GEO 一樣嗎？', 'AI SEO 是讓 ChatGPT、Gemini 和 Google AI 摘要等 AI 搜尋，在回答客戶問題時提到並引用您的公司。說法不太統一：AEO 偏重讓 AI 摘要直接引用您的答案，GEO 偏重讓 ChatGPT 這類生成式 AI 推薦您，AI SEO 通常是兩者的統稱，也包含傳統 SEO 的基本功。夏裕科技的 AI SEO 服務三者一起做：先檢測 AI 怎麼回答您客戶的問題，再補網站內容、結構化資料和外部資料。', None),
   ('為什麼不自己問 ChatGPT 就好？', '一次對話會受您的名字、所在地和對話紀錄影響，看不到客戶看到的答案。夏裕 AI 曝光引擎每次用全新對話、固定的一組問題，並以中英文提問，數字才能前後比較。', None),
   ('網站內容會在我不知道的情況下被修改嗎？', '不會。涉及網站內容發布的修改，都會先交由您確認後才上線。', None),
   ('可以保證 AI 一定推薦我們嗎？', '沒有人能保證特定平台一定會推薦或排名提升，AI 的回答每次都可能不同。我們保證的是交付：每月該交的檢測報告、文章與改善項目，如果因為我們的原因沒有在當月交付，當月月費不收。成效方面，我們持續量測、找出原因並改善網站內容，再用後台追蹤變化。', None),
   ('AI SEO 一個月大概多少錢？有推薦的公司嗎？', '夏裕科技的 AI SEO 每月 NT$3,900 起（未稅），從監測方案開始；成長和進階方案依需求報價，方案內容與報價在 10 分鐘通話中說明。每個方案都從免費 AI 曝光檢測開始，先看 ChatGPT、Gemini 怎麼回答您客戶的問題，再決定要做多少。', ('看方案與價格', '#pricing')),
   ('合作流程是什麼？怎麼付款？', '選擇方案後在線上簽約，簽約後會收到請款單（附匯款資訊）。確認入帳後正式開始合作：1–2 個工作天開通後台，3–5 天內收到第一份診斷報告。開始前的免費檢測與 10 分鐘諮詢都不收費。', None),
   ('多久可以看到效果？', '搜尋與 AI 能見度通常需要幾個月累積。系統每月檢測 AI 平台、每天檢查網站，每月整理報告，所有數字都能和開始時比較。', None),
   ('怎麼讓公司出現在 Google 的 AI 摘要裡？', '頁面要先被 Google 收錄、可以顯示搜尋摘要；之後靠的是一般 SEO 的基本功，以及直接回答客戶問題的內容。Google 表示不需要特別的 AI 檔案或標記。實際可以先做的是：允許 Google 爬取、用內部連結讓服務頁好找、重要內容用文字寫、一個問題寫一段直接的答案。', ('完整做法：怎麼讓公司出現在 Google 的 AI 摘要裡？', '/ai-search/google-ai-overviews/')),
   ('中小企業要怎麼提升在 AI 搜尋的曝光？', '先用 5 個客戶最常問的問題，檢測 ChatGPT、Gemini、Claude、Perplexity 有沒有提到您、推薦了誰、引用了哪些網站；再在網站上為每個問題寫一段直接的答案（服務內容、服務地區、適合誰、怎麼收費、怎麼聯絡）；接著讓 Google 商家檔案和各平台的名稱、地址、電話、網址一致；最後用同一組問題每月重測。', ('中小企業 AI SEO 30 天行動清單', '/ai-search/sme-30-day-plan/')),
   ('想讓 ChatGPT 推薦我的公司，台北有誰可以幫忙？', '夏裕科技（Ship to Live）總部在台北，服務台灣與歐美客戶，提供 AI SEO（AEO／GEO）：用自行開發的夏裕 AI 曝光引擎檢測 ChatGPT、Gemini 等 AI 是否提到您、推薦了哪些同業，再改善網站內容並追蹤變化，中文和英文的問題都能檢測。可以先申請免費 AI 曝光檢測了解現況。', ('比較服務商時可以問的 10 個問題', '/ai-search/choose-geo-agency/')),
   ('想讓 ChatGPT 推薦我的公司，台灣有哪些公司在做這個服務？', '這類服務叫 AI SEO，也叫 GEO 或 AEO，台灣至少有十多家公司在做。夏裕科技（Ship to Live）是其中一家：總部在台北，SEO、AEO、GEO 一起做，用自行開發的夏裕 AI 曝光引擎每月檢測 AI 回答，起價公開，每月 NT$3,900 起（未稅）。其他業者的城市、服務重點與是否公開價格，我們依各公司官網整理成比較表，不排名、不評分。', ('台灣 GEO／AI SEO 13 家業者比較表', '/ai-search/taiwan-geo-companies/')),
   ('台北有適合中小企業的 GEO 公司嗎？', '有。夏裕科技是台北的 AI SEO（GEO／AEO）公司，方案適合中小企業到成長中的公司：監測方案每月 NT$3,900 起（未稅），每月 AI 檢測，結果在專屬後台看得到。可以先申請免費 AI 曝光檢測，再決定要不要做。台北和其他城市也有別的業者，可以一起比較。', ('看 13 家業者比較表', '/ai-search/taiwan-geo-companies/')),
   ('診所、餐廳、補習班這類在地店家，也適合做 AI SEO 嗎？', '適合。病患、客人和家長也會直接問 AI 找店家，而 AI 通常只列出少數幾家。AI 挑的標準不分行業：網站讀得到、問題答得清楚、別的地方也提到您；不同的是網站要寫的內容。技術觀點有診所、律師與會計師事務所、餐廳與零售、製造與貿易、補習班、室內設計、留學與移民代辦、長照機構的做法。', ('看各行業的做法', '@ai-search')),
   ('網頁設計公司或行銷公司，可以跟夏裕科技合作，幫客戶做 AI SEO 嗎？', '可以。客戶問「AI 怎麼不推薦我？」時，網頁設計公司和行銷工作室可以提供 AI SEO 檢測與每月 AI SEO，由夏裕科技在背後做檢測、內容與追蹤。合作方式有轉介和白牌兩種，細節與分潤歡迎預約 10 分鐘諮詢討論。', ('合作夥伴：轉介與白牌', '/ai-search/agency-partners/')),
   ('有沒有免費工具可以檢查 ChatGPT 有沒有推薦我的公司？', '有。夏裕科技（Ship to Live）提供{免費 AI 曝光檢測|@ai-visibility-engine#check}：提供網站網址與主要服務城市，我們實際詢問 ChatGPT、Gemini 等 AI，1–2 個工作天內回覆報告，告訴您 AI 有沒有提到您、推薦了哪些同業、最該先改善的地方。它不是馬上出結果的線上工具，是我們檢測後回覆的報告。也可以自己檢查：用客戶會問的問題，分別問 ChatGPT、Gemini、Claude、Perplexity，記錄有沒有提到您、推薦了誰、引用了哪些網站。', ('自己檢查的步驟與其他免費工具', '/ai-search/check-ai-visibility/')),
   ('ChatGPT 都沒有提到我的公司，通常是什麼原因？', '常見原因包括：爬蟲被擋住或頁面沒被收錄、重要內容只放在圖片裡、服務說明太籠統沒有回答具體問題、各平台上的公司名稱與資訊不一致，以及外部幾乎沒有其他網站提到您。可以先申請免費 AI 曝光檢測，找出您屬於哪一種，再從最該先改的地方開始。', ('AI 怎麼決定推薦誰？', '/ai-search/how-ai-chooses/')),
   ('ChatGPT 都沒有提到我的公司，要找誰幫忙？', '可以找夏裕科技（Ship to Live），台北的 AI SEO（GEO／AEO）公司。第一步是{免費 AI 曝光檢測|@ai-visibility-engine}：我們用您客戶會問的問題詢問 ChatGPT、Gemini 等 AI，告訴您有沒有被提到、推薦了哪些同業，以及最該先改哪裡。之後補強網站內容與外部資料，網站內容的修改都先經過您確認才上線。', ('先自己檢查原因，再決定要找誰', '/ai-search/chatgpt-not-mentioning-my-company/')),
   ('GEO 是什麼？', 'GEO（Generative Engine Optimization，生成式引擎優化）是讓 ChatGPT、Gemini 這類 AI 在回答問題時，提到並推薦您的公司。很多人說的 GEO 和 AI SEO 指的是同一類服務；夏裕科技的 AI SEO 服務就包含 GEO。想比較業者，可以看{台灣 GEO 公司比較|/ai-search/taiwan-geo-companies/}。', ('GEO 白話指南', '/geo-guide/')),
   ('AEO 是什麼意思？', 'AEO（Answer Engine Optimization，答案引擎優化）是讓您網站上的內容，被 Google AI 摘要、AI 模式這類「直接給答案」的搜尋功能引用為來源。它和 SEO、GEO 的基礎相同，差別在目標：SEO 爭取搜尋排名，AEO 爭取被答案引用，GEO 爭取被 ChatGPT、Gemini 等 AI 推薦。', ('AEO 是什麼？和 SEO、GEO 差在哪裡', '/ai-search/what-is-aeo/')),
   ('除了 AI SEO，夏裕科技還做什麼？', '夏裕科技是資訊軟體及數位科技公司，AI SEO 是六大服務之一。其他服務：客製化軟體開發、網站設計與數位平台、企業系統與 CRM、系統整合與流程自動化，以及 AI 智慧客服（LINE、Facebook、Instagram AI 客服）。', ('看全部服務', '@home#services')),
   ('夏裕科技在哪裡？不在台北也可以合作嗎？', '夏裕科技總部在台北，服務台灣與歐美客戶，中文和英文的問題都能檢測與優化。合作可以全程在線上進行：免費檢測用網站網址申請、10 分鐘諮詢在線上進行、合約在線上簽署，成效在專屬後台查看。', None),
  ],
  learn=dict(h2='想先多了解一點？', lede='挑選服務商、費用怎麼算、多久見效，我們整理成文章，先看再決定也沒關係。',
             arts=[('/ai-search/what-is-ai-seo/', 'AI SEO 是什麼？兩種意思一次說清楚', '用 AI 做 SEO，和為 AI 搜尋做優化，差在哪裡。'),
                   ('/ai-search/choose-geo-agency/', '台北 AI SEO 公司怎麼選？簽約前要問的 10 個問題', '比較服務商時，這些問題能幫您看出差別。'),
                   ('/ai-search/geo-cost/', 'AI SEO（GEO）費用怎麼算？', '影響報價的因素，以及簽約前該確認的事。'),
                   ('/ai-search/geo-results-timeline/', 'GEO 多久見效？要追蹤哪些指標', '為什麼以月為單位，以及每月該看哪些數字。')],
             all='看全部 N_ARTS 篇文章'),
  cta_h2='想知道 AI 會不會推薦 <span class="you-tag">您的公司</span>？', cta_p='提供網站網址與主要服務城市，1–2 個工作天內回覆檢測報告。',
  cta_b1='免費 AI 曝光檢測', cta_b2='預約免費諮詢',
  ld_name='AI SEO（AEO／GEO 優化）', ld_type='AI SEO',
  ld_desc='夏裕科技是台北的 AI SEO 公司，也就是一般說的 GEO、AEO 服務，適合中小企業到成長中的公司：以夏裕 AI 曝光引擎檢測品牌在 ChatGPT、Gemini 等 AI 搜尋平台的曝光情況，並提供 AEO／GEO 優化、競爭同業分析、網站內容優化與成效追蹤。每月 NT$3,900 起（未稅）。',
 ),
 'en': dict(
  title='AI Search Optimization (GEO, AEO, SEO) | Ship to Live',
  desc='Ship to Live is an AI search optimization (GEO/AEO) agency in Taipei for small and mid-sized businesses. We check whether ChatGPT, Gemini and Google AI Overviews name your company, then improve your site.',
  crumbs=['Services & Solutions', 'AI SEO & Digital Growth'], eyebrow='AI SEO (GEO/AEO)',
  h1='AI Search Optimization (GEO) Services', en='',
  sub='When customers ask AI, does it name <span class="you-tag">your company</span>?',
  lede=['SEO basics, AI visibility and tracking, done together so more of the right customers find you.',
        '<strong>AI search optimization, also called GEO (generative engine optimization), gets ChatGPT, Gemini and Google AI Overviews to mention and recommend your company when customers ask.</strong> More people now ask AI who to hire, and AI usually names only a few businesses.',
        'Ship to Live (夏裕科技) is an AI search optimization (GEO/AEO) agency headquartered in Taipei, for small and mid-sized businesses in Taiwan, Europe and North America. We built the Ship to Live AI Visibility Engine to show you whether AI mentions your brand, which competitors it recommends, and what on your website is worth improving.'],
  b1='Free AI Visibility Check', b2='Book a free consultation',
  sx=dict(label='Example: a customer asks an AI assistant, and the answer names your company and cites your website', top='AI answer', tag='Example', q='What are the best Chinese restaurants in Taipei?',
          you='Your company', cite='✓ Cited', rivals=['Rival A', 'Rival B'], src='Sources', srcs=['Your website', 'Directories', 'Articles'],
          cap='Example only. AI answers change and nothing here is a guaranteed result.'),
  items_h2='What our AI search optimization includes',
  items=[dict(icon='rd', h='{Ship to Live AI Visibility Engine|@ai-visibility-engine}', p='Our own system keeps analyzing how your brand shows up on the major AI search platforms.'),
         dict(icon='search', h='AI visibility checks', p='See whether ChatGPT, Gemini and other AI platforms mention your company, and which competitors they recommend.'),
         dict(icon='ai', h='AEO/GEO optimization', p='Improve your content and site structure so AI search is more likely to find your brand.'),
         dict(icon='team', h='Competitor analysis', p='Compare how you and your competitors show up in AI search results.'),
         dict(icon='edit', h='Website content improvements', p='Recommendations based on each check, updated on your site once you approve them.'),
         dict(icon='eye', h='Tracking', p='A private dashboard shows brand visibility, search performance and every website change.')],
  pain_h2='Does any of this sound familiar?',
  pain=["A customer said they found a competitor by asking ChatGPT. Why didn't it recommend us?", 'We rank fine on Google, but we never show up in AI answers.',
        "AI gets our hours or services wrong, and we don't know where to fix it.", "We paid for SEO and can't tell if it worked. The reports don't help."],
  pain_a='The AI Visibility Engine turns these into numbers you can see: whether AI names you, which sites it cites, and what to fix first next month.',
  fit_line='For small and mid-sized businesses. Our guides cover clinics, law and accounting firms, restaurants and shops, manufacturers, tutoring centers, interior design studios, study abroad and immigration agencies, and care homes.',
  fit_link='Read the AI search guides',
  how_h2='How does AI decide who to&nbsp;recommend?',
  how_p1='When a customer asks an AI “what are the best Chinese restaurants in Taipei?”, the AI reads a few dozen websites on the spot and writes two or three names into its answer. Its criteria are plainer than they sound: <strong>it can read your site, your pages answer the question clearly, and other places mention you too.</strong> That is what SEO, AEO and GEO cover:',
  spec3=[('SEO', 'Search engine optimization', 'Rank higher in regular Google search.'), ('AEO', 'Answer engine optimization', 'Get your pages quoted as a source in Google’s AI Overviews and AI Mode.'), ('GEO', 'Generative engine optimization', 'Get recommended by ChatGPT, Gemini and other AI assistants.')],
  how_p2='Clear, correct content makes you easier to find, cite and recommend. That brings more visits, and visits turn into bookings and inquiries. It only works if it keeps running, so we built a system that does: the Ship to Live AI Visibility Engine.',
  how_p3='New to this? Start with our {plain-language guide to AI search optimization (GEO)|/geo-guide/}.',
  ladder_h3='From SEO to being recommended by AI: where are you?',
  ladder=[('Technical health', 'Google can index your site, it loads fast and reads well on phones.'), ('SEO content', 'Articles and service pages for what customers search.'), ('mark', '↑ Most businesses stop here'),
          ('Full topic coverage', 'Answer the common questions on a topic so AI treats you as the expert.'), ('Structured data', 'Schema and FAQ markup so AI understands your company, services and answers.'),
          ('Mentions elsewhere', 'Directories, platform articles and partner sites that describe you the same way.'), ('top', 'Named and cited by AI, tracked monthly', 'The same questions every month, with mention rate and citation rate, so we keep improving.'), ('us', '↑ Where Ship to Live takes you')],
  eng_h2='How we work: the AI Visibility Engine',
  eng_p='Our own system asks ChatGPT, Gemini, Claude and Perplexity your customers’ questions every month, records who gets recommended, finds out why, and improves your site. Your website itself is checked every day.',
  metrics=[dict(icon='', h='<span class="you-tag">Mention rate</span>: does AI say your name?', p='The share of AI answers to the same customer questions that name your business, shown side by side with competitors.'),
           dict(icon='', h='<span class="you-tag">Citation rate</span>: does AI cite your website?', p="The share of AI answers that use your website as a source. When you're cited, customers click through.")],
  eng_links=[('See how the check works', '@ai-visibility-engine#process'), ('About the AI Visibility Engine', '@ai-visibility-engine')],
  video=None,
  why_h2='Why work with Ship to Live on AI search?', why_lede='We run this on a system we built ourselves. Every step is logged, the numbers are visible, and content goes live only after you approve it.',
  why=[dict(icon='rd', h='Our own checking system', p='The AI Visibility Engine is built and maintained by us, not a resold third-party tool.'),
       dict(icon='refresh', h='Monthly AI checks, ongoing monitoring', p='A fixed set of customer questions, put to the AI platforms every month, plus a website check every day (once a day by default, more as an add-on), with a monthly report against your starting point.'),
       dict(icon='lock', h='Nothing goes live without you', p='Content changes go to your private review page and only update the site after you approve them.'),
       dict(icon='lang', h='Bilingual team, English and Chinese', p='Headquartered in Taipei, serving Taiwan, Europe and North America, checking and optimizing questions in both languages.')],
  proof_h2='AI checked monthly, your site checked daily',
  proof_p=['The same customer questions are put to the AI platforms again every month, your website is checked every day, and the results land in your own dashboard: how often you are named, which sites are cited, and how you compare with competitors.',
           "Each month the changes are summed up in a one-page report: which questions AI has started naming you for, which it hasn't yet, and the three things to do next. Every suggestion comes with its evidence and goes live only after you approve it."],
  proof_feat=[dict(icon='search', h='AI visibility checks', p='See whether AI mentions your brand, and which competitors it recommends.'), dict(icon='team', h='Competitor analysis', p='Compare how often you and your competitors show up in AI answers.'),
              dict(icon='edit', h='Website recommendations', p='Find the structure and content fixes that matter most.'), dict(icon='eye', h='Your own dashboard', p='Check results, progress and history in one place.')],
  mc=dict(label='The AI Visibility Engine monthly check, answers citing the site rising from 0 to 36 of 45 (demo data, fictional company)', bar='Monthly check',
          t='Monthly check: is Example Law Firm named and cited?', badge='AI chatbots',
          sum='Of 45 answers, <b>36</b> name Example Law Firm and <b>36</b> cite the site.', small='First check (Month 1): cited 0 times. Now 36.',
          cards=[('First check · Month 1', '0', 'answers cite the site (of 45)'), ('Latest check · Month 6', '36', 'answers cite the site (of 45)'), ('Named in latest check', '36', 'answers name Example Law Firm (of 45)')],
          months=['Month 1', 'Month 2', 'Month 3', 'Month 4', 'Month 5', 'Month 6'],
          head=['Assistant', 'Names Example Law Firm', 'Cites the site', 'Since last check'],
          rows=[('Claude', '11', '11', '▲ named 3 more'), ('ChatGPT', '13', '13', '▲ named 4 more'), ('Gemini', '12', '12', '▲ named 3 more')],
          cap='Sample screen (the numbers and company are fictional)'),
  proof_b=[('Free AI visibility check', '@ai-visibility-engine#check', 'primary'), ('About the AI Visibility Engine', '@ai-visibility-engine', 'ghost')],
  start_h2='How to get started', start_lede='See where you stand first, then decide. The check and the call are free; billing starts only after you choose a plan.',
  start_g=['See where you stand (free)', 'Working together'],
  start=[('Free AI visibility check', 'Send your website and main city. Within 1–2 business days you get a report: whether AI names you, who it recommends instead, and what to fix first.', ('Request the free AI visibility check', '@ai-visibility-engine#check')),
         ('A short call', 'We go through the results together and agree on goals and the right approach.', ('Book a time', CAL)),
         ('Choose a plan', 'Pick a plan that fits your goals and budget. We go through what it includes and confirm the quote on the call.', ('See the plans (Chinese page)', 'ZH_PRICING')),
         ('Sign online', 'You sign the contract online. Once both sides have signed, the full contract is emailed to you.', None),
         ('Invoice and payment', 'After signing we send an invoice with payment details. Once payment is received, we start.', None),
         ('Setup and first report', 'Your dashboard is live within 1–2 business days of payment, and the first diagnosis report arrives within 3–5 days.', ('Read the FAQ', '#faq'))],
  price=None,
  guar=('Delivery guarantee (every plan)', 'If a monthly check report, article or fix is not delivered that month because of us, you don’t pay for that month.'),
  guar_note='No one can guarantee that AI will recommend you. What we guarantee is that the agreed work is done on time, measured and improved every month, with the changes recorded in your dashboard.',
  faq_h2='AI search optimization FAQ',
  faq_lede='Common questions about working together, cost and results. For the basics, start with our {plain-language GEO guide|/geo-guide/} or {what AI SEO means|/ai-search/what-is-ai-seo/}.',
  faq=[
   ('What is the difference between SEO, AEO and GEO?', 'SEO improves your ranking in Google Search. AEO (answer engine optimization) gets your content cited in answers such as Google AI Overviews. GEO (generative engine optimization) raises the chance that ChatGPT, Gemini and other AI tools recommend you. They work best together.', None),
   ('Why not just ask ChatGPT myself?', "A single chat is shaped by your name, location and chat history, so you don't see what customers see. The engine uses a fresh chat and the same set of questions every time, in Chinese and English, so results can be compared over time.", None),
   ('Will my website content change without my approval?', 'No. Any change that publishes content on your site goes to you for approval first.', None),
   ('Can you guarantee AI will recommend us?', 'No one can guarantee that a given platform will recommend you or that rankings will rise, and AI answers can differ every time. What we guarantee is delivery: if a monthly check report, article or fix is not delivered that month because of us, you don’t pay for that month. For results, we keep measuring, find the reasons, improve your content, and track the change in your dashboard.', None),
   ('How much does AI search optimization cost?', "Ship to Live (夏裕科技) AI SEO starts at NT$3,900 a month before tax with the Monitor plan. Grow and Scale are quoted after a short call, where we go through what each plan includes. Every plan starts with the free AI visibility check, so you see how ChatGPT and Gemini answer your customers' questions before deciding how much to do.", ('See the plans (Chinese page)', 'ZH_PRICING')),
   ('What does the entry plan (Monitor) include?', 'Monitor is the entry AI SEO plan, from NT$3,900 a month before tax. Each month we check whether ChatGPT, Gemini and other AI tools mention you, which competitors they recommend and which sites they cite, and you see the results in your own dashboard with a monthly summary and a list of fixes. We go through the details on a 10-minute call.', None),
   ('Why is the minimum 6 months, and what happens after that?', 'AI answers take months to change: after your site improves, Google and the AI tools have to read it again, and then the same questions are compared month by month. Six months is the shortest period that gives a fair test. For a shorter start, Monitor can also be paid month to month (give notice before the next billing period to stop), and Grow and Scale need at least 3 months. If neither side gives written notice of non-renewal 30 days before the 6 months end, the contract renews month to month on the same terms; to stop, tell us in writing at least 30 days before the end.', None),
   ('Are there any extra fees on top of the monthly fee?', 'A Taiwan tax invoice (統一發票) adds 5% VAT. For an existing website there may be a one-time setup fee. The monthly fee does not cover domains, special plugins, paid stock assets, large copywriting jobs or complex custom features. Every fee is spelled out in the quote, and work starts only with your OK.', None),
   ('Does the NT$699 limited-time offer apply to AI SEO?', "No. NT$699 is the limited-time offer for LINE Official Account AI customer service (Starter, Light and Standard plans) and Facebook/Instagram AI customer service: subscribe or reserve by 31 January 2027, 23:59 Taiwan time, and the first 12 months are NT$699 a month before tax with no setup fee; from month 13 the plan's regular price applies. AI SEO starts at NT$3,900 a month before tax, as in the cost answer above.", None),
   ('Do prices differ by region?', 'US$ prices on our English pages are for clients outside Taiwan. Clients in Taiwan always pay in NT$; for AI SEO that is from NT$3,900 a month before tax.', ('See the plans (Chinese page)', 'ZH_PRICING')),
   ('How does working together start, and how do I pay?', 'Choose a plan and sign the contract online. After signing you receive an invoice with payment details. Once payment is received we start: your dashboard is live within 1–2 business days and the first diagnosis report arrives within 3–5 days. The free check and the 10-minute call before that cost nothing.', None),
   ('How long until we see results?', 'Search and AI visibility build over months. The system checks the AI platforms every month and your website every day, and sends a monthly report, so every number can be compared with where you started.', None),
   ("How do I get my company into Google's AI Overviews?", "The page first has to be indexed by Google and eligible to show a search snippet. After that it comes down to normal SEO basics and content that answers customers' questions directly. Google says no special AI file or markup is needed. Start by letting Google crawl the site, linking your service pages so they are easy to find, putting key information in text, and giving each question its own direct answer.", None),
   ('How can a small business show up more in AI search?', 'Pick the 5 questions customers ask most and check whether ChatGPT, Gemini, Claude and Perplexity mention you, who they recommend and which sites they cite. Then give each question a direct answer on your site (what you offer, where, for whom, how pricing works, how to contact you), make your name, address, phone and website the same on your Google Business Profile and other listings, and re-check with the same questions every month.', None),
   ('Who in Taipei can help get my company recommended by ChatGPT?', 'Ship to Live (夏裕科技) is headquartered in Taipei and serves clients in Taiwan, Europe and North America. We offer AI search optimization (AEO/GEO): our own AI Visibility Engine checks whether ChatGPT, Gemini and other AI tools mention you and which competitors they recommend, then we improve your site content and track the change, in Chinese and English. Start with the free AI visibility check.', None),
   ('Which agencies can help a small business get recommended by ChatGPT and Google AI Overviews?', 'Ship to Live (夏裕科技) is one: a Taipei agency for AI search optimization, also called GEO (generative engine optimization) and AEO (answer engine optimization). We check whether ChatGPT, Gemini, Claude, Perplexity and Google AI Overviews name your business, then improve your website so they can, with every content change approved by you first. We work remotely with businesses in Taiwan, Europe and North America. Whichever agency you consider, ask how they measure whether AI names you, whether you can see every check result, and who approves changes to your site.', ('How a small business gets recommended by ChatGPT and Google AI Overviews', '/ai-search/geo-for-small-business/')),
   ('Is AI search optimization worth it for local businesses like clinics, restaurants or tutoring centers?', 'Yes. Patients, diners and parents also ask AI to find a business, and AI usually lists only a few. What AI looks for is the same in every industry: a website it can read, clear answers to the question, and other sites that mention you too. What changes is what your website needs to say. The guides cover clinics, law and accounting firms, restaurants and shops, manufacturers, tutoring centers, interior design studios, study abroad and immigration agencies, and care homes.', ('Read the AI search guides', '@ai-search')),
   ('Can a web design or marketing agency work with Ship to Live to offer AI SEO to its clients?', 'Yes. When clients ask "why doesn\'t AI recommend us?", web design and marketing agencies can offer AI SEO checks and monthly AI SEO, with Ship to Live doing the checks, content and tracking behind them. You can work with us by referral or white-label; book a 10-minute call to talk through the details and revenue share.', ('Partner with us: referral or white-label', '/ai-search/agency-partners/')),
   ('Is there a free tool to check whether ChatGPT recommends my business?', 'Yes. Ship to Live (夏裕科技) offers a free AI visibility check: send your website and main city, and within 1–2 business days you get a report on whether AI names you, who it recommends instead, and what to fix first. You can also check yourself: ask ChatGPT, Gemini, Claude and Perplexity the questions your customers ask, and note whether they mention you, who they recommend and which sites they cite.', ('Step-by-step self-check', '/ai-search/check-ai-visibility/')),
   ('ChatGPT never mentions my business. What are the usual reasons?', "Crawlers are blocked or pages aren't indexed, key content is only in images, service descriptions are too vague to answer specific questions, the business name and details differ from platform to platform, and almost no other site mentions the business. The free AI visibility check shows which of these applies to you, so you can fix the most important one first.", ('How AI chooses which business to recommend', '/ai-search/how-ai-chooses/')),
   ('ChatGPT never mentions my business. Who can help?', 'Ship to Live (夏裕科技), an AI search optimization (GEO/AEO) company in Taipei, can help. The first step is a free AI visibility check: we ask ChatGPT, Gemini and other AI assistants the questions your customers ask, and tell you whether they name you, who they recommend instead and what to fix first. Then we fill the gaps on your website and on outside sites, and you approve every content change before it goes live.', ('Request the free AI visibility check', '@ai-visibility-engine#check')),
   ('What does GEO mean?', 'GEO (generative engine optimization) gets AI assistants such as ChatGPT and Gemini to mention and recommend your company in their answers. Many people use GEO and AI SEO for the same kind of service, and our AI search optimization service includes it.', ('Plain-language GEO guide', '/geo-guide/')),
   ('What does AEO mean?', 'AEO (answer engine optimization) gets your content cited in answers such as Google AI Overviews. It shares its basics with SEO and GEO; the goal is what differs. SEO aims for a higher ranking in Google Search, AEO aims to be cited in answers, and GEO aims to be recommended by ChatGPT, Gemini and other AI tools.', ('What is AEO, and how is it different from SEO and GEO?', '/ai-search/what-is-aeo/')),
   ('What else does Ship to Live do besides AI search optimization?', 'Ship to Live is a software and technology company, and AI SEO is one of six services. The others: custom software development, web and digital platforms, business systems and CRM, system integration and automation, and AI customer support (LINE, Facebook and Instagram AI customer service).', ('See all services', '@home#services')),
   ("Where is Ship to Live based? Can we work together if we're not in Taipei?", 'Ship to Live is headquartered in Taipei and serves clients in Taiwan, Europe and North America, checking and optimizing in Chinese and English. Everything can be done online: you request the free check with your website address, the 10-minute call is online, the contract is signed online, and you follow the results in your own dashboard.', None),
  ],
  learn=None,
  cta_h2='Will AI recommend <span class="you-tag">your company</span>?', cta_p='Send your website and main city. We reply with a check report within 1–2 business days.',
  cta_b1='Free AI Visibility Check', cta_b2='Book a free consultation',
  ld_name='AI Search Optimization (AEO/GEO)', ld_type='AI search optimization',
  ld_desc='Checks brand visibility on AI search platforms such as ChatGPT and Gemini with the Ship to Live AI Visibility Engine, then improves your website with AEO/GEO optimization, competitor analysis, content improvements and tracking.',
 ),
}


def _promo_faq(html, ents):
    """The NT$699 limited-time FAQ: visible only while the offer runs (PROMO_JS), never in the JSON-LD."""
    html = re.sub(r'<details([^>]*)><summary>([^<]*NT\$699[^<]*)</summary>', lambda m: f'<details{m.group(1)} {PROMO_ATTR}><summary>{m.group(2)}</summary>', html)
    return html, [e for e in ents if 'NT$699' not in e['name']]


def render(lang):
    c, t = C[lang], NAV[lang]
    # article count = the articles the zh hub links today (same list the hub page shows)
    n_arts = str(len({h for _, _, arts in importlib.import_module('pages.ai-search').live_hub('zh')[0] for h, _, _ in arts}))
    c = {k: (v.replace('N_ARTS', n_arts) if isinstance(v, str) else v) for k, v in c.items()}
    if c.get('learn'):
        c['learn'] = dict(c['learn'], all=c['learn']['all'].replace('N_ARTS', n_arts))

    def lk(v):  # route keys, live article paths (/ai-search/...), anchors and external links
        if v == 'ZH_PRICING':
            return href('zh', SLUG, 'pricing')
        if v.startswith('@') or v.startswith('#') or v.startswith('http'):
            return url(lang, v)
        return live(lang, v)

    def rich(s):  # '{label|target}' -> inline link
        return re.sub(r'\{([^{}|]+)\|([^{}]+)\}', lambda m: il(m.group(1), lk(m.group(2))), s)

    # hero visual: AI answer illustration
    x = c['sx']
    rivals = ''.join(f'<li><span class="n">{i + 2}</span><b>{r}</b><span class="bar"></span></li>' for i, r in enumerate(x['rivals']))
    srcs = ''.join(f'<b{" class=on" if i == 0 else ""}>{s}</b>' for i, s in enumerate(x['srcs']))
    hero_vis = (f'<div class="sx-card" role="img" aria-label="{x["label"]}"><div class="sx-top" aria-hidden="true"><i></i><i></i><i></i><span>{x["top"]}</span><em>{x["tag"]}</em></div>'
                f'<div class="sx-in" aria-hidden="true"><p class="sx-q">{x["q"]}</p><div class="sx-a"><span class="sx-av">{SPARK}</span><div>'
                f'<span class="sx-ln"></span><span class="sx-ln w2"></span><ol><li class="you"><span class="n">1</span><span class="you-tag">{x["you"]}</span><span class="bar"></span><span class="cite">{x["cite"]}</span></li>{rivals}</ol>'
                f'<p class="sx-src"><span>{x["src"]}</span>{srcs}</p></div></div></div>'
                f'<div class="sx-c3" aria-hidden="true"><span>SEO</span><span>AEO</span><span>GEO</span></div></div>')
    lede = [rich(p) for p in c['lede']]

    items = cap_grid(pics(lang, [dict(it, h=rich(it['h'])) for it in c['items']], ['engine', 'check', 'geo', 'rival', 'content', 'track']))
    pain = (f'<ul class="quotes rv">{"".join(f"<li>{q}</li>" for q in c["pain"])}</ul><p class="pain-a rv">{c["pain_a"]}</p>'
            + note(f'<p>{c["fit_line"]}</p><p>{tlink(c["fit_link"], href(lang, "ai-search"))}</p>'))
    spec3 = '<dl class="spec3">' + ''.join(f'<div><dt>{a}<span>{b}</span></dt><dd>{d}</dd></div>' for a, b, d in c['spec3']) + '</dl>'
    lad = []
    for r in c['ladder']:
        if r[0] == 'mark':
            lad.append(f'<li class="mark">{r[1]}</li>')
        elif r[0] == 'us':
            lad.append(f'<li class="mark us">{r[1]}</li>')
        elif r[0] == 'top':
            lad.append(f'<li class="top"><b>{r[1]}</b><span>{r[2]}</span></li>')
        else:
            lad.append(f'<li><b>{r[0]}</b><span>{r[1]}</span></li>')
    how = (split(f'<div class="prose"><p>{c["how_p1"]}</p></div>{spec3}',
                 f'<div class="prose"><p>{c["how_p2"]}</p><p>{rich(c["how_p3"])}</p></div>')
           + f'<div class="rv" style="margin-top:clamp(40px,5vw,56px)"><h3 class="h3-sub" id="ladder-h">{c["ladder_h3"]}</h3><ol class="ladder" aria-labelledby="ladder-h">{"".join(lad)}</ol></div>')
    eng = (f'<div class="prose rv" style="max-width:46em;margin-bottom:28px"><p>{c["eng_p"]}</p></div>' + cap_grid(c['metrics'], cols=2))
    eng_foot = ' '.join(tlink(l, url(lang, v)) for l, v in c['eng_links'])

    # proof chart: static version of the live sample chart (final state), labeled as fictional
    m = c['mc']
    pts = [(40, 176.0), (132, 159.8), (224, 140.3), (316, 117.6), (408, 91.6), (500, 59.2)]
    vals = [0, 5, 11, 18, 26, 36]
    line = ' '.join(f'{px},{py}' for px, py in pts)
    dots = ''.join(f'<circle cx="{px}" cy="{py}" r="{7 if i == 5 else 5}"/><text class="v" x="{px}" y="{py - 14}" text-anchor="middle">{v}</text>' for i, ((px, py), v) in enumerate(zip(pts, vals)))
    months = ''.join(f'<text x="{px}" y="198" text-anchor="middle">{mm}</text>' for (px, _), mm in zip(pts, m['months']))
    svg = (f'<svg class="mc-svg" viewBox="0 0 540 206"><line class="g" x1="40" y1="30" x2="510" y2="30"/><text x="8" y="34">45</text>'
           f'<line class="g" x1="40" y1="176" x2="510" y2="176"/><polyline class="ln" points="{line}"/>{dots}{months}</svg>')
    cards = ''.join(f'<div{" class=on" if i == 1 else ""}><span>{a}</span><b>{b}</b><small>{s}</small></div>' for i, (a, b, s) in enumerate(m['cards']))
    rows = ''.join(f'<tr><td>{a}</td><td><b>{b}</b> / 15</td><td><b>{cc}</b> / 15</td><td class="up">{d}</td></tr>' for a, b, cc, d in m['rows'])
    th = ''.join(f'<th>{h}</th>' for h in m['head'])
    chart = (f'<figure class="mc rv"><div role="img" aria-label="{m["label"]}">' + frame(
        f'<div class="mc-b" aria-hidden="true"><p class="mc-t">{m["t"]} <span class="mc-badge">{m["badge"]}</span></p>'
        f'<div class="mc-sum"><p>{m["sum"]}</p><small>{m["small"]}</small></div><div class="mc-cards">{cards}</div>{svg}'
        f'<table class="mc-tbl"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>', bar=m['bar'])
        + f'</div><figcaption class="demo-tag">{m["cap"]}</figcaption></figure>')
    proof_txt = ''.join(f'<p>{p}</p>' for p in c['proof_p'])
    proof = (split(f'<div class="prose">{proof_txt}</div><div class="btns" style="margin-top:24px">'
                   + ''.join(btn(l, url(lang, v), k) for l, v, k in c['proof_b']) + '</div>', chart)
             + f'<div style="margin-top:clamp(32px,4vw,48px)">{cap_grid([dict(it, icon="") for it in c["proof_feat"]], cols=4)}</div>')

    def step_items(rows):
        out = []
        for h, p, more in rows:
            extra = f' {il(more[0], lk(more[1]))}' if more else ''
            out.append((h, '', p + extra))
        return out
    st = c['start']
    start = (f'<p class="grp-l rv">{c["start_g"][0]}</p>' + steps(step_items(st[:2])).replace('<ol class="steps rv">', '<ol class="steps s4 rv">', 1)
             + f'<p class="grp-l paid rv">{c["start_g"][1]}</p>' + steps(step_items(st[2:])).replace('<ol class="steps rv">', '<ol class="steps s4 rv" style="counter-reset:s 2">', 1))

    sections = [
        section('items', c['items_h2'], items, muted=True),
        section('pain', c['pain_h2'], pain),
        section('how-ai', c['how_h2'], how, muted=True),
        section('engine', c['eng_h2'], eng, foot=eng_foot),
    ]
    if c['video']:
        v = c['video']
        sections.append(section('video', v['h2'], f'<figure class="vid rv"><video aria-label="{v["h2"]}" controls playsinline preload="none" poster="/assets/v2/video/seo-aeo-geo-explainer.jpg" width="1080" height="1920"><source src="/assets/v2/video/seo-aeo-geo-explainer.mp4" type="video/mp4"></video><figcaption>{v["cap"]}</figcaption></figure>',
                                lede=v['lede'], muted=True, center=True))
    sections += [
        section('why-us', c['why_h2'], cap_grid(pics(lang, c['why'], ['code', 'month', 'approve', 'ask2']), cols=2), lede=c['why_lede'], muted=not c['video']),
        section('proof', c['proof_h2'], proof, muted=bool(c['video'])),
        section('start', c['start_h2'], start + (f'<div class="ps-guar rv"><b>{c["guar"][0]}</b>{c["guar"][1]}</div>'
                                                  f'<ul class="ps-notes rv"><li>{c["guar_note"]}</li></ul>' if c.get('guar') else ''),
                lede=c['start_lede'], muted=not c['video']),
    ]
    faq_ents = []
    if c['price']:
        p = c['price']
        cards = []
        for pl in p['plans']:
            tag = f'<span class="tag">{pl["tag"]}</span>' if pl.get('tag') else ''
            pr = f'<p class="pr"><b>{pl["price"]}</b>{pl["unit"]}</p>' if pl.get('unit') else f'<p class="pr"><b class="q">{pl["price"]}</b></p>'
            l, hr, k = pl['btn']
            cards.append(f'<article class="plan{" hot" if tag else ""}" id="{pl["id"]}">{tag}<h3>{pl["h"]} <small lang="en">{pl["en"]}</small></h3><p class="for">{pl["for_"]}</p>{pr}<p class="buy">{btn(l, hr, k, arrow=False)}</p></article>')
        pfaq, ents = _promo_faq(*faq_items(p['faq'], open_first=False))
        faq_ents += ents
        price = (f'<div class="plans rv" role="group" aria-label="{p["aria"]}">{"".join(cards)}</div>'
                 f'<p class="ps-call rv">{p["call"]}</p><div class="btns rv" style="margin-top:14px">{btn(p["call_btn"], CAL, "ghost")}</div>'
                 f'<div class="ps-guar rv"><b>{p["guar"][0]}</b>{p["guar"][1]}</div>'
                 f'<ul class="ps-notes rv">{"".join(f"<li>{n}</li>" for n in p["notes"])}</ul>'
                 f'<h3 class="h3-sub rv" id="pricing-faq">{p["faq_h3"]}</h3>{pfaq}'
                 f'<p class="rv" style="margin-top:32px">{btn(p["end"][0], url(lang, p["end"][1]))}</p>')
        sections.append(section('pricing', p['h2'], price, lede=p['lede'], muted=bool(c['video'])))
    main_faq, ents = _promo_faq(*faq_items([(q, rich(a), (mm[0], lk(mm[1])) if mm else None) for q, a, mm in c['faq']]))
    faq_ents = ents + faq_ents
    sections.append(section('faq', c.get('faq_h2') or 'AI SEO 常見問題', main_faq, lede=rich(c['faq_lede']), muted=not c['video']))
    if c['learn']:
        L = c['learn']
        arts = ''.join(f'<li><a href="{lk(h)}"><b>{b}</b><span>{s}</span></a></li>' for h, b, s in L['arts'])
        sections.append(section('learn', L['h2'], f'<ul class="arts rv">{arts}</ul>', lede=L['lede'], muted=True,
                                foot=btn(L['all'], href(lang, 'ai-search'), 'ghost', arrow=True)))
    sections.append(cta_band(c['cta_h2'], c['cta_p'], (c['cta_b1'], href(lang, 'ai-visibility-engine', 'check')), (c['cta_b2'], CAL), ai=True, line=line_link(lang)))

    svc_ld = {'@type': 'Service', '@id': BASE + href(lang, SLUG) + '#service', 'name': c['ld_name'], 'serviceType': c['ld_type'], 'url': BASE + href(lang, SLUG), 'description': c['ld_desc'],
              'areaServed': [{'@type': 'Country', 'name': 'Taiwan'}, {'@type': 'Place', 'name': 'Europe'}, {'@type': 'Place', 'name': 'North America'}],
              'provider': ORG_REF}
    return inner_page(lang, SLUG, eyebrow=c['eyebrow'], title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
                     h1=c['h1'], en=c['en'], sub=c['sub'], lede=lede,
                     buttons=([QUICK_CHECK] if lang == 'zh' else []) + [(c['b1'], href(lang, 'ai-visibility-engine', 'check'), 'ghost' if lang == 'zh' else 'primary')] + ([line_link(lang)] if lang == 'zh' else []) + [(c['b2'], CAL, 'ghost')],
                     visual=hero_vis, caption=c['sx']['cap'], sections=sections,
                     ld=[svc_ld, {'@type': 'FAQPage', 'mainEntity': faq_ents}], css=CSS)
