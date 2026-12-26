"""Preview copies of every article in the new layout: /new/<live path> and /en/new/<live path>.

Source: the same files the live articles are built from (scripts/v2/bodies/<zh|en>/articles/*.html, parsed by
scripts/v2/articles.py, loaded once in common.ARTICLE_SRC). The article body text is used as is; only internal links
are pointed at their preview copies (common.preview) and the table of contents moves into a side rail, as on live.
The page around it (header, hero with breadcrumb, related articles, dual CTA, footer) comes from common.py.

Output path = common.preview(live path), e.g. /ai-search/geo-cost/ -> /new/ai-search/geo-cost/,
/en/line-ai/guide/ -> /en/new/line-ai/guide/. At cutover preview() becomes the identity and this writes the real paths.

build.py calls pages(); each item is (site path, html).
"""
import datetime
import re

from common import *

T = {
 'zh': dict(published='{d} 發布', updated='{d} 更新', mins='約 {n} 分鐘', sep='・', toc='本文目錄', rel='延伸閱讀', all='所有文章'),
 'en': dict(published='Published {d}', updated='Updated {d}', mins='{n} min read', sep=' · ', toc='On this page', rel='Related reading', all='All articles'),
}

CSS = '''
.art-hero .ph-g{max-width:880px}
.art-hero h1{font-size:clamp(30px,3.6vw,46px);line-height:1.2}
:lang(en) .art-hero h1{font-size:clamp(30px,3.4vw,44px)}
.art-hero .sub{font-size:clamp(17px,1.45vw,19px);font-weight:500;line-height:1.7;color:var(--on-dark-muted);max-width:40em}
.art-hero .meta{margin-top:20px;font-size:14px;color:#9FB0C0}
.art-sec{padding:clamp(40px,5vw,64px) 0 clamp(56px,7vw,96px)}
.art-g{display:grid;grid-template-columns:minmax(0,720px);justify-content:center;gap:28px}
.art-rail details{border:1px solid var(--color-border);border-radius:var(--r-sm);background:var(--color-muted-surface);font-size:15px}
.art-rail summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;min-height:48px;padding:10px 16px;font-weight:700}
.art-rail summary::-webkit-details-marker{display:none}
.art-rail summary::after{content:"";width:8px;height:8px;border-right:2px solid var(--color-action);border-bottom:2px solid var(--color-action);transform:translateY(-2px) rotate(45deg);transition:transform .16s}
.art-rail details[open] summary::after{transform:translateY(2px) rotate(-135deg)}
.art-rail ol{margin:0;padding:0 16px 14px 34px;line-height:1.55}
.art-rail li+li{margin-top:2px}
.art-rail a{display:inline-block;padding:4px 0;color:var(--color-muted-text);text-decoration:none}
.art-rail a:hover{color:var(--color-action);text-decoration:underline;text-underline-offset:3px}
@media (min-width:1100px){
  .art-g{grid-template-columns:230px minmax(0,720px);gap:56px}
  .art-rail{position:sticky;top:calc(var(--hdr) + 24px);align-self:start;max-height:calc(100vh - var(--hdr) - 48px);overflow:auto}
  .art-rail details{background:none;border:0}
  .art-rail summary{padding:0 0 10px;min-height:0;cursor:default;font-size:13px;letter-spacing:.06em;color:var(--color-muted-text)}
  .art-rail summary::after{display:none}
  .art-rail ol{padding:0 0 0 18px;font-size:14.5px}
  .art-body-col{grid-column:2}
}
.art-body{font-size:17px;line-height:1.9;color:var(--color-text);min-width:0}
.art-body>*+*{margin-top:20px}
.art-body h2{font-size:clamp(23px,2.1vw,28px);line-height:1.35;font-weight:750;margin-top:56px}
.art-body h3{font-size:19px;line-height:1.45;font-weight:700;margin-top:32px}
.art-body h2+*,.art-body h3+*{margin-top:14px}
.art-body p,.art-body li{color:#2A3540}
.art-body strong{color:var(--color-text)}
.art-body ul,.art-body ol{padding-left:1.4em}
.art-body li+li{margin-top:8px}
.art-body a{color:var(--color-action);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.art-body a:hover{text-decoration-thickness:2px}
.art-body [id]{scroll-margin-top:calc(var(--hdr) + 16px)}
.art-body .tldr{background:var(--color-muted-surface);border-radius:var(--r);padding:20px 24px;border-left:4px solid var(--color-brand)}
.art-body .tldr>b:first-child{display:block;font-size:13px;font-weight:700;letter-spacing:.08em;color:var(--color-action)}
.art-body .tldr ul{margin:8px 0 0}
.art-body .callout{background:#FFF1EA;border-radius:var(--r);padding:20px 24px}
.art-body .callout p+p{margin-top:12px}
.art-body .c-act{margin-top:16px}
.art-body a.cbtn{display:inline-flex;align-items:center;min-height:44px;padding:10px 20px;border-radius:var(--r-pill);background:var(--color-action);color:#fff;font-weight:650;font-size:15.5px;text-decoration:none}
.art-body a.cbtn:hover{background:var(--color-action-hover)}
.art-body figure{margin:32px 0}
.art-body figure img,.art-body figure svg{width:100%;height:auto;display:block;border-radius:var(--r-sm)}
.art-body figure.art-fig img{border:1px solid var(--color-border)}
.art-body figcaption{font-size:14px;color:var(--color-muted-text);margin-top:10px;line-height:1.6}
.art-body figcaption a{color:inherit}
.art-body .dg-sc{overflow-x:auto;-webkit-overflow-scrolling:touch;border-radius:var(--r-sm)}
.art-body figure.dg svg{background:var(--color-muted-surface);min-width:600px}
.art-body .swipe{display:none;margin-top:8px;font-size:13.5px;font-weight:600;color:var(--color-muted-text)}
.art-body .tbl-sc{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--color-border);border-radius:var(--r-sm)}
.art-body table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.6}
.art-body th,.art-body td{text-align:left;vertical-align:top;padding:12px 14px;border-bottom:1px solid var(--color-border);min-width:120px}
.art-body thead th{background:var(--color-muted-surface);font-size:14px;font-weight:700;color:var(--color-muted-text)}
.art-body tbody tr:last-child>*{border-bottom:0}
.art-body td:empty{background:#FAFBFC}
.art-body .cmp-wrap table{min-width:760px}
.art-body .steps-n{list-style:none;padding:0;counter-reset:s;border-top:1px solid var(--color-border)}
.art-body .steps-n li{counter-increment:s;position:relative;margin:0;padding:16px 0 16px 50px;border-bottom:1px solid var(--color-border)}
.art-body .steps-n li::before{content:counter(s);position:absolute;left:0;top:16px;width:32px;height:32px;border-radius:50%;background:var(--color-ink);color:#fff;font-size:14px;font-weight:700;line-height:32px;text-align:center}
.art-body ul.leads{list-style:none;padding:0;border-top:1px solid var(--color-border)}
.art-body ul.leads li{margin:0;padding:14px 0;border-bottom:1px solid var(--color-border)}
.art-body blockquote{margin:24px 0;padding:0 0 0 18px;border-left:3px solid var(--color-border);color:var(--color-muted-text)}
.art-body blockquote.tpl{background:var(--color-muted-surface);border:1px solid var(--color-border);border-radius:var(--r-sm);padding:16px 20px;color:var(--color-text);font-size:16px}
.art-body .tpl-l{display:block;font-size:13px;font-weight:700;color:var(--color-action);margin-bottom:6px}
.art-body code{font-family:ui-monospace,"SF Mono",Menlo,Consolas,monospace;font-size:.88em;background:var(--color-muted-surface);border:1px solid var(--color-border);border-radius:5px;padding:1px 5px;overflow-wrap:anywhere}
.art-body pre.code{background:var(--color-ink);color:#E8EEF3;border-radius:var(--r-sm);padding:16px 18px;overflow-x:auto;font:13.5px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace;white-space:pre;tab-size:2}
.art-body pre code{background:none;border:0;padding:0;color:inherit;font:inherit;overflow-wrap:normal}
.art-body .nw{white-space:nowrap}
.art-body p.muted{color:var(--color-muted-text);font-size:15px}
.art-body .src{font-size:14px;color:var(--color-muted-text);border-top:1px solid var(--color-border);padding-top:14px;margin-top:40px}
.art-body .src a{color:var(--color-muted-text);overflow-wrap:anywhere}
.art-body .faq{max-width:none;border-top:0;margin-top:64px}
.art-body .faq h2{margin:0 0 12px}
.art-body .faq details{border-bottom:1px solid var(--color-border)}
.art-body .faq details:first-of-type{border-top:1px solid var(--color-border)}
.art-body .faq summary{font-size:17px}
.art-body .faq details>*:not(summary){margin:0 4px 18px;font-size:16px;color:var(--color-muted-text)}
.art-rel{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.art-rel.n4{grid-template-columns:repeat(2,1fr)}
.art-rel a{display:flex;flex-direction:column;height:100%;padding:20px 22px;border-radius:14px;border:1px solid var(--color-border);background:var(--color-surface);text-decoration:none;color:inherit;transition:box-shadow .2s var(--ease),transform .2s var(--ease)}
.art-rel a:hover{box-shadow:var(--shadow-hover);transform:translateY(-2px)}
.art-rel b{font-size:17px;font-weight:700;line-height:1.5}
.art-rel a:hover b{color:var(--color-action)}
.art-rel span{margin-top:8px;font-size:15px;line-height:1.65;color:var(--color-muted-text);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
@media (max-width:1023px){.art-rel,.art-rel.n4{grid-template-columns:1fr}}
@media (max-width:767px){.art-body{font-size:16.5px}.art-body .tldr,.art-body .callout{padding:16px 18px}.art-body th,.art-body td{font-size:14px}}
@media (max-width:640px){.art-body .dg-sc+.swipe{display:block}}
@media (max-width:600px){
  .art-body .tbl-sc{overflow:visible;border:0;border-radius:0}
  .art-body table.stk,.art-body table.stk tbody,.art-body table.stk tr,.art-body table.stk td,.art-body table.stk tbody th{display:block;width:auto;min-width:0}
  .art-body .cmp-wrap table.stk{min-width:0}
  .art-body table.stk thead{display:none}
  .art-body table.stk caption{display:block;text-align:left;margin-bottom:8px}
  .art-body table.stk tr{border:1px solid var(--color-border);border-radius:var(--r-sm);padding:12px 16px;background:var(--color-surface)}
  .art-body table.stk tr+tr{margin-top:12px}
  .art-body table.stk td,.art-body table.stk tbody th{padding:6px 0;border:0;font-size:15px}
  .art-body table.stk tr>:first-child{font-weight:750;font-size:16.5px;color:var(--color-text);padding:0 0 8px;margin-bottom:4px;border-bottom:1px solid var(--color-border)}
  .art-body table.stk td[data-l]::before{content:attr(data-l);display:block;font-size:13px;font-weight:700;line-height:1.5;color:var(--color-muted-text)}
  .art-body table.stk td:empty{display:none}
}
'''

# TOC rail: open on wide screens, collapsed on phones; a tap on a link closes it on phones.
JS = '''(function(){var d=document.getElementById('art-toc');if(!d)return;var mq=matchMedia('(min-width: 1100px)');function s(){d.open=mq.matches;}s();mq.addEventListener&&mq.addEventListener('change',s);
d.querySelector('summary').addEventListener('click',function(e){if(mq.matches)e.preventDefault();});d.addEventListener('click',function(e){if(e.target.tagName==='A'&&!mq.matches)d.open=false;});})();'''


SWIPE = {'zh': '左右滑動看完整圖表', 'en': 'Swipe sideways to see the whole chart'}


def _plain(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h)).strip()


def _tables(body):
    """Every article table: data-l labels from its header row on each cell (stacked cards on phones, see CSS) and a
    focusable, labelled scroll region around it for wide tables on larger screens."""
    def one(m):
        t, pre = m.group(0), body[:m.start()]
        heads = [_plain(x) for x in re.findall(r'<th[^>]*>(.*?)</th>', (re.search(r'<thead.*?</thead>', t, re.S) or [''])[0], re.S)]
        if not heads:
            return t
        def row(rm):
            cells = re.split(r'(?=<t[hd][\s>])', rm.group(1))
            out, i = [cells[0]], 0
            for c in cells[1:]:
                if i and c.startswith('<td') and i < len(heads) and heads[i] and 'data-l=' not in c[:c.index('>')]:
                    c = '<td data-l="' + heads[i].replace('"', "&quot;") + '"' + c[3:]
                out.append(c)
                i += 1
            return '<tr>' + ''.join(out) + '</tr>'
        tb = re.search(r'<tbody>.*?</tbody>', t, re.S)
        if tb:
            t = t[:tb.start()] + re.sub(r'<tr>(.*?)</tr>', row, tb.group(0), flags=re.S) + t[tb.end():]
        t = re.sub(r'(<thead>.*?)<th></th>', r'\1<td></td>', t, count=1, flags=re.S)
        t = re.sub(r'<table( class="([^"]*)")?', lambda x: f'<table class="{((x.group(2) or "") + " stk").strip()}"', t, count=1)
        cap = re.search(r'<caption[^>]*>(.*?)</caption>', t, re.S)
        hs = re.findall(r'<h[23][^>]*>(.*?)</h[23]>', pre, re.S)
        lab = _plain(cap.group(1)) if cap else (_plain(hs[-1]) if hs else heads[0])
        return f'<div class="tbl-sc" tabindex="0" role="region" aria-label="{lab.replace(chr(34), "&quot;")}">{t}</div>'
    return re.sub(r'<table\b.*?</table>', one, body, flags=re.S)


def _diagrams(body, lang):
    """Wide SVG diagrams: a focusable, labelled scroll box and a swipe hint on phones."""
    def one(m):
        lab = re.search(r'aria-label="([^"]*)"', m.group(2))
        return (f'{m.group(1)}<div class="dg-sc" tabindex="0" role="region" aria-label="{lab.group(1) if lab else SWIPE[lang]}">'
                f'{m.group(2)}</div><p class="swipe" aria-hidden="true">{SWIPE[lang]}</p>')
    return re.sub(r'(<figure class="dg">)\s*(<svg\b.*?</svg>)', one, body, flags=re.S)


def _date(lang, iso):
    d = datetime.date.fromisoformat(iso)
    return f'{d.year} 年 {d.month} 月 {d.day} 日' if lang == 'zh' else d.strftime('%b %-d, %Y')


def _links(html_text):
    """Point internal links in an article body at their preview copies (common.preview); other links unchanged."""
    return re.sub(r'href="(/[^"]*)"', lambda m: f'href="{preview(m.group(1))}"', html_text)


def _ld_urls(o):
    """Same JSON-LD, with any https://www.shiptolive.com/<path> that has a preview copy pointed at it."""
    if isinstance(o, dict):
        return {k: _ld_urls(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_ld_urls(v) for v in o]
    if isinstance(o, str) and o.startswith(BASE + '/'):
        return BASE + preview(o[len(BASE):])
    return o


def _lead(d):
    parts = re.split(r'(?<=[.?!])\s', d)
    return ' '.join(parts[:2]) if len(parts) > 1 and len(parts[0]) < 20 else parts[0]


def related(lang, a, arts):
    """Same picks as the live article (scripts/v2/articles.py): [(live url, title, summary)]."""
    sec = V2A.SECTIONS.get(a.get('section', ''), {}).get(lang)
    if lang == 'zh':
        if sec:
            return list(sec['related'])
        geo = [x for x in arts if not x.get('section') and not x['draft']]
        rel = [x for x in geo if x is not a and x.get('category') == a.get('category')][:3]
        if len(rel) < 3:
            rel += [x for x in geo if x is not a and x not in rel][:3 - len(rel)]
        return [(V2A.url_of(x), x['h1'], x.get('dek', '')) for x in rel]
    sib = [x for x in arts if x.get('section', '') == a.get('section', '') and not x['draft']]
    if a in sib:
        i = sib.index(a)
        sib = sib[i + 1:] + sib[:i]
    rows = [(V2A.url_of(x, 'en'), x['h1'], _lead(x.get('dek', ''))) for x in sib]
    return (sec['related'][:2] + rows[:2]) if sec else (rows[:3] + V2A.EN_RELATED[:1])


def render(lang, a, arts):
    t, n = T[lang], NAV[lang]
    other = 'en' if lang == 'zh' else 'zh'
    path = preview(V2A.url_of(a, lang))
    other_path = preview(a['pair']) if a.get('pair') else href(other, 'ai-search')

    # body: same text; TOC out of the flow into the rail, hero art after the first section (as live)
    body = a['body']
    toc = ''
    m = re.search(r'\s*<nav class="toc"[^>]*>.*?</nav>\s*', body, re.S)
    if m:
        body = body[:m.start()] + '\n' + body[m.end():]
        ol = re.search(r'<ol>.*?</ol>', m.group(0), re.S)
        toc = ol.group(0) if ol else ''
    if a.get('hero'):
        h2s = [x.start() for x in re.finditer(r'\n<h2 ', body)]
        if len(h2s) >= 2:
            body = body[:h2s[1]] + '\n' + V2A.hero_figure(a) + body[h2s[1]:]
    body = _diagrams(_tables(_links(body)), lang)
    rail = (f'<aside class="art-rail" aria-label="{t["toc"]}"><details id="art-toc"><summary>{t["toc"]}</summary>{toc}</details></aside>'
            if toc else '')

    meta = t['published'].format(d=_date(lang, a['date']))
    if a.get('updated') and a['updated'] != a['date']:
        meta += t['sep'] + t['updated'].format(d=_date(lang, a['updated']))
    meta += t['sep'] + t['mins'].format(n=V2A.reading_minutes(a['body']))

    hub = href(lang, 'ai-search')
    crumbs_html, crumb_ld = breadcrumb(lang, [(n['n_ins'], hub), (a['h1'], path)])
    eb = f'<p class="eyebrow">{a["category"]}</p>' if a.get('category') else ''
    hero = f'''<section class="hero dark page-hero no-vis art-hero" aria-labelledby="h1">
  <div class="wrap">
    {crumbs_html}
    <div class="ph-g">
      <div>
        {eb}<h1 id="h1">{a['h1']}</h1>
        <p class="sub">{a.get('dek', '')}</p>
        <p class="meta"><time datetime="{a.get('updated', a['date'])}">{meta}</time></p>
      </div>
    </div>
  </div>
</section>'''
    main = f'''<section class="sec art-sec">
  <div class="wrap art-g">
    {rail}
    <div class="art-body-col"><article class="art-body" aria-labelledby="h1">
{body}
    </article></div>
  </div>
</section>'''
    rows = related(lang, a, arts)
    rel = ''.join(f'<li><a href="{preview(u)}"><b>{tt}</b><span>{s}</span></a></li>' for u, tt, s in rows)
    rel_sec = section('related', t['rel'], f'<ul class="art-rel{" n4" if len(rows) == 4 else ""} rv">{rel}</ul>', muted=True, foot=tlink(t['all'], hub))

    sec = V2A.SECTIONS.get(a.get('section', ''), {}).get(lang)
    og = a.get('og') or (re.sub(r'\.svg$', '-og.png', a['hero']) if a.get('hero') else f'/assets/img/og-{lang}.png?v=1')
    article_ld = {
        '@type': 'Article', '@id': BASE + path + '#article', 'headline': a['h1'], 'description': a['description'],
        'inLanguage': n['lang'], 'datePublished': a['date'], 'dateModified': a.get('updated', a['date']),
        'image': BASE + og.split('?')[0], 'mainEntityOfPage': BASE + path, 'url': BASE + path,
        'author': {'@id': BASE + '/#yufan'}, 'publisher': {'@id': BASE + '/#org'},
        'about': [{'@id': BASE + (sec['about'] if sec else '/seo-aeo-geo/#service')}],
    }
    ld = {'@context': 'https://schema.org', '@graph': [crumb_ld, article_ld] + _ld_urls(a.get('ld', []))}
    full = hero + '\n' + main + '\n' + rel_sec + '\n' + dual_cta(lang)
    css = minify_css(read('home.css') + read('pages.css') + CSS)
    js = read('home.js') + '\n' + JS
    if 'data-promo-until=' in full:  # limited-time offer copy in the article source: hidden after the offer ends (common.PROMO_JS)
        bad = set(re.findall(r'data-promo-until="([^"]*)"', full)) - {PROMO_END}
        if bad:
            raise SystemExit(f'articles.py: {a["slug"]}: data-promo-until {bad} is not the /line-ai/ offer end {PROMO_END}')
        js += '\n' + PROMO_JS
    return path, document(lang, path=path, other_path=other_path, title=a['title'], desc=esc(a['description']), css=css,
                          body=full, js=js, ld=ld, paired=bool(a.get('pair')))


def pages(only=()):
    """(site path, html) for every published article, zh and en. only: article slugs to limit to (empty = all)."""
    for lang in LANGS:
        arts = ARTICLE_SRC[lang]
        for a in arts:
            if a['draft'] or (only and a['slug'] not in only):
                continue
            yield render(lang, a, arts)
