"""/new/line-ai/ and /en/new/line-ai/: LINE 官方帳號＋AI 24 小時客服, the full product page in the new design.
/new/ai-solutions/ stays the overview; its LINE card and plan links land here (common.preview maps /line-ai/ to this page).

ALL copy is read at build time from the live page body, scripts/v2/bodies/{zh,en}/line-ai.html, so the preview never
drifts from the live page: prices, setup fees, 未稅, the limited-time NT$699 offer, its countdown and the subscribe buttons.
Nothing here is retyped, except the #dashboard section (DB below), which exists only here. If a pattern stops matching (the live body changed shape), the build stops with the section name.

- Hero, video (zh only: the en live page has none), problem, demo, process, prepare, safety, vs-LINE: text pulled out of
  the live sections and laid out with the new components.
- #pricing: the live markup itself (plan finder, promo banner + countdown, plan cards, notes, add-on), with links moved to
  the preview and pill buttons turned into .btn. It keeps the live ids, classes and data- attributes that
  /assets/v2/x-line-sub.js needs (countdown and promo revert, 「立即訂閱」 checkout links from the admin, the plan finder);
  the page loads that same file. Styles for it are in CSS below.
- FAQ: the live questions and answers; a trailing 「看…」 link becomes the 'read more' link, FAQPage JSON-LD from that text.
- #contact: the live LINE form (need=line / line-enterprise, same fields), submitted by forms.js like every preview form.
- JSON-LD: the live Service (offers with the prices) and VideoObject nodes, their /line-ai/ URLs moved to the preview.
"""
import hashlib
import json

from common import *
from pages.ai_visibility_engine import AI_CSS, il, faq_items
from pages import ai_solutions as AS

SLUG = 'line-ai'
LATE_ALT = {'zh': '示意畫面：客人在晚上和清晨傳來三則 LINE 訊息，問隔天有沒有開、價格和週六預約，都還沒有人回覆',
            'en': 'Sample screen: three LINE messages sent at night and early in the morning, all still waiting for a reply'}
SRC = {lang: V2A.parse(HERE.parent / 'v2' / 'bodies' / lang / 'line-ai.html') for lang in LANGS}
SUB_JS = '/assets/v2/x-line-sub.js'
_SUB_V = hashlib.md5((HERE.parent.parent / SUB_JS.lstrip('/')).read_bytes()).hexdigest()[:8]

# Preview-only labels (not page copy): breadcrumb parents and the en subtitle under the zh H1 (= the en live H1).
L = {'zh': dict(h1_en='LINE AI Customer Service', faq='LINE AI 客服常見問題'),
     'en': dict(h1_en='', faq='LINE AI chatbot FAQ')}


# The admin page a LINE AI client signs in to, redrawn large with invented numbers and questions (the real page shows customers).
# 9 seconds is close to our own real average. Always carries the demo tag.
DB = {
 'zh': dict(h2='AI 幫您回了什麼，打開後台就看得到。', lede='不用猜 AI 有沒有用。每個月的成效和沒答好的問題，都在同一頁。',
            pts=[('本月成效', 'AI 回了幾則、多少在下班時間、平均幾秒回覆、幾次轉給真人。'),
                 ('客人的對話', '客人問了什麼、AI 怎麼回，都可以點開來看。'),
                 ('AI 答不好的問題', '自動列成清單。補上標準答案，下次有人問，AI 就照著回。')],
            label='LINE AI 客服後台示意：本月成效、每天的 AI 回覆，以及 AI 答不好、可以補進問答的問題', title='本月成效', tag='示意資料',
            stats=[('320', '則', 'AI 回覆'), ('60', '%', '在下班時間'), ('9', '秒', '平均回覆'), ('18', '次', '轉真人')], bars='每天的 AI 回覆',
            gaps='AI 答不好的問題', qs=[('可以帶寵物嗎？', '問答沒有'), ('10 個人可以包場嗎？', '轉真人')], added='已補進問答', btn=('暫停', '繼續', '重播')),
 'en': dict(h2='See What the AI Answered, Any Time', lede='No guessing whether the AI helps. The month in numbers and the questions it missed are on one page.',
            pts=[('This month', 'How many replies the AI sent, how many after hours, the average reply time, and how often a person took over.'),
                 ('Customer chats', 'Open any chat to see what the customer asked and what the AI said.'),
                 ('Questions the AI missed', 'Listed for you. Add the right answer once, and the AI uses it next time.')],
            label='Sample LINE AI dashboard: the month in numbers, AI replies per day, and questions the AI missed that can be added to the Q&amp;A', title='This month', tag='Sample data',
            stats=[('320', '', 'AI replies'), ('60', '%', 'after hours'), ('9', 's', 'average reply'), ('18', '', 'to a person')], bars='AI replies per day',
            gaps='Questions the AI missed', qs=[('Are pets allowed?', 'Not in Q&amp;A'), ('Private room for 10?', 'To a person')], added='Added to Q&amp;A', btn=('Pause', 'Resume', 'Replay')),
}
DB_BARS = (38, 52, 46, 60, 88, 100, 72, 44, 50, 58, 64, 92, 96, 70)


def dashboard(lang):
    d = DB[lang]
    pause, play, replay = d['btn']
    stats = ''.join(f'<li><b>{n}<small>{u}</small></b><span>{lab}</span></li>' for n, u, lab in d['stats'])
    bars = ''.join(f'<i style="height:{h}%"></i>' for h in DB_BARS)
    (q1, w1), (q2, w2) = d['qs']
    panel = (f'<div class="db" role="group" aria-label="{d["label"]}"><div aria-hidden="true"><div class="db-h"><b>{d["title"]}</b><span class="demo-tag">{d["tag"]}</span></div>'
             f'<ul class="db-s" data-k="1">{stats}</ul><div class="db-c" data-k="2"><b>{d["bars"]}</b><div>{bars}</div></div>'
             f'<div class="db-q" data-k="3"><b>{d["gaps"]}</b><p><span>{q1}</span><em><i class="af" data-k="4">{d["added"]}</i><i class="bf">{w1}</i></em></p>'
             f'<p><span>{q2}</span><em><i class="bf">{w2}</i></em></p></div></div>'
             f'<button class="db-btn" type="button" hidden data-pause="{pause}" data-play="{play}" data-replay="{replay}">{pause}</button></div>')
    pts = ''.join(f'<li><b>{b}</b><p>{p}</p></li>' for b, p in d['pts'])
    return section('dashboard', d['h2'], split(f'<ul class="pb">{pts}</ul>', panel), lede=d['lede'], muted=True)


# ---------------------------------------------------------------- reading the live body
def _sec(body, sid):
    m = re.search(r'<section[^>]*\bid="%s"[^>]*>(.*?)</section>' % re.escape(sid), body, re.S)
    if not m:
        raise SystemExit(f'line_ai.py: section #{sid} not found in the live line-ai body')
    return m.group(1)


def _one(pat, s, what):
    m = re.search(pat, s, re.S)
    if not m:
        raise SystemExit(f'line_ai.py: {what} not found in the live line-ai body')
    return m.group(1).strip()


def _all(pat, s, what):
    r = re.findall(pat, s, re.S)
    if not r:
        raise SystemExit(f'line_ai.py: {what} not found in the live line-ai body')
    return r


def _fix(h):
    """Live markup -> preview: internal links to their preview copy, inline .tlink -> .il, pill buttons -> .btn."""
    h = re.sub(r'href="(/[^"]*)"', lambda m: f'href="{preview(m.group(1))}"', h)
    h = h.replace('class="tlink"', 'class="il"')
    h = h.replace('class="pill sm ghost"', 'class="btn btn-ghost"').replace('class="pill sm"', 'class="btn btn-primary"')
    h = h.replace('<button class="pill" type="submit">', '<button class="btn btn-primary" type="submit">')
    h = h.replace('class="pill ghost"', 'class="btn btn-ghost"')
    return h


def _ld_urls(node, lang):
    """Live JSON-LD node with its /line-ai/ URLs (url, @id, offer urls, embedUrl) moved to the preview page."""
    if isinstance(node, dict):
        return {k: _ld_urls(v, lang) for k, v in node.items()}
    if isinstance(node, list):
        return [_ld_urls(v, lang) for v in node]
    if isinstance(node, str) and re.match(re.escape(BASE) + r'(/en)?/line-ai/', node):
        return BASE + preview(node[len(BASE):])
    return node


CTA_JS = '''<script>(function(){var c=document.getElementById('cta');if(!c||!c.querySelector('[data-off]'))return;
var en=(document.documentElement.lang||'').toLowerCase().indexOf('en')===0;
function off(){[].forEach.call(c.querySelectorAll('[data-off]'),function(el){var t=el.getAttribute('data-off');
if(el.tagName==='A'){var arr=el.querySelector('.arr');el.textContent=t+' ';if(arr)el.appendChild(arr);el.setAttribute('href',el.getAttribute('data-off-href'));}else el.textContent=t;});}
if(!window.fetch){off();return;}
fetch('https://admin.shiptolive.com/api/subscribe/status',{credentials:'omit'}).then(function(r){return r.ok?r.json():null;})
.then(function(s){if(!s||s[en?'en':'zh']!==true)off();}).catch(off);})();</script>'''


def line_btn(label):
    return (LINE_ICON + label, LINE_URL, 'line', False)


def _btn(b):
    return btn(*b)


# ---------------------------------------------------------------- page CSS (page-only, like the other modules)
CSS = AI_CSS + AS.LC_CSS + """
.page-hero h1 .nb{display:inline-block}
.page-hero .la-from{margin-top:22px;display:inline-flex;padding:8px 16px;border-radius:var(--r-pill);background:rgba(231,98,41,.16);border:1px solid rgba(255,179,138,.35);color:#FFD2BA;font-size:14.5px;font-weight:650;line-height:1.5}
.la-trycard{display:flex;align-items:center;gap:14px;margin-top:18px;padding:14px 18px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid var(--on-dark-border);color:#fff;text-decoration:none;max-width:36em;transition:background-color .16s,border-color .16s}
.la-trycard:hover{background:rgba(255,255,255,.09);border-color:rgba(255,179,138,.6)}
.la-trycard-i{flex:none;width:42px;height:42px;border-radius:12px;display:grid;place-items:center;background:rgba(231,98,41,.18);color:#FFB38A}
.la-trycard-i svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.la-trycard-t{display:grid;gap:2px}
.la-trycard-t b{font-size:16.5px}
.la-trycard-t span{font-size:14.5px;line-height:1.55;color:var(--on-dark-muted)}
.la-trycard-a{margin-left:auto;color:#FFB38A;font-size:18px;transition:transform .16s}
.la-trycard:hover .la-trycard-a{transform:translateX(3px)}
.page-hero .hnote{margin-top:12px;font-size:14px;line-height:1.6;color:#9FB0C0;max-width:36em}
.page-hero .lc{max-width:380px}
/* video */
.vid{margin:0;max-width:1000px}
.vid video{display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--r);background:#0B1118;box-shadow:var(--shadow-hover)}
.vid figcaption{margin-top:12px;font-size:14px;color:var(--color-muted-text)}
/* problem */
.late{display:grid;gap:12px;align-content:start;padding:clamp(22px,3vw,34px);border-radius:20px;background:#8CABD9}
.late p{justify-self:start;display:flex;align-items:baseline;gap:10px;max-width:92%;padding:10px 16px;border-radius:18px 18px 18px 6px;background:#fff;font-size:16px;box-shadow:0 1px 2px rgba(0,0,0,.08)}
.late time{font-size:12px;font-weight:650;color:var(--color-muted-text);font-variant-numeric:tabular-nums}
.late .wait{justify-self:center;margin-top:8px;font-size:14px;font-weight:700;color:var(--color-action);background:#fff;padding:7px 14px;border-radius:var(--r-pill)}
.pb{list-style:none;margin:0;padding:0;display:grid;gap:14px;counter-reset:pb}
.pb li{display:grid;grid-template-columns:40px 1fr;gap:4px 16px;padding:20px 22px;border-radius:var(--r);background:var(--color-surface);border:1px solid var(--color-border);counter-increment:pb}
.pb li::before{content:counter(pb);grid-row:span 2;display:grid;place-items:center;width:40px;height:40px;border-radius:12px;background:#FFF1EA;color:var(--color-action);font-weight:800}
.pb b{font-size:18px;font-weight:750;line-height:1.4}
.pb p{font-size:15.5px;line-height:1.65;color:var(--color-muted-text)}
.pb-sum{margin-top:22px;font-size:clamp(17px,1.5vw,19px);font-weight:650;line-height:1.6}
/* demo (dark band) */
.sec.ink{background:var(--color-ink);color:#fff;position:relative;overflow:hidden}
.sec.ink::before{content:"";position:absolute;inset:0;background:radial-gradient(55% 70% at 90% 40%,rgba(231,98,41,.12),transparent 70%);pointer-events:none}
.demo-g{position:relative;display:grid;grid-template-columns:7fr 5fr;gap:clamp(32px,5vw,72px);align-items:center}
.demo-g .prose p{margin-top:14px;font-size:clamp(16px,1.35vw,17.5px);line-height:1.75;color:var(--on-dark-muted);max-width:38em}
.dfeat{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:28px 0}
.dfeat div{padding:16px 18px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid var(--on-dark-border)}
.dfeat b{display:block;font-size:16.5px;line-height:1.4}
.dfeat p{margin-top:4px;font-size:14.5px;line-height:1.6;color:var(--on-dark-muted)}
.la-try{margin-top:6px}
.la-try a{display:inline-flex;align-items:center;gap:6px;min-height:44px;color:#FFB38A;font-weight:650;text-decoration:none}
.la-try a:hover{text-decoration:underline;text-underline-offset:4px}
.em{margin:0}
.em > div{background:#fff;color:var(--color-text);border-radius:16px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.35)}
.em-top{display:grid;gap:4px;padding:16px 20px;border-bottom:1px solid var(--color-border);background:#F7F9FA}
.em-top small{font-size:12.5px;color:var(--color-muted-text)}
.em-top b{font-size:16.5px;line-height:1.4}
.em-body{display:grid;gap:14px;padding:18px 20px 22px;font-size:15px;line-height:1.6}
.em-meta{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:13px;color:var(--color-muted-text)}
.em-meta .hot{font-weight:700;color:var(--color-action);background:#FFF1EA;border-radius:var(--r-pill);padding:3px 10px}
.em-log{display:grid;gap:10px;padding:14px;border-radius:12px;background:var(--color-muted-surface);border:1px solid var(--color-border)}
.em-log p{font-size:14.5px}
.em-log b{display:block;font-size:12px;color:var(--color-muted-text);margin-bottom:2px}
.em-btn{justify-self:start;background:#05893B;color:#fff;font-weight:650;font-size:14px;border-radius:var(--r-pill);padding:8px 16px}
.em figcaption{margin-top:14px;background:rgba(255,255,255,.08);color:var(--on-dark-muted);border-color:var(--on-dark-border)}
/* dashboard */
.db{position:relative;padding:clamp(18px,2.4vw,28px) clamp(16px,2.4vw,28px) 52px;border-radius:20px;background:#fff;border:1px solid var(--color-border);box-shadow:var(--shadow-hover)}
.db-h{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:16px}
.db-h b{font-size:clamp(20px,1.8vw,24px);font-weight:750}
.db-s{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--color-border);border-radius:14px}
.db-s li{padding:16px 8px;text-align:center}
.db-s li + li{border-left:1px solid var(--color-border)}
.db-s b{display:block;font-size:clamp(28px,2.8vw,38px);font-weight:750;line-height:1.1;font-variant-numeric:tabular-nums}
.db-s small{font-size:16px;margin-left:2px}
.db-s span{display:block;margin-top:6px;font-size:15px;color:var(--color-muted-text)}
.db-c,.db-q{margin-top:22px}
.db-c > b,.db-q > b{display:block;font-size:17px;font-weight:700;margin-bottom:10px}
.db-c > div{display:flex;align-items:flex-end;gap:6px;height:88px;border-bottom:1px solid var(--color-border)}
.db-c i{flex:1;border-radius:4px 4px 0 0;background:#EFB79C;transform-origin:bottom}
.db-q p{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 0;border-top:1px solid var(--color-border);font-size:17px;font-weight:600}
.db-q em{display:grid;justify-items:end;flex:none}
.db-q em i{grid-area:1/1;font-style:normal;font-size:14px;font-weight:700;padding:4px 12px;border-radius:var(--r-pill);white-space:nowrap}
.db-q .bf{background:#FFE7DB;color:#A3441A}
.db-q .af{background:#E3F3E8;color:#1F6B3E}
.db-q .af + .bf{opacity:0;transition:opacity .35s var(--ease)}
.db.live .af:not(.on) + .bf{opacity:1}
.db.live [data-k]{opacity:0;transform:translateY(8px);transition:opacity .4s var(--ease),transform .4s var(--ease)}
.db.live [data-k].on{opacity:1;transform:none}
@media (prefers-reduced-motion:no-preference){.db.live .db-c.on i{animation:db-y .7s var(--ease) backwards}}
@keyframes db-y{from{transform:scaleY(0)}}
.db-btn{position:absolute;left:clamp(6px,1.8vw,18px);bottom:4px;min-width:44px;min-height:44px;padding:0 10px;border:0;background:none;color:var(--color-muted-text);font:600 14px/1 var(--font);cursor:pointer}
.db-btn:hover{color:var(--color-text);text-decoration:underline;text-underline-offset:4px}
.db-btn[hidden]{display:none}
@media (max-width:560px){.db-s{grid-template-columns:1fr 1fr}.db-s li:nth-child(3){border-left:0}.db-s li:nth-child(n+3){border-top:1px solid var(--color-border)}}
/* process */
.kb{margin-top:clamp(28px,3.5vw,40px);display:grid;gap:4px;padding:18px 22px;border-radius:14px;background:#FFF8F4;border:1px solid #F3C9B3}
.kb b{font-size:17px}
.kb span{font-size:15.5px;color:var(--color-muted-text)}
/* prepare */
.la-more{margin-bottom:clamp(32px,4vw,48px);border:1px solid var(--color-border);border-radius:var(--r);background:var(--color-surface)}
.la-more summary,.la-addon summary{list-style:none;cursor:pointer;position:relative;display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px;min-height:60px;padding:16px 56px 16px 22px;font-size:17px;font-weight:700;line-height:1.45}
.la-more summary::-webkit-details-marker,.la-addon summary::-webkit-details-marker{display:none}
.la-more summary::after,.la-addon summary::after{content:"";position:absolute;right:24px;top:50%;width:10px;height:10px;border-right:2px solid var(--color-action);border-bottom:2px solid var(--color-action);transform:translateY(-70%) rotate(45deg);transition:transform .16s}
.la-more[open] summary::after,.la-addon[open] summary::after{transform:translateY(-30%) rotate(-135deg)}
.la-more summary:hover,.la-addon summary:hover{color:var(--color-action)}
.ck{list-style:none;margin:0;padding:4px 22px 24px;display:grid;grid-template-columns:1fr 1fr;gap:14px 32px}
.ck li{display:flex;gap:12px;align-items:flex-start}
.ck svg{flex:none;width:20px;height:20px;color:var(--color-brand);margin-top:3px}
.ck b{display:block;font-size:16px;line-height:1.45}
.ck p{font-size:15px;line-height:1.6;color:var(--color-muted-text);margin-top:2px}
.qa-h{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin-bottom:14px}
.qa-h .h3-sub{margin:0}
.qa-t .tbl tbody th{font-weight:650}
.qa-t .tbl td:last-child{white-space:nowrap}
.qa-t .no{color:var(--color-muted-text)}
.qa-t .yes{display:inline-block;font-size:13px;font-weight:700;color:var(--color-action);background:#FFF1EA;padding:3px 10px;border-radius:var(--r-pill)}
.qa-foot{margin-top:16px;font-size:15.5px;line-height:1.75;color:var(--color-muted-text);max-width:60em}
/* safety */
.wd{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.wd > div{padding:28px 28px 26px;border-radius:var(--r);background:var(--color-surface);border:1px solid var(--color-border);border-top-width:4px}
.wd .yes{border-top-color:#2C7A4B}
.wd .no{border-top-color:var(--color-brand)}
.wd h3{display:flex;align-items:center;gap:12px;font-size:20px;font-weight:750}
.wd h3 i{font-style:normal;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;font-size:15px;flex:none}
.wd .yes h3 i{background:#E3F3E8;color:#2C7A4B}
.wd .no h3 i{background:#FFF1EA;color:var(--color-action)}
.wd ul{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:12px}
.wd li{position:relative;padding-left:22px;font-size:16px;line-height:1.65}
.wd li::before{content:"";position:absolute;left:3px;top:.72em;width:7px;height:7px;border-radius:50%}
.wd .yes li::before{background:#2C7A4B}
.wd .no li::before{background:var(--color-brand)}
/* vs LINE built-in */
.vs .tbl td{color:var(--color-muted-text);width:42%}
.vs .tbl thead th:last-child{color:var(--color-action)}
.vs .tbl td:last-child{background:#FFFAF7;color:var(--color-text)}
.vs-end{margin-top:22px;font-size:16px;font-weight:600}
/* pricing: plan finder */
.la-fit{display:grid;grid-template-columns:1fr 1fr;gap:18px 32px;padding:clamp(20px,2.6vw,28px);border-radius:20px;background:var(--color-muted-surface);border:1px solid var(--color-border)}
.la-fit h3{grid-column:1/-1;font-size:clamp(19px,1.6vw,22px);font-weight:750}
.la-fit fieldset{border:0;margin:0;padding:0;min-width:0}
.la-fit legend{padding:0;margin-bottom:10px;font-size:15.5px;font-weight:650}
.la-seg{display:flex;flex-wrap:wrap;gap:8px}
.la-seg label{position:relative;cursor:pointer}
.la-seg input{position:absolute;opacity:0;width:1px;height:1px}
.la-seg span{display:inline-flex;align-items:center;min-height:44px;padding:8px 16px;border-radius:var(--r-pill);border:1.5px solid var(--color-border);background:#fff;font-size:15px;font-weight:600}
.la-seg label:hover span{border-color:var(--color-text)}
.la-seg input:checked + span{border-color:var(--color-action);background:#FFF1EA;color:var(--color-action)}
.la-seg input:focus-visible + span{outline:3px solid var(--focus);outline-offset:2px}
.la-fit-r{grid-column:1/-1;padding:14px 16px;border-radius:12px;background:#fff;border:1px solid var(--color-border);font-size:15.5px;line-height:1.65}
.la-fit-r a{color:var(--color-action);font-weight:650}
.la-fit-n{grid-column:1/-1;font-size:14.5px;color:var(--color-muted-text)}
/* pricing: plans */
.la-plans{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap);margin-top:clamp(28px,3.5vw,40px)}
.la-plans > :not(.la-plan){grid-column:1/-1}
.la-launch{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;padding:20px 24px;border-radius:var(--r);background:#FFF4EC;border:1px solid #F3C9B3}
.la-launch > b{font-size:18px;font-weight:800;color:var(--color-action)}
.la-launch > span:last-child{flex:1 1 100%;font-size:15.5px;line-height:1.75}
.la-cd{display:inline-flex;align-items:center;flex-wrap:wrap;gap:4px;font-size:14px;font-weight:600}
.la-cd[hidden]{display:none}
.la-cd i{font-style:normal;font-weight:800;font-size:17px;font-variant-numeric:tabular-nums;color:#fff;background:var(--color-ink);border-radius:8px;padding:5px 7px;min-width:2.2em;text-align:center;margin-left:4px}
.la-plan{position:relative;display:flex;flex-direction:column;padding:30px 24px 24px;border-radius:20px;background:var(--color-surface);border:1px solid var(--color-border);box-shadow:var(--shadow);transition:box-shadow .2s var(--ease)}
.la-plan.hot{border:2px solid var(--color-brand)}
.la-plan.fit,.la-oa.fit{box-shadow:0 0 0 4px rgba(184,76,29,.35),var(--shadow-hover)}
.la-ent.fit{box-shadow:0 0 0 4px var(--color-action),var(--shadow-hover)}
.la-tag{position:absolute;top:-14px;left:24px;font-size:13px;font-weight:700;color:#fff;background:var(--color-action);border-radius:var(--r-pill);padding:3px 12px}
.la-plan h3{font-size:22px;font-weight:800}
.la-for{margin-top:6px;font-size:15px;line-height:1.55;color:var(--color-muted-text)}
.la-plan .la-for{min-height:3.1em}
.la-price{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 6px;margin-top:18px}
.la-price b{font-size:clamp(34px,3vw,40px);font-weight:800;line-height:1;letter-spacing:-.01em}
.la-price span{font-size:15px;color:var(--color-muted-text)}
.la-price .la-was{flex:1 0 100%;font-size:16px;font-weight:600;color:var(--color-muted-text);text-decoration-thickness:2px}
.la-setup{margin-top:10px;font-size:14.5px;line-height:1.65;color:var(--color-muted-text)}
.la-setup b{color:var(--color-text)}
.la-setup .la-off{color:#1E7A45}
.la-plan ul{list-style:none;margin:18px 0 0;padding:16px 0 0;border-top:1px solid var(--color-border);display:grid;gap:9px;font-size:15px;line-height:1.55}
.la-plan li,.la-ent-l li{position:relative;padding-left:24px}
.la-plan li::before,.la-ent-l li::before{content:"✓";position:absolute;left:0;top:0;font-weight:800;color:#2C7A4B}
.la-plan li.la-no{color:var(--color-muted-text)}
.la-plan li.la-no::before{content:"✕";color:#9AA7B4}
.la-over{margin-top:16px;padding:12px 14px;border-radius:12px;background:var(--color-muted-surface);font-size:14px;line-height:1.6;color:var(--color-muted-text)}
.la-buy{margin-top:auto;padding-top:18px}
.la-buy .btn{width:100%}
.la-ent{padding:28px;border-radius:20px;background:var(--color-ink);color:#fff}
.la-ent-h{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-start;gap:8px 32px}
.la-ent h3{font-size:22px;font-weight:800}
.la-ent .la-for{color:var(--on-dark-muted)}
.la-ent .la-price{margin-top:0}
.la-ent .la-price span{color:var(--on-dark-muted)}
.la-ent-l{list-style:none;margin:18px 0 0;padding:16px 0 0;border-top:1px solid var(--on-dark-border);display:grid;grid-template-columns:repeat(3,1fr);gap:9px 28px;font-size:15px;line-height:1.55;color:var(--on-dark-muted)}
.la-ent-l b{color:#fff}
.la-ent-l li::before{color:#FFB38A}
.la-ent-b{margin-top:22px}
.la-ent .btn-ghost{background:transparent;color:#fff;border-color:rgba(214,223,232,.45)}
.la-ent .btn-ghost:hover{border-color:#fff;background:rgba(255,255,255,.06)}
.la-mac{padding:24px 26px;border-radius:var(--r);background:var(--color-muted-surface);border:1px solid var(--color-border)}
.la-mac > b{font-size:18px;font-weight:750}
.la-mac p{margin-top:8px;font-size:15.5px;line-height:1.7;color:var(--color-muted-text);max-width:62em}
.la-mac-x{list-style:none;margin:14px 0 6px;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.la-mac-x li{padding:14px 16px;border-radius:12px;background:#fff;border:1px solid var(--color-border);font-size:15px;line-height:1.6}
.la-mac-x span{display:block;margin-bottom:4px;font-size:13.5px;font-weight:700;color:var(--color-action)}
.la-plans > ul.la-note{margin:0;padding-left:20px;display:grid;gap:4px;font-size:14.5px;line-height:1.75;color:var(--color-muted-text)}
.la-plans > p.la-note{font-size:15.5px;line-height:1.7}
.la-aeo{padding:12px 16px;border-radius:12px;background:#FFF4EC;border:1px solid #F7D3C2}
.la-addon{border:1px solid var(--color-border);border-radius:var(--r);background:var(--color-surface)}
.la-addon summary span{font-size:14.5px;font-weight:600;color:var(--color-muted-text)}
.la-addon > p{margin:0 22px;font-size:15.5px;line-height:1.7}
.la-addon-p{list-style:none;margin:14px 22px;padding:0;display:grid;gap:8px}
.la-addon-p li{padding:12px 14px;border-radius:10px;background:var(--color-muted-surface);font-size:15px;line-height:1.6}
.la-addon-p b{display:block}
.la-addon > p.la-addon-n{padding-bottom:22px;font-size:14px;color:var(--color-muted-text)}
.la-help{font-size:15.5px;font-weight:600}
/* contact */
.lv{display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;margin-top:18px;padding:10px 16px;border-radius:12px;background:var(--color-surface);border:1px solid var(--color-border)}
.lv-t{display:inline-flex;align-items:center;gap:8px;font-size:14.5px;font-weight:650;color:#1E7A45}
.lv-btn{display:inline-flex;align-items:center;min-height:44px}
.lv-btn img{width:116px;height:36px}
.form .send .btn-ghost{background:transparent}
@media (max-width:1023px){
  .demo-g{grid-template-columns:1fr}
  .em{max-width:520px}
  .la-plans{grid-template-columns:1fr;max-width:640px}
  .la-plan .la-for{min-height:0}
  .la-ent-l{grid-template-columns:1fr 1fr}
}
@media (max-width:767px){
  .dfeat,.ck,.wd,.la-fit,.la-mac-x,.la-ent-l{grid-template-columns:1fr}
  .la-trycard{padding:12px 14px}
  .wd > div{padding:22px 20px}
  .la-ent{padding:24px 20px}
  .la-launch{padding:18px}
  .qa-t .tbl td:last-child{white-space:normal}
  .vs .tbl td{width:100%}
}
"""


# ---------------------------------------------------------------- render
def render(lang):
    meta = SRC[lang]
    body, l, zh = meta['body'], L[lang], lang == 'zh'
    t = NAV[lang]

    # 1. hero
    hero = body.split('</section>', 1)[0]
    h1t = strip_tags(_one(r'<h1[^>]*>(.*?)</h1>', hero, 'hero H1'))
    a, sep, b = h1t.partition('＋' if zh else ' + ')
    if zh and '：' in h1t:  # keep 「LINE AI 客服：」 and the rest as unbroken lines
        a, sep, b = h1t.partition('：')
        a, sep = a + sep, '\u200b'
    h1 = f'<span class="nb">{a}</span>{"" if zh else " "}<span class="nb">{sep.strip()}{"" if zh else " "}{b}</span>' if sep else h1t
    sub = _one(r'<p class="sub2">(.*?)</p>', hero, 'hero sub-line')
    lede = _one(r'<p class="lede">(.*?)</p>', hero, 'hero lede')
    line_lab = _one(r'<a class="pill line"[^>]*>.*?</svg>(.*?)</a>', hero, 'hero LINE button')
    price_lab = _one(r'<a class="pill ghost" href="#pricing">(.*?)</a>', hero, 'hero pricing button')
    promo = _one(r'(<p class="la-from".*?</p>(?:<template data-norm>.*?</template>)?)', hero, 'hero price line')
    trycard = _one(r'(<a class="la-trycard".*?</a>)', hero, 'hero demo card')
    notes = [n for n in re.findall(r'<p class="la-note">(.*?)</p>', hero, re.S) if '$' not in n]
    hero_extra = (_fix(promo) + _fix(trycard) + ''.join(f'<p class="hnote">{n}</p>' for n in notes))
    x = AS.C[lang]['lc']  # same sample chat as the live hero (and /new/ai-solutions/)
    msgs = ''.join(f'<div class="lc-r c"><small>{tm}</small><p class="lc-m">{m}</p></div>' if w == 'c' else f'<div class="lc-r a"><p class="lc-m">{m}</p><small>{tm}</small></div>' for w, tm, m in x['msgs'])
    hero_vis = (f'<div class="lc" role="img" aria-label="{x["label"]}"><div aria-hidden="true"><div class="lc-top"><span class="lc-av">{x["av"]}</span><b>{x["name"]}</b><span class="lc-oa">{x["oa"]}</span></div>'
                f'<div class="lc-body"><span class="lc-day">{x["day"]}</span>{msgs}<span class="lc-note">{x["note"]}</span></div><div class="lc-in">{x["input"]}</div></div></div>')
    hero_cap = _one(r'<figure class="lc[^"]*"[^>]*>.*?<figcaption>(.*?)</figcaption>', hero, 'hero chat caption')

    sections = []

    # 2. video (zh only; the en live page has no video)
    if 'id="video"' in body:
        s = _sec(body, 'video')
        vid = (f'<figure class="vid rv">{_one(r"(<video.*?</video>)", s, "video")}'
               f'<figcaption>{_one(r"<figcaption>(.*?)</figcaption>", s, "video caption")}</figcaption></figure>')
        sections.append(section('video', _one(r'<h2[^>]*>(.*?)</h2>', s, 'video H2'), vid, lede=_one(r'<p class="lede">(.*?)</p>', s, 'video lede')))

    # 3. problem
    s = _sec(body, 'problem')
    late = _one(r'<div class="late"[^>]*>(.*?)</div>', s, 'late-night messages')
    pb = ''.join(f'<li><b>{bb}</b><p>{pp}</p></li>' for bb, pp in _all(r'<li><b>(.*?)</b><p>(.*?)</p></li>', _one(r'<ul class="why-list la-pb">(.*?)</ul>', s, 'problem list'), 'problem items'))
    pb_sum = _one(r'<div class="prose"[^>]*><p>(.*?)</p></div>', s, 'problem summary')
    sections.append(section('problem', _one(r'<h2[^>]*>(.*?)</h2>', s, 'problem H2'),
                            split(f'<div class="late" role="img" aria-label="{LATE_ALT[lang]}">{late}</div>', f'<ul class="pb">{pb}</ul><p class="pb-sum">{pb_sum}</p>'), muted=True))

    # 4. demo: our own LINE
    s = _sec(body, 'demo')
    prose = _one(r'<div class="prose">(.*?)</div>', s, 'demo text')
    feats = ''.join(f'<div><b>{bb}</b><p>{pp}</p></div>' for bb, pp in _all(r'<div><b>(.*?)</b><p>(.*?)</p></div>', s.split('<div class="feat">', 1)[1].split('<div class="btns">', 1)[0], 'demo features'))
    try_href, try_lab = re.search(r'<p class="la-try[^"]*"><a href="([^"]+)">(.*?)<span', s, re.S).groups()
    em = _one(r'(<figure class="em.*?</figure>)', s, 'hand-off email').replace('<figcaption>', '<figcaption class="demo-tag">')
    sections.append(f'''<section class="sec dark ink" id="demo" aria-labelledby="demo-h">
  <div class="wrap demo-g">
    <div class="rv"><h2 class="h2" id="demo-h">{_one(r'<h2[^>]*>(.*?)</h2>', s, 'demo H2')}</h2>
      <div class="prose">{prose}</div>
      <div class="dfeat">{feats}</div>
      <div class="btns">{_btn(line_btn(line_lab))}</div>
      <p class="la-try"><a href="{preview(try_href)}">{try_lab} {ARR}</a></p>
    </div>
    {em}
  </div>
</section>''')

    # the client's admin page (sample data)
    sections.append(dashboard(lang))

    # 5. process
    s = _sec(body, 'process')
    st = [(bb, '', pp) for bb, pp in _all(r'<li><span class="ic"[^>]*>.*?</span><b>(.*?)</b><p>(.*?)</p></li>', s, 'process steps')]
    kb_b, kb_s = re.search(r'<p class="la-kb[^"]*"><b>(.*?)</b><span>(.*?)</span></p>', s, re.S).groups()
    sections.append(section('process', _one(r'<h2[^>]*>(.*?)</h2>', s, 'process H2'),
                            steps(st).replace('<ol class="steps rv">', '<ol class="steps s4 rv">', 1) + f'<p class="kb rv"><b>{kb_b}</b><span>{kb_s}</span></p>'))

    # 6. prepare
    s = _sec(body, 'prepare')
    ck = ''.join(f'<li>{CHECK}<div><b>{bb}</b><p>{pp}</p></div></li>' for bb, pp in _all(r'<li><b>(.*?)</b><p>(.*?)</p></li>', _one(r'<ul class="svc-list ck">(.*?)</ul>', s, 'prepare checklist'), 'checklist items'))
    more = f'<details class="la-more rv"><summary>{_one(r"<summary>(.*?)</summary>", s, "checklist summary")}</summary><ul class="ck">{ck}</ul></details>'
    qa_b, qa_s = re.search(r'<figcaption><b>(.*?)</b><span>(.*?)</span></figcaption>', s, re.S).groups()
    head = _all(r'<th scope="col">(.*?)</th>', s, 'Q&A table head')
    rows = [re.findall(r'<td[^>]*>(.*?)</td>', r, re.S) for r in _all(r'<tr>(<td.*?)</tr>', s, 'Q&A table rows')]
    qa = (f'<div class="qa-t rv"><div class="qa-h"><h3 class="h3-sub">{qa_b}</h3><span class="demo-tag">{qa_s}</span></div>'
          + table(head, rows, caption=strip_tags(qa_b)).replace(' rv"', '"', 1)
          + f'<p class="qa-foot">{_fix(_one(r"<p class=.qa-foot.>(.*?)</p>", s, "Q&A footnote"))}</p></div>')
    sections.append(section('prepare', _one(r'<h2[^>]*>(.*?)</h2>', s, 'prepare H2'), more + qa,
                            lede=_one(r'<p class="lede">(.*?)</p>', s, 'prepare lede'), muted=True))

    # 7. safety
    s = _sec(body, 'safety')
    cols = ''
    for k in ('yes', 'no'):
        h3, ul = re.search(r'<div class="%s"><h3><i[^>]*>.</i>(.*?)</h3><ul>(.*?)</ul>' % k, s, re.S).groups()
        mark = '✓' if k == 'yes' else '✕'
        cols += f'<div class="{k}"><h3><i aria-hidden="true">{mark}</i>{h3}</h3><ul>{"".join(f"<li>{li}</li>" for li in _all(r"<li>(.*?)</li>", ul, "safety items"))}</ul></div>'
    sections.append(section('safety', _one(r'<h2[^>]*>(.*?)</h2>', s, 'safety H2'), f'<div class="wd rv">{cols}</div>',
                            lede=_one(r'<p class="lede">(.*?)</p>', s, 'safety lede')))

    # 8. vs LINE's built-in AI
    s = _sec(body, 'vs-line')
    vhead = _all(r'<span role="columnheader">(.*?)</span>', s, 'comparison head')
    vrows = [list(r) for r in _all(r'<div class="la-vs-r" role="row"><b role="rowheader">(.*?)</b><p[^>]*>(.*?)</p><p[^>]*>(.*?)</p></div>', s, 'comparison rows')]
    vcap = _one(r'<div class="la-vs rv"[^>]*aria-label="([^"]+)"', s, 'comparison label')
    vs = (f'<div class="vs">{table(vhead, vrows, caption=vcap)}</div>'
          f'<p class="vs-end rv">{_fix(_one(r"<p class=.la-vs-end rv.>(.*?)</p>", s, "guide link"))}</p>'
          f'<p class="fine rv">{_fix(_one(r"<p class=.la-vs-src rv.>(.*?)</p>", s, "comparison source"))}</p>')
    sections.append(section('vs-line', _one(r'<h2[^>]*>(.*?)</h2>', s, 'comparison H2'), vs,
                            lede=_one(r'<p class="lede">(.*?)</p>', s, 'comparison lede'), muted=True))

    # 9. pricing: the live markup (see the module docstring)
    s = _fix(_sec(body, 'pricing')).replace(' style="padding-left:18px"', '')
    sections.append(f'<section class="sec" id="pricing" aria-labelledby="price-h">{s}</section>')

    # 10. FAQ
    s = _sec(body, 'faq')
    items = []
    for q, ans in _all(r'<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>', s, 'FAQ items'):
        m = re.match(r'(.*?)\s*<a class="tlink" href="([^"]+)">([^<]+)</a>\s*$', ans, re.S)
        if m:
            items.append((q, _fix(m.group(1)), (m.group(3), preview(m.group(2)))))
        else:
            items.append((q, _fix(ans), None))
    # The limited-time NT$699 sentence in the price answer shows only while the offer runs (common.PROMO_JS) and stays
    # out of the FAQPage JSON-LD, so neither goes stale after the offer ends.
    promo_re = re.compile(r'(限時優惠：[^。]*NT\$699[^。]*。|NT\$ limited-time offer:[^.]*NT\$699[^.]*\.\s?)')
    faq_html, _ = faq_items([(q, promo_re.sub(lambda m: f'<span {PROMO_ATTR}>{m.group(1)}</span>', a), mm) for q, a, mm in items])
    _, ents = faq_items([(q, promo_re.sub('', a), mm) for q, a, mm in items])
    sections.append(section('faq', _one(r'<h2[^>]*>(.*?)</h2>', s, 'FAQ H2'), faq_html,
                            lede=_fix(_one(r'<p class="faq-lead rv">(.*?)</p>', s, 'FAQ lead')), muted=True))

    # 11. closing CTA + the live LINE contact form (the plan buttons fall back to #contact)
    s = _sec(body, 'cta')
    cta_h = _one(r'<h3 id="cta-h">(.*?)</h3>', s, 'CTA heading')
    cta_p = _one(r'</h3><p>(.*?)</p>', s, 'CTA text')
    (u1, l1), (u2, l2) = _all(r'<a class="pill[^"]*" href="([^"]+)"[^>]*>(.*?)</a>', s, 'CTA buttons')[:2]
    if u2 == CAL:  # same consult button label as every other page (預約免費諮詢 / Book a free consultation)
        l2 = FORM[lang]['book']
    cta = cta_band(cta_h, cta_p, (l1, preview(u1)), (l2, preview(u2)))
    # The plan buttons keep their fallback (「即將開放，先填表洽詢」 -> #contact) when the subscribe status check fails or
    # online sign-up is closed. If the closing CTA promises online sign-up, give it matching fallback text and link
    # (the same fallback label, the sentence about online sign-up dropped), switched in by CTA_JS.
    fb = re.search(r'<a [^>]*data-sub="[^"]*"[^>]*>([^<]+)</a>', body)
    if fb and u1 == '#pricing':
        p_off = ''.join(x for x in re.split(r'(?<=[。.])', cta_p) if x and '訂閱' not in x and 'subscribe' not in x.lower())
        cta = cta.replace(f'<p>{cta_p}</p>', f'<p data-off="{esc(p_off)}">{cta_p}</p>', 1)
        cta = cta.replace(f'<a class="btn btn-primary" href="{preview(u1)}">',
                          f'<a class="btn btn-primary" href="{preview(u1)}" data-off="{esc(fb.group(1).strip())}" data-off-href="#contact">', 1)
        cta += CTA_JS
    sections.append(cta)
    s = _sec(body, 'contact')
    c_line = _one(r'<p class="line-row">.*?</svg>(.*?)</a>', s, 'contact LINE button')
    sections.append(f'''<section class="sec muted" id="contact" aria-labelledby="contact-h">
  <div class="wrap">
  <div class="contact-g">
    <div class="aside rv">
      <h2 class="h2" id="contact-h">{_one(r'<h2[^>]*>(.*?)</h2>', s, 'contact H2')}</h2>
      <p class="lede">{_one(r'<p class="muted"[^>]*>(.*?)</p>', s, 'contact text')}</p>
      {_one(r'(<p class="mail">.*?</p>)', s, 'contact email')}
      <p>{_btn(line_btn(c_line))}</p>
      {_one(r'(<div class="lv">.*?</div>)', s, 'verified LINE badge')}
    </div>
    {_fix(_one(r'(<form class="form rv" data-form="project".*?</form>)', s, 'contact form'))}
  </div>
  {related(lang, ['website', 'software', 'seo-aeo-geo'])}
  </div>
</section>''')

    ld = [_ld_urls(n, lang) for n in meta['ld'] if n.get('@type') in ('Service', 'VideoObject')]
    ld.append({'@type': 'FAQPage', 'mainEntity': ents})
    ai_name = service(lang, 'ai-solutions')[2]
    # meta description: drop the dated limited-time clause (static text can't expire); the regular 「月費 NT$1,190 起」 stays.
    desc = re.sub(r'；\d{4}/\d{1,2}/\d{1,2} 前訂閱[^。]*NT\$699[^。]*。', '。', meta['description'])
    return inner_page(lang, SLUG, title=esc(meta['title']), desc=esc(desc),
                      crumbs=[(t['n_svc'], None), (ai_name, href(lang, 'ai-solutions')), (esc(meta['crumb']), None)],
                      h1=h1, en=l['h1_en'], sub=sub, lede=lede,
                      buttons=[line_btn(line_lab), (price_lab, '#pricing', 'ghost')],
                      hero_extra=hero_extra, visual=hero_vis, caption=hero_cap, sections=sections, ld=ld, css=CSS,
                      preload=f'<script src="{SUB_JS}?v={_SUB_V}" defer></script>\n',
                      foot_js='<script>' + read('motion.js') + '</script>\n')
