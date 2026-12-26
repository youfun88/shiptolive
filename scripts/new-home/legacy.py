"""Old page bodies inside the new header and footer (pages/wrapped.py uses this).

The pages that have no new-design version yet keep their body exactly as it was (every word, every id, the same
forms and scripts) and get the new <head>, header, footer, fonts, GA, stl-track.js, Clarity and booking.js.

How the two style sheets live side by side:
- The old body sits in <div class="lgc">. Its old CSS (assets/v2/all.css for v2 bodies; assets/home/*.css and the
  page's own <style> for the hand-written pages) is rewritten so every selector only matches inside .lgc
  (scope_css). `:root` / `body` rules land on .lgc itself, so the old tokens and base font apply only there.
- The new CSS (home.css + pages.css) gets `:not(.lgc *)` on every selector (exclude_css), so it styles the header,
  footer and everything around the old body, but nothing inside it. Neither layout leaks into the other.
- The old site-wide scripts (assets/v2/all.js) are not loaded: they drive the old header. Page scripts are kept
  (x-line-demo.js, the guide's contents bar, assets/home/home.js for the hand-written pages' reveal, FAQ and form).

Sources:
- v2 bodies: scripts/v2/bodies/<lang>/<slug>.html (front-matter + body), the same files scripts/v2/build.py used.
- hand-written pages (geo-guide, zh privacy, ideas, the ai-video pages): a copy of the page as it was on
  2026-12-25 in scripts/new-home/legacy/<name>.html. Edit the text there, then run build.py. Only its <title>,
  description, canonical, JSON-LD, style sheets and the part between </header> and <footer> are used.
"""
import json
import re

from common import *

REPO = HERE.parent.parent
SCOPE = '.lgc'
# classes the old scripts put on <html> (or <body>): a selector that starts with them keeps them in front of the scope
ROOT_CLASSES = {'js', 'motion', 'lnav-js', 'embed', 'igb-m', 'igb-hid', 'menu-open', 'no-js', 'is-scrolled'}
_V2_SRC = (HERE.parent / 'v2' / 'build.py').read_text()
V2_V = re.search(r"^V = '([^']+)'", _V2_SRC, re.M).group(1)
V2_CONST = {k: re.search(r"^%s = '([^']+)'" % k, _V2_SRC, re.M).group(1) for k in ('DEMO_OA_ID', 'DEMO_API')}


# ---------------------------------------------------------------- CSS rewriting
def _strip_comments(css):
    out, i, n = [], 0, len(css)
    while i < n:
        c = css[i]
        if c in '"\'':
            j = i + 1
            while j < n and css[j] != c:
                j += 2 if css[j] == '\\' else 1
            out.append(css[i:j + 1]); i = j + 1
        elif css.startswith('/*', i):
            j = css.find('*/', i + 2)
            i = n if j < 0 else j + 2
        else:
            out.append(c); i += 1
    return ''.join(out)


def _find(css, i, chars):
    """Index of the first char in chars at nesting depth 0 from i (skips strings and (...))."""
    depth, n = 0, len(css)
    while i < n:
        c = css[i]
        if c in '"\'':
            j = i + 1
            while j < n and css[j] != c:
                j += 2 if css[j] == '\\' else 1
            i = j + 1
            continue
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        elif depth == 0 and c in chars:
            return i
        i += 1
    return n


def _match(css, i):
    """css[i] == '{' -> index of the matching '}'."""
    depth, n = 0, len(css)
    while i < n:
        c = css[i]
        if c in '"\'':
            j = i + 1
            while j < n and css[j] != c:
                j += 2 if css[j] == '\\' else 1
            i = j + 1
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return n


def _split_commas(s):
    parts, depth, cur = [], 0, ''
    for c in s:
        if c in '([':
            depth += 1
        elif c in ')]':
            depth -= 1
        if c == ',' and depth == 0:
            parts.append(cur); cur = ''
        else:
            cur += c
    parts.append(cur)
    return [p.strip() for p in parts if p.strip()]


def _walk(css, fn):
    out, i, n = [], 0, len(css)
    while i < n:
        j = _find(css, i, '{;}')
        if j >= n:
            break
        prelude = css[i:j].strip()
        if css[j] == ';':
            if prelude.startswith('@import') or prelude.startswith('@charset'):
                pass  # dropped: imports are not followed
            i = j + 1
            continue
        if css[j] == '}':  # stray closing brace
            i = j + 1
            continue
        k = _match(css, j)
        block = css[j + 1:k]
        if prelude.startswith('@'):
            name = prelude.split()[0].lower() if prelude.split() else ''
            if name in ('@media', '@supports', '@container', '@layer', '@document'):
                out.append(prelude + '{' + _walk(block, fn) + '}')
            else:
                out.append(prelude + '{' + block + '}')
        elif prelude:
            sels = [fn(s) for s in _split_commas(prelude)]
            sels = [s for s in sels if s]
            if sels:
                out.append(','.join(sels) + '{' + block + '}')
        i = k + 1
    return ''.join(out)


def _first_compound(s):
    """('html.js', ' .x .y') for 'html.js .x .y'."""
    depth = 0
    for i, c in enumerate(s):
        if c in '([':
            depth += 1
        elif c in ')]':
            depth -= 1
        elif depth == 0 and c in ' >+~':
            return s[:i], s[i:]
    return s, ''


_ROOTISH = re.compile(r'(html|:root)((\.[\w-]+)|(\[[^\]]*\])|(:not\([^)]*\)))*$')
_BODYISH = re.compile(r'body((\.[\w-]+)|(\[[^\]]*\])|(:[\w-]+(\([^)]*\))?))*$')


def _scope_sel(sel):
    s = sel.strip()
    first, rest = _first_compound(s)
    r = rest.lstrip()
    if r.startswith('>'):
        r = r[1:].lstrip()
    if _ROOTISH.match(first):
        if not r:
            return SCOPE
        if r.startswith('body'):
            f2, rest2 = _first_compound(r)
            if _BODYISH.match(f2):
                return (first + ' ' if first not in ('html', ':root') else '') + SCOPE + f2[4:] + rest2
        return (first + ' ' if first not in ('html', ':root') else '') + SCOPE + ' ' + r
    if _BODYISH.match(first):
        return SCOPE + first[4:] + rest
    cls = re.findall(r'\.([\w-]+)', first)
    if cls and re.fullmatch(r'(\.[\w-]+)+', first) and all(c in ROOT_CLASSES for c in cls):
        if not r:
            return first + ' ' + SCOPE
        if r.startswith('body'):
            f2, rest2 = _first_compound(r)
            if _BODYISH.match(f2):
                return first + ' ' + SCOPE + f2[4:] + rest2
        return first + ' ' + SCOPE + ' ' + r
    return SCOPE + ' ' + s


def scope_css(css):
    """Old CSS -> the same rules, matching only inside .lgc."""
    return _walk(_strip_comments(css), _scope_sel)


_PSEUDO_EL = re.compile(r'((::?(before|after|placeholder|selection|marker|first-line|first-letter|backdrop|-webkit-[\w-]+|-moz-[\w-]+|file-selector-button))(\([^)]*\))?)+$')


def _exclude_sel(sel):
    s = sel.strip()
    if re.fullmatch(r'(html|:root|body)([.:\[][^ >+~]*)?', s):
        return s
    m = _PSEUDO_EL.search(s)
    if m:
        return s[:m.start()] + f':not({SCOPE} *)' + s[m.start():]
    return s + f':not({SCOPE} *)'


def exclude_css(css):
    """New CSS -> the same rules, never matching inside .lgc."""
    return _walk(_strip_comments(css), _exclude_sel)


def asset_css(path):
    """Text of a local stylesheet (/assets/...?v=1)."""
    p = REPO / path.split('?')[0].lstrip('/')
    return p.read_text() if p.exists() else ''


# Small fixes so the old body reads cleanly inside the new frame (inside .lgc only).
WRAP_CSS = """
.lgc{display:block;overflow-x:clip}
.lgc .rv,.lgc .rv-group>*,.lgc .ba{opacity:1!important;transform:none!important}
"""


def _new_css():
    return exclude_css(read('home.css') + read('pages.css'))


# ---------------------------------------------------------------- page
def wrap(lang, *, path, other_path, title, desc, body, old_css, ld=None, raw_ld='', js_src=(), js_inline='', extra_css='',
         body_class='', og=None, single=False, page_lang=None):
    """Whole document: new head/header/footer around the old body (in <div class="lgc">).
    old_css: the old CSS text (scoped here). raw_ld: ready <script type="application/ld+json"> tags (kept verbatim).
    js_src: script URLs loaded (defer) after the page. js_inline: ready inline <script> tags after them."""
    css = minify_css(_new_css() + scope_css(old_css) + WRAP_CSS + extra_css)
    js = read('home.js')
    cls = ('lgc ' + body_class).strip()
    inner = f'<div class="{cls}">\n{body.strip()}\n</div>'
    foot = ''.join(f'<script src="{s}" defer></script>\n' for s in js_src) + js_inline
    doc = document(lang, path=path, other_path=other_path, title=title, desc=desc, css=css, body=inner, js=js,
                   preload=raw_ld, ld=ld, og=og, single=single, foot_js=foot)
    if page_lang:  # e.g. an English page at a root path
        doc = doc.replace(f'<html lang="{NAV[lang]["lang"]}">', f'<html lang="{page_lang}">', 1)
    return doc


# ---------------------------------------------------------------- v2 bodies
def v2_meta(lang, name):
    raw = (HERE.parent / 'v2' / 'bodies' / lang / f'{name}.html').read_text()
    m = re.match(r'\s*<!--(.*?)-->\s*', raw, re.S)
    meta = {}
    for line in m.group(1).strip().splitlines():
        k, _, v = line.partition(':')
        v = v.strip()
        meta[k.strip()] = json.loads(v) if k.strip() in ('ld', 'crumbs') else v
    body = raw[m.end():]
    body = body.replace('{{DEMO_OA_ID}}', V2_CONST['DEMO_OA_ID']).replace('{{DEMO_API}}', V2_CONST['DEMO_API']).replace('{{V}}', V2_V)
    meta['body'] = body
    return meta


def files(v):
    return [f.strip() for f in (v or '').split(',') if f.strip()]


def v2_page(lang, key, name):
    """A v2 body (scripts/v2/bodies/<lang>/<name>.html) in the new frame at href(lang, key)."""
    meta = v2_meta(lang, name)
    other = 'en' if lang == 'zh' else 'zh'
    path, other_path = href(lang, key), href(other, key)
    url = BASE + path
    t = NAV[lang]
    if meta.get('crumbs'):
        crumbs = [(n, u) for n, u in meta['crumbs']]
    else:
        crumbs = [(t['home'], href(lang, 'home')), (meta.get('crumb', meta['title']), path)]
    graph = [{"@type": "WebPage", "@id": url + "#page", "url": url, "name": meta['title'], "description": meta['description'],
              "inLanguage": t['lang'], "isPartOf": {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "夏裕科技 Ship to Live"},
              "publisher": {"@id": BASE + "/#org"}}]
    if meta.get('updated'):
        graph[0]["dateModified"] = meta['updated']
    graph.append({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]})
    graph += meta.get('ld', [])
    old_css = asset_css('/assets/v2/all.css') + ''.join(asset_css(f'/assets/v2/{f}') for f in files(meta.get('css')))
    js_src = [f'/assets/v2/{f}?v={V2_V}' for f in files(meta.get('js'))]
    return wrap(lang, path=path, other_path=other_path, title=meta['title'], desc=meta['description'], body=meta['body'],
                old_css=old_css, ld={"@context": "https://schema.org", "@graph": graph}, js_src=js_src,
                og=meta.get('og'), body_class='lgc-v2')


# ---------------------------------------------------------------- hand-written pages
SKIP_SCRIPT = re.compile(r'googletagmanager|gtag\(|clarity|stl-track|booking\.js|embed=1')


def legacy_page(lang, key, src_name, single=False, other_path=None):
    """A hand-written page (scripts/new-home/legacy/<src_name>) in the new frame at href(lang, key)."""
    raw = (HERE / 'legacy' / src_name).read_text()
    head, _, rest = raw.partition('</head>')
    title = re.search(r'<title>(.*?)</title>', head, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="([^"]*)"', head).group(1)
    og = re.search(r'<meta property="og:image" content="https://www\.shiptolive\.com([^"]+)"', head)
    page_lang = re.search(r'<html[^>]*\blang="([^"]+)"', raw).group(1)
    bm = re.search(r'<body[^>]*\bclass="([^"]*)"', rest)
    body_class = bm.group(1) if bm else ''
    raw_ld = ''.join(f'<script type="application/ld+json">{m.strip()}</script>\n'
                     for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S))
    # old CSS: linked local style sheets + inline <style> blocks, in document order (head and body)
    old_css = ''
    for m in re.finditer(r'<link rel="stylesheet" href="(/assets/[^"]+)"\s*/?>|<style>(.*?)</style>', raw, re.S):
        old_css += asset_css(m.group(1)) if m.group(1) else m.group(2)
    after_hdr = rest.split('</header>', 1)[1]
    content, _, tail = after_hdr.rpartition('<footer class="foot"')
    # the page's <main> becomes a div: the new frame already has <main id="main">
    content = re.sub(r'<main\b([^>]*?)\s*id="main"([^>]*)>', r'<div class="lgc-main"\1\2>', content, count=1)
    content = re.sub(r'<div class="lgc-main"(\s*)class="([^"]*)"', r'<div class="lgc-main \2"', content, count=1)
    content = content.replace('</main>', '</div>', 1)
    content = re.sub(r'<script\b.*?</script>', '', content, flags=re.S)  # inline scripts in the body are moved after it
    scripts = [s for s in re.findall(r'<script\b[^>]*>.*?</script>', after_hdr, re.S) if 'ld+json' not in s]
    js_src, js_inline = [], ''
    for s in scripts:
        if SKIP_SCRIPT.search(s):
            continue
        m = re.match(r'<script\b[^>]*\bsrc="([^"]+)"', s)
        if m:
            js_src.append(m.group(1))
        else:
            js_inline += s + '\n'
    path = href(lang, key)
    if other_path is None:
        other_path = href('en' if lang == 'zh' else 'zh', key)
    return wrap(lang, path=path, other_path=other_path, title=title, desc=desc, body=content, old_css=old_css, raw_ld=raw_ld,
                js_src=js_src, js_inline=js_inline, body_class=body_class, og=og.group(1) if og else None, single=single,
                page_lang=page_lang if page_lang != NAV[lang]['lang'] else None)
