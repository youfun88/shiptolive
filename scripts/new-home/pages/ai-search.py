"""/insights/ and /en/insights/ (route key 'ai-search'; the list lived at /ai-search/ until 2026-12-30): 技術觀點 / Technology Insights hub (spec 3, 4 S08, 5, 7).
Article cards link to the preview copies of the articles (common.preview: /new/ai-search/<slug>/, /new/line-ai/<slug>/,
/new/website/<slug>/, built by articles.py); at cutover the same links become the live article URLs.
The article list, titles, summaries and the short FAQ are read at build time from the live hubs (ai-search/index.html,
en/ai-search/index.html, written by scripts/v2/articles.py), so no article is missed and nothing is rewritten.
Live groups are mapped to the spec 7 categories; categories with no articles are not shown (spec 7).
The en hub has no website group, so the two English website guides are read from their own pages.
No article count is printed (FACTS O4).
Every article card has a drawing (article_art.py). Card styles change by group so the list is not one wall of text: big picture
cards (LAYOUT 'pic'), picture + title rows ('row') and industry tiles without a summary ('tile').
"""
import html as _html
import re

from common import *
import home as H
from article_art import art

SLUG = 'ai-search'
ROOT = HERE.parent.parent  # repo root (scripts/new-home -> repo)

C = {
 'zh': dict(
  title='技術觀點｜AI SEO 知識庫、網站與 AI 客服文章｜夏裕科技',
  desc='夏裕科技整理給台灣企業的實用文章：AI SEO（GEO、AEO）觀念與做法、網站頁面設計與挑選廠商、LINE AI 客服導入。每篇都先給答案，再說明怎麼做。',
  crumb='技術觀點', h1='技術觀點', en='Technology Insights',
  sub='給企業的實用文章，每篇都先給答案，再說明怎麼做。',
  lede='從 AI 搜尋與 AI SEO，到網站規劃與 LINE AI 客服導入，整理企業最常問的問題與實際做法。',
  filter='文章分類', feat_h2='精選文章',
  cats={'ai-search': ('AI 搜尋與數位成長', '客戶開始問 AI 找廠商了。這裡整理讓 AI 找得到、也願意推薦您的方法。'),
        'web': ('網站與數位平台', '網站每一頁該放什麼，以及怎麼挑選網站設計公司。'),
        'software': ('軟體開發', '客製系統從提案到上線要走哪些步驟，費用看哪些項目。'),
        'ai-apps': ('AI 技術應用', 'LINE AI 客服怎麼選、怎麼導入，以及各行業的設定方式。')},
  start_h='第一次接觸 AI SEO，該先讀哪 3 篇？', faq_h='AI SEO 常見問題',
  cat_links={'ai-search': [('免費 AI 曝光檢測', '@ai-visibility-engine#check', 'primary'), ('AI SEO 與數位成長', '@seo-aeo-geo', 'ghost')],
             'web': [('網站設計與數位平台', '@website', 'ghost')],
             'software': [('客製化軟體開發', '@software', 'ghost')],
             'ai-apps': [('AI 智慧客服', '@ai-solutions', 'ghost')]},
  read='閱讀文章',
 ),
 'en': dict(
  title='Technology Insights: AI SEO, Websites and AI Customer Service | Ship to Live',
  desc='Practical guides for businesses: getting found by ChatGPT, Gemini and Google AI Overviews, choosing a web design company, and setting up LINE AI customer service.',
  crumb='Insights', h1='Technology Insights', en='',
  sub='Practical guides for businesses. Each one gives the answer first, then shows how.',
  lede='From AI search and AI SEO to website planning and LINE AI customer service, the questions businesses ask most, with practical answers.',
  filter='Categories', feat_h2='Featured',
  cats={'ai-search': ('AI Search & Digital Growth', 'Customers now ask AI which business to hire. These guides show how to make sure AI can find you and recommend you.'),
        'web': ('Web & Digital Platforms', 'What each page of a business website should include, and how to choose a web design company.'),
        'ai-apps': ('AI Applications', 'How to choose and set up LINE AI customer service, with setups for different kinds of business.')},
  start_h='', faq_h='AI search FAQ',
  cat_links={'ai-search': [('Free AI Visibility Check', '@ai-visibility-engine#check', 'primary'), ('AI SEO & Digital Growth', '@seo-aeo-geo', 'ghost')],
             'web': [('Web & Digital Platforms', '@website', 'ghost')],
             'ai-apps': [('AI Customer Support', '@ai-solutions', 'ghost')]},
  read='Read the guide',
 ),
}
EN_WEB = ['/en/website/page-design/', '/en/website/web-design-company/']  # en hub has no website group


def _text(s):
    return _html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


_V2_TMP = []


def _v2_root():
    """Where to read the v2 hubs (and the en website guides) from. Before the cutover: the repo, as always.
    After it, /ai-search/ holds this page, so the v2 hubs and articles are rendered into a temp dir first
    (scripts/v2/articles.run with the cutover guard lifted for this one in-memory run; nothing in the repo is written)."""
    if 'class="h2 hub-cat"' in (ROOT / 'ai-search' / 'index.html').read_text():
        return ROOT
    if not _V2_TMP:
        import contextlib, importlib.util, io, sys, tempfile
        tmp = tempfile.TemporaryDirectory(prefix='stl-v2hub-')
        argv, sys.argv = sys.argv, ['build.py', tmp.name]
        try:
            spec = importlib.util.spec_from_file_location('v2_build_for_hub', ROOT / 'scripts' / 'v2' / 'build.py')
            b = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(b)
        finally:
            sys.argv = argv
        b.NEW_HOME_LIVE = False
        with contextlib.redirect_stdout(io.StringIO()):
            V2A.run(b)
        _V2_TMP.append(tmp)
    return pathlib.Path(_V2_TMP[0].name)


def live_hub(lang):
    """Groups, start path and FAQ from the live hub HTML. Returns (groups, start, faqs).
    groups: [(cat_key, group_name, [(href, title, summary)])]"""
    src = _v2_root()
    path = src / ('ai-search/index.html' if lang == 'zh' else 'en/ai-search/index.html')
    s = path.read_text()
    groups = []
    for name, ul in re.findall(r'<h2 class="h2 hub-cat">(.*?)</h2>\s*<ul class="aindex">(.*?)</ul>', s, re.S):
        arts = [(h, _text(b), _text(sp)) for h, b, sp in re.findall(r'<li><a href="([^"]+)"><b>(.*?)</b><span>(.*?)</span></a></li>', ul, re.S)]
        name = _text(name)
        key = 'ai-apps' if 'LINE' in name else 'software' if '軟體' in name else 'web' if ('網站' in name or 'ebsite' in name) else 'ai-search'
        groups.append((key, name, arts))
    if sum(len(a) for _, _, a in groups) < 20:
        raise SystemExit(f'ai-search: could not read the article list from {path}')
    start = re.findall(r'<li><a href="([^"]+)"><span class="n">\d</span><b>(.*?)</b><span>(.*?)</span></a></li>', s)
    faq_html = re.search(r'<section class="sec faq" id="faq".*?</section>', s, re.S)
    faqs = []
    if faq_html:
        for q, a in re.findall(r'<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>', faq_html.group(0), re.S):
            m = re.search(r'\s*<a class="tlink" href="([^"]+)">(.*?)</a>\s*$', a)
            faqs.append((_text(q), _text(a[:m.start()] if m else a), (m.group(2), m.group(1)) if m else None))
    if lang == 'en' and not any(k == 'web' for k, _, _ in groups):
        arts = []
        for u in EN_WEB:
            p = (src / u.strip('/') / 'index.html').read_text()
            h1 = _text(re.search(r'<h1[^>]*>(.*?)</h1>', p, re.S).group(1))
            d = _html.unescape(re.search(r'<meta name="description" content="(.*?)"', p).group(1))
            arts.append((u, h1, d))
        groups.append(('web', 'Website design', arts))
    return groups, start, faqs


# Card style per live group name (zh / en); anything else: 'pic' in the smaller categories, 'row' in AI search.
LAYOUT = {'入門': 'pic', '產業應用': 'tile', 'How does AI search work in my industry?': 'tile'}

CSS = '''
.sec[id],.grp-h[id]{scroll-margin-top:calc(var(--hdr) + 16px)}
.grp-h{font-size:clamp(21px,1.9vw,26px);font-weight:750;margin:clamp(40px,5vw,60px) 0 18px}
.sec-head + .grp-h{margin-top:8px}
.cats{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cats a{display:block;height:100%;border-radius:var(--r);overflow:hidden;background:var(--color-ink-2);border:1px solid var(--on-dark-border);color:#fff;text-decoration:none;transition:transform .2s var(--ease),border-color .2s var(--ease)}
.cats a:hover{transform:translateY(-3px);border-color:#FFB38A}
.cats svg{display:block;width:100%;aspect-ratio:2/1}
.cats b{display:flex;justify-content:space-between;gap:8px;padding:12px 16px 14px;font-size:16px;font-weight:700;line-height:1.4}
.cats li:last-child:nth-child(odd){grid-column:1/-1}
.cats li:last-child:nth-child(odd) a{display:flex;align-items:center}
.cats li:last-child:nth-child(odd) svg{width:calc(50% - 8px)}
.cats li:last-child:nth-child(odd) b{flex:1;padding:12px 16px}
.alist{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.alist a{display:flex;flex-direction:column;height:100%;border-radius:var(--r);overflow:hidden;border:1px solid var(--color-border);background:var(--color-surface);text-decoration:none;color:inherit;transition:box-shadow .2s var(--ease),transform .2s var(--ease)}
.alist a:hover{box-shadow:var(--shadow-hover);transform:translateY(-3px)}
.alist svg{display:block;width:100%;aspect-ratio:16/9;flex:none}
.alist .x{padding:16px 20px 20px;min-width:0}
.alist b{display:block;font-size:17px;font-weight:700;line-height:1.5}
.alist a:hover b{color:var(--color-action)}
.alist .x span{margin-top:6px;font-size:15px;line-height:1.6;color:var(--color-muted-text);display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}
.alist.row{grid-template-columns:repeat(2,1fr)}
.alist.row a{flex-direction:row;align-items:stretch}
.alist.row svg{width:136px;aspect-ratio:auto;height:auto;min-height:124px}
.alist.row .x{align-self:center;padding:14px 20px}
.alist.tile a{flex-direction:row;align-items:stretch}
.alist.tile svg{width:112px;aspect-ratio:auto;height:auto;min-height:112px}
.alist.tile .x{align-self:center;padding:12px 16px}
.alist.tile b{font-size:16px}
.start-box{margin:0 0 8px;padding:clamp(20px,2.6vw,32px);border-radius:20px;background:var(--color-ink);color:#fff}
.start-h{font-size:clamp(19px,1.7vw,24px);font-weight:750;margin:0 0 18px}
.start{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.start a{display:flex;gap:14px;align-items:flex-start;height:100%;padding:18px 20px;border-radius:14px;background:var(--color-ink-3);color:#fff;text-decoration:none;transition:background .2s var(--ease)}
.start a:hover{background:#314252}
.start .n{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--color-action);font-weight:800}
.start b{display:block;font-size:14px;color:#FFB38A}
.start em{display:block;font-style:normal;font-weight:650;line-height:1.5;margin-top:2px}
.hub-faq{margin-top:clamp(32px,4vw,48px)}
.faq .a .tlink{min-height:0;padding-top:6px}
.cat-btns{display:flex;flex-wrap:wrap;gap:12px}
@media (max-width:1023px){.start{grid-template-columns:1fr}.alist,.alist.tile{grid-template-columns:repeat(2,1fr)}}
@media (max-width:767px){
  .cat-btns .btn{flex:1 1 auto}
  .cats{gap:12px}.cats b{padding:10px 12px 12px;font-size:14.5px}.cats b .arr{display:none}
  .alist,.alist.row,.alist.tile{grid-template-columns:1fr;gap:12px}
  .alist a{flex-direction:row;align-items:stretch}
  .alist svg,.alist.row svg,.alist.tile svg{width:104px;aspect-ratio:auto;height:auto;min-height:104px}
  .alist .x,.alist.row .x,.alist.tile .x{align-self:center;padding:12px 14px}
  .alist b,.alist.tile b{font-size:16px}
  .alist .x span{display:none}
}
'''


def render(lang):
    c, h = C[lang], H.T[lang]
    groups, start, faqs = live_hub(lang)
    order = [k for k in ('ai-search', 'web', 'software', 'ai-apps') if any(g[0] == k and g[2] for g in groups)]

    # hero: the categories as picture tiles (they replace the chip row under the hero)
    cover = {'ai-search': 'what-is-geo', 'web': 'page-design', 'software': 'development-process', 'ai-apps': 'line-ai/guide'}
    tiles = ''.join(f'<li><a href="#{k}">{art("/" + cover[k] + "/", k)}<b>{c["cats"][k][0]} <span class="arr" aria-hidden="true">↓</span></b></a></li>' for k in order)
    cats = f'<nav aria-label="{c["filter"]}"><ul class="cats">{tiles}</ul></nav>'

    arts = ''.join(f'<li><a class="art" href="{url(lang, hr)}"><img src="{IMG}/ai-search/{k}-sm.webp" srcset="{IMG}/ai-search/{k}-sm.webp 800w, {IMG}/ai-search/{k}.webp 1600w" sizes="(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 400px" width="800" height="420" alt="{alt}" loading="lazy" decoding="async">'
                   f'<div class="body"><p class="meta"><b>{cat}</b><time datetime="{iso}">{dt}</time></p><h3>{tt}</h3></div></a></li>'
                   for cat, tt, hr, k, iso, dt, alt in h['arts'])
    featured = section('featured', c['feat_h2'], f'<ul class="ins-grid rv">{arts}</ul>')

    def alist(items, k, kind):
        def card(u, t, d):
            d = '' if kind == 'tile' else f'<span>{esc(d)}</span>'
            return f'<li><a href="{preview(u)}">{art(u, k)}<div class="x"><b>{esc(t)}</b>{d}</div></a></li>'
        return f'<ul class="alist {kind} rv">' + ''.join(card(*i) for i in items) + '</ul>'

    secs = []
    for i, k in enumerate(order):
        gs = [g for g in groups if g[0] == k]
        multi = len(gs) > 1
        inner = ''
        if k == 'ai-search' and start and c['start_h']:
            inner += f'<div class="start-box rv"><h3 class="start-h">{c["start_h"]}</h3><ol class="start">' + ''.join(
                f'<li><a href="{preview(u)}"><span class="n">{n + 1}</span><span><b>{_text(b)}</b><em>{_text(s)}</em></span></a></li>' for n, (u, b, s) in enumerate(start)) + '</ol></div>'
        for n, (_, name, items) in enumerate(gs):
            inner += (f'<h3 class="grp-h" id="{k}-{n + 1}">{esc(name)}</h3>' if multi else '')
            inner += alist(items, k, LAYOUT.get(name, 'row' if k == 'ai-search' or len(items) < 3 else 'pic'))
        if k == 'ai-search' and faqs:
            shown = [(q, esc(a) + (f' {tlink(l[0], preview(l[1]))}' if l else '')) for q, a, l in faqs]
            body, _ = faq(shown)
            inner += f'<div class="hub-faq"><h3 class="grp-h">{c["faq_h"]}</h3>{body}</div>'
        foot = '<div class="cat-btns">' + ''.join(btn(l, url(lang, v), kind, arrow=True) for l, v, kind in c['cat_links'][k]) + '</div>'
        secs.append(section(k, c['cats'][k][0], inner, lede=c['cats'][k][1], muted=(i % 2 == 0), foot=foot))

    faq_ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _ in faqs]}
    all_arts = [a for k in order for g in groups if g[0] == k for a in g[2]]
    coll = {'@type': 'CollectionPage', 'name': c['h1'], 'url': BASE + href(lang, SLUG),
            'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': BASE + preview(u), 'name': t} for i, (u, t, _) in enumerate(all_arts)]}}
    sections = [featured] + secs + [dual_cta(lang)]
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumb'], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'], visual=cats,
                      sections=sections, ld=[coll] + ([faq_ld] if faqs else []), css=CSS)
