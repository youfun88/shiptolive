"""Shared renderer for /facebook-ai/ and /instagram-ai/ (zh + en) in the new design (pages/facebook_ai.py, pages/instagram_ai.py).
Done the same way as pages/line_ai.py: ALL copy, prices, the limited-time NT$699 offer (data-promo + <template data-norm>,
the countdown box with data-promo-end), the 「預約開通」 reservation buttons (data-fb-reserve) and the form are read at
build time from the live bodies scripts/v2/bodies/{zh,en}/{facebook-ai,instagram-ai}.html. Edit those, then rebuild.
Nothing is retyped here. If a pattern stops matching, the build stops and names the section.

Scripts kept: /assets/v2/x-line-sub.js (countdown + promo revert) and /assets/v2/x-fb.js (hero chat sequence, night
comparison, one-Q&A diagram, start-steps rail, and the reservation-checkout switch on [data-fb-reserve]); their styles
come from /assets/v2/x-fb.css plus the token aliases below.
Not carried over: the /instagram-ai/ mascot motion layer (x-ig-b.css / x-ig-b.js, decorative and aria-hidden). It is
built on the old layout's classes; the page shows the same text and diagrams without it.
JSON-LD and meta description: like /line-ai/, the dated limited-time clauses stay out of them (visible copy unchanged).
"""
import hashlib
import json

from common import *
from pages.ai_visibility_engine import faq_items
from pages import line_ai as LA

SUB_JS, FB_JS, FB_CSS = '/assets/v2/x-line-sub.js', '/assets/v2/x-fb.js', '/assets/v2/x-fb.css'


def _v(p):
    return hashlib.md5((HERE.parent.parent / p.lstrip('/')).read_bytes()).hexdigest()[:8]


_one, _all, _sec = LA._one, LA._all, LA._sec


def _fix(h):
    h = LA._fix(h)
    return h.replace('class="pill cta-ghost"', 'class="btn btn-ghost"').replace('class="pill"', 'class="btn btn-primary"')


CSS = LA.CSS + """
:root{--ink:#131C26;--ink2:#33404D;--ink3:#53606D;--hair:#E1E6EB;--bg2:#F4F6F8;--accent-ink:#B84C1D;--sans:var(--font);--mono:ui-monospace,SFMono-Regular,Menlo,monospace}
/* Messenger look of the hero chat (from the live all.css) */
.lc.fbm .lc-body{background:#fff}
.lc.fbm .lc-av{background:#0866ff;color:#fff}
.lc.fbm .lc-oa{background:none;color:#65686c;font-weight:500;padding:0;display:inline-flex;align-items:center;gap:6px}
.lc.fbm .lc-oa::before{content:"";width:8px;height:8px;border-radius:50%;background:#31a24c}
.lc.fbm .lc-day{background:none;color:#65686c}
.lc.fbm .lc-r small{color:#8a8d91}
.lc.fbm .lc-r.c .lc-m{background:#0084ff;color:#fff;border-radius:18px 18px 4px 18px}
.lc.fbm .lc-r.a .lc-m{background:#f0f2f5;border-radius:18px 18px 18px 4px}
.lc.fbm .lc-note{color:#0064d1;background:#e7f3ff;display:inline-flex;align-items:center;gap:6px}
.lc-note svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.lc.fbm .lc-in{display:flex;align-items:center;gap:10px}
.lc.fbm .lc-in span{flex:1;background:#f0f2f5;color:#65686c;border-radius:999px;padding:6px 12px}
.lc.fbm .lc-in svg{width:24px;height:24px;fill:#0084ff;flex:none}
.lc .lc-ph{display:block}
/* night comparison on the dark band */
.fb-col{background:rgba(255,255,255,.04);border-color:var(--on-dark-border)}
.fb-col.yes{border-color:rgba(255,179,138,.5)}
.fb-col.yes h3,.fb-col.yes .fb-sum b{color:#FFB38A}
.fb-col.yes .fb-tl li::before{background:#FFB38A}
.fb-tl p{color:#E9EEF3}
.fb-cmp figcaption{color:var(--on-dark-muted)}
/* lists next to a heading (why / setup / rule / process) */
.mx-split{display:grid;grid-template-columns:5fr 7fr;gap:clamp(32px,5vw,72px);align-items:start}
.mx-split .lede{margin-top:14px}
.mx-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
.mx-list li{padding:20px 22px;border-radius:var(--r);background:var(--color-surface);border:1px solid var(--color-border)}
.mx-list b{display:block;font-size:18px;font-weight:750;line-height:1.4}
.mx-list p{margin-top:6px;font-size:15.5px;line-height:1.7;color:var(--color-muted-text)}
.sec.ink .mx-list li{background:rgba(255,255,255,.05);border-color:var(--on-dark-border)}
.sec.ink .mx-list p{color:var(--on-dark-muted)}
.sec.ink .lede{color:var(--on-dark-muted)}
.mx-list.fb-steps li{padding-left:56px}
.mx-list.fb-steps li::before{left:22px}
.mx-list.fb-steps li::after{left:28.25px}
.fb-hub{max-width:460px}
.fb-video{max-width:1000px}
/* Instagram: one Q&A feeding LINE, Facebook and Instagram (sample data) */
.igb-hub{margin:30px 0 0;max-width:460px}
.igb-hub-in{display:grid;gap:0}
.igb-chs{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.igb-ch{min-width:0;display:grid;justify-items:start;gap:6px;padding:12px;border-radius:14px;background:#fff;border:1px solid var(--color-border)}
.igb-ico{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#06C755}
.igb-ch.fb .igb-ico{background:#0866FF}
.igb-ch.ig .igb-ico{background:linear-gradient(45deg,#f58529,#dd2a7b 50%,#8134af)}
.igb-ico svg{width:16px;height:16px}
.igb-ch em{font-style:normal;font-size:12.5px;font-weight:700}
.igb-ch p{font-size:13px;line-height:1.45;padding:6px 10px;border-radius:12px;background:var(--color-muted-surface);overflow-wrap:anywhere}
.igb-wires{display:block;width:100%;height:56px}
.igb-wires path{fill:none;stroke:#C9D2DB;stroke-width:1.5;stroke-dasharray:5 7;vector-effect:non-scaling-stroke}
.igb-wires .p{display:none}
.igb-hub .fb-src{justify-self:center}
.igb-hub figcaption{margin-top:12px;font-size:13px;color:var(--color-muted-text)}
/* Instagram look of the hero chat (x-fb.css .igm needs these base pieces) */
.lc.fbm.igm .lc-av{color:#fff}
/* pricing: one plan */
#pricing .la-plans{grid-template-columns:minmax(0,1fr);max-width:720px}
#pricing .la-plans > p{grid-column:auto}
.mx-other{margin-top:22px;font-size:15.5px;line-height:1.9;color:var(--color-muted-text)}
@media (max-width:1023px){.mx-split{grid-template-columns:1fr}}
@media (max-width:520px){.igb-chs{grid-template-columns:1fr}}
"""


def render(lang, slug, name, parent_crumb=True):
    meta = V2A.parse(HERE.parent / 'v2' / 'bodies' / lang / f'{name}.html')
    body, zh, t = meta['body'], lang == 'zh', NAV[lang]
    u = lambda v: preview(v)

    # ---- hero
    hero = body.split('</section>', 1)[0]
    h1t = strip_tags(_one(r'<h1[^>]*>(.*?)</h1>', hero, 'hero H1'))
    a, sep, b = h1t.partition('＋' if zh else ' + ')
    h1 = (f'<span class="nb">{a}</span>{"" if zh else " "}<span class="nb">{sep.strip()}{"" if zh else " "}{b.strip()}</span>' if sep else h1t)
    sub = _one(r'<p class="sub2">(.*?)</p>', hero, 'hero sub-line')
    lede = _one(r'<p class="lede">(.*?)</p>', hero, 'hero lede')
    (u1, l1), (u2, l2) = _all(r'<a class="pill[^"]*" href="([^"]+)"[^>]*>(.*?)(?:\s*<span class="arr".*?</span>)?</a>', hero, 'hero buttons')[:2]
    reserve_hero = 'data-fb-reserve' in re.search(r'<a class="pill orange"[^>]*>', hero).group(0)
    promo = _one(r'(<p class="la-from".*?</p>(?:<template data-norm>.*?</template>)?)', hero, 'hero price line')
    notes = re.findall(r'<p class="la-note">(.*?)</p>', hero, re.S)
    hero_extra = _fix(promo) + ''.join(f'<p class="hnote">{n}</p>' for n in notes)
    fig = re.search(r'<figure class="(lc [^"]*)"\s+aria-label="([^"]+)">(.*?)</figure>', hero, re.S)
    if not fig:
        raise SystemExit(f'{name}: hero chat not found')
    fcls, flab, finner = fig.groups()
    fcls = fcls.replace(' rv', '')
    ph = _one(r'(<div class="lc-ph".*</div>)\s*<figcaption>', finner, 'hero chat')
    hero_cap = _one(r'<figcaption>(.*?)</figcaption>', finner, 'hero chat caption')
    hero_vis = f'<div class="{fcls}" role="img" aria-label="{flab}">{ph}</div>'

    sections = []
    ids = re.findall(r'<section[^>]*\bid="([^"]+)"', body)
    for sid in ids:
        s = _sec(body, sid)
        if sid == 'video':
            vid = (f'<figure class="vid fb-video rv">{_one(r"(<video.*?</video>)", s, "video")}'
                   f'<figcaption>{_one(r"<figcaption>(.*?)</figcaption>", s, "video caption")}</figcaption></figure>')
            sections.append(section('video', _one(r'<h2[^>]*>(.*?)</h2>', s, 'video H2'), vid, lede=_one(r'<p class="lede">(.*?)</p>', s, 'video lede')))
        elif sid == 'night':
            h2 = _one(r'<h2[^>]*>(.*?)</h2>', s, 'night H2')
            ld_ = _one(r'<p class="lede">(.*?)</p>', s, 'night lede')
            cmp_ = _one(r'(<figure class="fb-cmp".*?</figure>)', s, 'night comparison')
            sections.append(f'''<section class="sec dark ink" id="night" aria-labelledby="night-h">
  <div class="wrap">
    {sec_head(h2, 'night-h', ld_)}
    {cmp_}
  </div>
</section>''')
        elif sid == 'items':
            h2 = _one(r'<h2[^>]*>(.*?)</h2>', s, 'items H2')
            its = _all(r'<li[^>]*>(?:<span class="igb-vig[^"]*"[^>]*></span>)?(?:<div class="igb-fc-t">)?<b>(.*?)</b><p>(.*?)</p>', s, 'items')
            sections.append(section('items', h2, cap_grid([dict(h=hh, p=pp) for hh, pp in its]), muted=True))
        elif sid in ('process', 'why', 'setup', 'rule'):
            h2 = _one(r'<h2[^>]*>(.*?)</h2>', s, f'{sid} H2')
            ld_ = _one(r'<p class="lede">(.*?)</p>', s, f'{sid} lede')
            fg = re.search(r'(<figure class="(?:fb-hub|igb-hub)[^"]*".*?</figure>)', s, re.S)
            figh = fg.group(1).replace(' igb-loop', '') if fg else ''
            ulm = re.search(r'<ul class="why-list([^"]*)">(.*?)</ul>\s*</div>\s*$', s, re.S)
            if not ulm:
                raise SystemExit(f'{name}: #{sid} list not found')
            steps_cls = ' fb-steps' if 'fb-steps' in ulm.group(1) else ''
            lis = ''.join(f'<li><b>{bb}</b><p>{pp}</p></li>' for bb, pp in _all(r'<li><b>(.*?)</b><p>(.*?)</p></li>', ulm.group(2), f'{sid} items'))
            dark = 'sec dark' in re.search(r'<section[^>]*\bid="%s"' % sid, body).group(0)
            sections.append(f'''<section class="sec{" dark ink" if dark else (" muted" if sid in ("why",) else "")}" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap mx-split">
    <div class="rv"><h2 class="h2" id="{sid}-h">{h2}</h2><p class="lede">{ld_}</p>{figh}</div>
    <ul class="mx-list why-list{steps_cls}">{lis}</ul>
  </div>
</section>''')
        elif sid == 'pricing':
            p = _fix(s).replace('<div class="igb-plan-art igb-loop" aria-hidden="true"></div>', '')
            sections.append(f'<section class="sec muted" id="pricing" aria-labelledby="price-h">{p}</section>')
        elif sid == 'faq':
            items = []
            for q, ans in _all(r'<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>', s, 'FAQ items'):
                items.append((q, _fix(ans), None))
            faq_html, _ = faq_items(items)
            # JSON-LD: without the dated limited-time offer (a question only about it is left out; clauses about it are cut)
            ld_items = [(q, re.sub(r'(；|。)?[^；。]*NT\$699[^；。]*(?=[。；])', '', a_), m) for q, a_, m in items if 'NT$699' not in q]
            _, ents = faq_items(ld_items)
            sections.append(section('faq', _one(r'<h2[^>]*>(.*?)</h2>', s, 'FAQ H2'), faq_html,
                                    lede=_fix(_one(r'<p class="faq-lead rv">(.*?)</p>', s, 'FAQ lead'))))
        elif sid == 'cta':
            cta_h = _one(r'<h3 id="cta-h">(.*?)</h3>', s, 'CTA heading')
            cta_p = _one(r'</h3><p>(.*?)</p>', s, 'CTA text')
            btns = re.findall(r'<a class="pill[^"]*" href="([^"]+)"([^>]*)>(.*?)</a>', s, re.S)
            (cu1, cattr1, cl1), (cu2, _, cl2) = btns[:2]
            if cu2 == CAL:
                cl2 = FORM[lang]['book']
            cta = cta_band(cta_h, cta_p, (cl1, u(cu1)), (cl2, u(cu2)), line=line_link(lang, esc(h1t)))
            if 'data-fb-reserve' in cattr1:
                cta = cta.replace(f'<a class="btn btn-primary" href="{u(cu1)}">', f'<a class="btn btn-primary" href="{u(cu1)}" data-fb-reserve>', 1)
            other = re.search(r'<p class="wb-other rv">(.*?)</p>', s, re.S)
            if other:
                cta = cta.replace('\n  </div>\n</section>', f'\n    <p class="mx-other rv">{_fix(other.group(1))}</p>\n  </div>\n</section>', 1)
            sections.append(cta)
        elif sid == 'contact':
            sections.append(f'''<section class="sec muted" id="contact" aria-labelledby="contact-h">
  <div class="wrap">
  <div class="contact-g">
    <div class="aside rv">
      <h2 class="h2" id="contact-h">{_one(r'<h2[^>]*>(.*?)</h2>', s, 'contact H2')}</h2>
      <p class="lede">{_one(r'<p class="muted"[^>]*>(.*?)</p>', s, 'contact text')}</p>
      {_one(r'(<p class="mail">.*?</p>)', s, 'contact email')}
    </div>
    {_fix(_one(r'(<form class="form rv" data-form="project".*?</form>)', s, 'contact form'))}
  </div>
  {related(lang, ['ai-solutions', 'website', 'seo-aeo-geo'])}
  </div>
</section>''')
        else:
            raise SystemExit(f'{name}: section #{sid} has no renderer in pages/_meta_ai.py')

    # ---- JSON-LD: the live Service (offer price) with its description minus the dated clause, + FAQPage
    def nopromo(txt):
        return re.sub(r'；\d{4}/\d{1,2}/\d{1,2} 前預約[^。]*。', '。', txt)
    ld = []
    for n in meta['ld']:
        if n.get('@type') == 'Service':
            n = dict(n, description=nopromo(n.get('description', '')))
            ld.append(n)
    ld.append({'@type': 'FAQPage', 'mainEntity': ents})
    ai_name = service(lang, 'ai-solutions')[2]
    buttons = [(l1, u(u1), 'primary')] + ([line_link(lang, esc(h1t))] if zh else []) + [(l2, u(u2), 'ghost')]
    doc = inner_page(lang, slug, title=esc(meta['title']), desc=esc(nopromo(meta['description'])),
                     crumbs=[(t['n_svc'], None), (ai_name, href(lang, 'ai-solutions')), (esc(meta['crumb']), None)],
                     h1=h1, sub=sub, lede=lede, buttons=buttons, hero_extra=hero_extra, visual=hero_vis, caption=hero_cap,
                     sections=sections, ld=ld, css=CSS, og=meta.get('og'),
                     preload=(f'<link rel="stylesheet" href="{FB_CSS}?v={_v(FB_CSS)}">\n'
                              f'<script src="{SUB_JS}?v={_v(SUB_JS)}" defer></script>\n<script src="{FB_JS}?v={_v(FB_JS)}" defer></script>\n'))
    if reserve_hero:
        doc = doc.replace(f'<a class="btn btn-primary" href="{u(u1)}">', f'<a class="btn btn-primary" href="{u(u1)}" data-fb-reserve>', 1)
    return doc
