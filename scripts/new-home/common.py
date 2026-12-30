"""Shared pieces for the redesign preview (/new/ and /en/new/): routes, icons, site-wide labels, header, footer,
<head>, components and the inner_page() renderer. Page modules import from here; see PAGES.md.

Page copy does NOT live here. The only text in this file is site-wide UI: nav/footer labels (NAV), the six services
(SERVICES, also used by the home cards and the nav) and the project form labels (FORM).
"""
import html, json, os, pathlib, re

HERE = pathlib.Path(__file__).parent
BASE = 'https://www.shiptolive.com'
IMG = '/assets/v2/img'
W = IMG + '/work'
CAL = 'https://calendly.com/yufansapp/20min'
LINE_URL = 'https://line.me/R/ti/p/@shiptolive'
FB_URL = 'https://www.facebook.com/profile.php?id=61596770232687'
IG_URL = 'https://www.instagram.com/shiptolive_tw/'
LI_URL = 'https://www.linkedin.com/company/shiptolive/'
TALLY_URL = 'https://www.tallybillable.com/'
TADAPOP_URL = 'https://tadapop.app/'
LANGS = ('zh', 'en')

# ---------------------------------------------------------------- build mode
# preview (default before cutover): pages live under /new/ and /en/new/, noindex, nofollow.
# live (cutover): the same pages at the real paths (/, /software/, /en/about/ ...), indexable.
# build.py --live / --preview sets STL_BUILD_MODE; without it the mode follows the LIVE marker file next to this
# module, which scripts/new-home/cutover.py writes at cutover. See content/CUTOVER.md.
LIVE_MARKER = HERE / 'LIVE'
LIVE_MODE = os.environ.get('STL_BUILD_MODE', 'live' if LIVE_MARKER.exists() else 'preview') == 'live'

# Limited-time LINE AI offer (was the year-end offer; extended to 2027-01-31 on 2026-12-26) (NT$699): the same end time as the live /line-ai/ countdown, read from its data-promo-end so the
# two never disagree. Mark promo-only copy with PROMO_ATTR (data-promo-until="<end>"); PROMO_JS, added by inner_page() and
# articles.py when a page has such an element, removes it once that time has passed (or swaps in a <template data-norm>
# right after it), the same revert x-line-sub.js does for [data-promo] on /line-ai/. Keep promo text out of meta and JSON-LD.
PROMO_END = re.search(r'data-promo-end="([^"]+)"', (HERE.parent / 'v2' / 'bodies' / 'zh' / 'line-ai.html').read_text()).group(1)
PROMO_ATTR = f'data-promo-until="{PROMO_END}"'
PROMO_JS = ("(function(){var n=Date.now();document.querySelectorAll('[data-promo-until]').forEach(function(e){"
            "var end=Date.parse(e.getAttribute('data-promo-until'));if(isNaN(end)||n<end)return;var t=e.nextElementSibling;"
            "if(t&&t.tagName==='TEMPLATE'&&t.hasAttribute('data-norm')){e.parentNode.replaceChild(document.importNode(t.content,true),e);t.parentNode.removeChild(t);}"
            "else e.parentNode.removeChild(e);});})();")

# ---------------------------------------------------------------- routes
# Every internal link goes through href(lang, key). Keys in NEW are preview pages (/new/... and /en/new/...);
# keys in LIVE are live paths: they stay on the live page unless the preview has a copy (articles, see preview() below),
# then href() returns the copy. A page module's SLUG must be a key in NEW.
NEW = {
    'home': '', 'software': 'software/', 'website': 'website/', 'crm': 'crm/', 'system-integration': 'system-integration/',
    'ai-solutions': 'ai-solutions/', 'seo-aeo-geo': 'seo-aeo-geo/', 'ai-visibility-engine': 'ai-visibility-engine/',
    'products': 'products/', 'case-studies': 'case-studies/', 'about': 'about/', 'ai-search': 'insights/',
    'seo': 'seo/',  # SEO service page (pages/seo.py); /seo-aeo-geo/ stays the AI SEO page
    'line-ai': 'line-ai/',  # LINE AI product page (pages/line_ai.py); its articles (/line-ai/guide/ ...) stay article copies
    # Ported from the old layouts on 2026-12-25 (after the cutover): full new-design pages ...
    'facebook-ai': 'facebook-ai/', 'instagram-ai': 'instagram-ai/',  # pages/facebook_ai.py, pages/instagram_ai.py
    # ... and old bodies shown unchanged inside the new header and footer (pages/wrapped.py, legacy.py)
    'privacy': 'privacy/', 'geo-guide': 'geo-guide/',
    'line-demo': 'line-ai/demo/', 'line-terms': 'line-ai/terms/', 'line-refund': 'line-ai/refund/',
    'ideas': 'ideas/', 'ai-video-topics': 'ai-video/how-to-pick-video-topics/', 'ai-video-research': 'ai-video/tadapop-video-research/',
}
# Routes that exist in one language only (build.py writes only these languages; the page has no twin).
# ideas and the two ai-video pages are English pages at the root path (no /en/ prefix), as they always were.
NEW_LANGS = {'ideas': ('en',), 'ai-video-topics': ('en',), 'ai-video-research': ('en',)}
ROOT_PATH_EN = {'ideas', 'ai-video-topics', 'ai-video-research'}  # English pages served without the /en prefix
LIVE = {
    'qa-writing': '/line-ai/qa-writing/', 'web-design-company': '/website/web-design-company/',
    'page-design': '/website/page-design/', 'what-is-ai-seo': '/ai-search/what-is-ai-seo/',
}


# Articles: every page written by scripts/v2/articles.py (AI SEO guides under /ai-search/, LINE AI guides under /line-ai/,
# website guides under /website/) has a preview copy at the same path under /new/ (articles.py here builds them).
# The list is read from the v2 article sources, so a new article gets a preview copy and the links follow on the next build.
def _load_v2_articles():
    import importlib.util
    spec = importlib.util.spec_from_file_location('v2_articles', HERE.parent / 'v2' / 'articles.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


V2A = _load_v2_articles()
ARTICLE_SRC = {lang: sorted((V2A.parse(f) for f in (HERE.parent / 'v2' / 'bodies' / lang / 'articles').glob('*.html')),
                            key=lambda a: (a['order'], a['slug'])) for lang in ('zh', 'en')}
ARTICLE_PATHS = {V2A.url_of(a, lang) for lang, arts in ARTICLE_SRC.items() for a in arts if not a['draft']}  # live paths
LIVE_HUBS = {'/ai-search/': 'ai-search', '/en/ai-search/': 'ai-search'}  # live article hubs -> preview hub route


def preview(u):
    """Live internal URL -> its preview copy (/new/... or /en/new/...) when the preview has that page, else unchanged.
    '/ai-search/geo-cost/#price' -> '/new/ai-search/geo-cost/#price'; '/line-ai/' and '/privacy/' stay live.
    In live mode (cutover) this is the identity: the same links point at the real paths. One exception: the article list
    itself moved from /ai-search/ to /insights/ (2026-12-30); the articles under /ai-search/ kept their addresses."""
    if LIVE_MODE:
        return re.sub(r'^(/en)?/ai-search/(?=$|[#?])', r'\1/insights/', u)
    if not u.startswith('/') or u.startswith('//') or re.match(r'/(en/)?new/', u) or u.startswith('/assets/'):
        return u
    m = re.match(r'([^#?]*)(.*)', u)
    path, rest = m.group(1), m.group(2)
    lang = 'en' if path == '/en' or path.startswith('/en/') else 'zh'
    bare = path[3:] if lang == 'en' else path  # '/ai-search/geo-cost/'
    pre = '' if lang == 'zh' else '/en'
    if bare in ('', '/'):
        return href(lang, 'home') + rest
    if path in LIVE_HUBS:
        return href(lang, LIVE_HUBS[path]) + rest
    if path in ARTICLE_PATHS:
        return f'{pre}/new{bare}' + rest
    key = next((k for k, v in NEW.items() if v and '/' + v == bare), None)
    if key:
        return href(lang, key) + rest
    return u


def href(lang, key, anchor=''):
    """URL for a route key in this language. href('zh','software') -> /new/software/ ; href('en','line-ai') -> /en/line-ai/"""
    pre = '' if lang == 'zh' else '/en'
    if key == 'contact':  # project form on the preview home (S10). At cutover this becomes /#contact with everything else.
        key, anchor = 'home', anchor or 'contact'
    if key in ROOT_PATH_EN:
        pre = ''
    if key in NEW:
        u = f'{pre}/{NEW[key]}' if LIVE_MODE else f'{pre}/new/{NEW[key]}'
    elif key in LIVE:
        u = preview(pre + LIVE[key])  # article keys (qa-writing, page-design...) resolve to their /new/ copy
    else:
        raise KeyError(f'unknown route key {key!r}; add it to NEW or LIVE in common.py')
    return u + (f'#{anchor}' if anchor else '')


def url(lang, v):
    """Content-friendly link: '@key' or '@key#anchor' -> href(lang, key, anchor); '#x', 'https://...' returned as is;
    a live path ('/ai-search/geo-cost/') goes through preview(). Use '@key' in page content dicts so links follow the route map."""
    if not v.startswith('@'):
        return preview(v)
    k, _, a = v[1:].partition('#')
    return href(lang, k, a)


# ---------------------------------------------------------------- icons
MARK = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="20" y="16" width="38" height="12" rx="6" fill="currentColor"/><rect x="6" y="36" width="31" height="12" rx="6" fill="currentColor"/><circle cx="49" cy="42" r="7.5" fill="#E76229"/></svg>'
CARET = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARR = '<span class="arr" aria-hidden="true">→</span>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M7.5 12.3l3 3 6-6.3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LINE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3C6.5 3 2 6.6 2 11.1c0 4 3.6 7.4 8.4 8 .3.1.8.2.9.5.1.3.1.7 0 1l-.1.9c0 .3-.2 1 .9.5s5.9-3.5 8-6c1.5-1.6 2.2-3.2 2.2-4.9C22 6.6 17.5 3 12 3zM8.3 13.4H6.3c-.3 0-.5-.2-.5-.5V9c0-.3.2-.5.5-.5s.5.2.5.5v3.4h1.5c.3 0 .5.2.5.5s-.2.5-.5.5zm2.1-.5c0 .3-.2.5-.5.5s-.5-.2-.5-.5V9c0-.3.2-.5.5-.5s.5.2.5.5v3.9zm4.8 0c0 .2-.1.4-.3.5h-.2c-.2 0-.3-.1-.4-.2l-2-2.7v2.4c0 .3-.2.5-.5.5s-.5-.2-.5-.5V9c0-.2.1-.4.3-.5h.2c.2 0 .3.1.4.2l2 2.7V9c0-.3.2-.5.5-.5s.5.2.5.5v3.9zm3.2-2.5c.3 0 .5.2.5.5s-.2.5-.5.5h-1.5v.9h1.5c.3 0 .5.2.5.5s-.2.5-.5.5h-2c-.3 0-.5-.2-.5-.5V9c0-.3.2-.5.5-.5h2c.3 0 .5.2.5.5s-.2.5-.5.5h-1.5v.9h1.5z"/></svg>'

FB_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1z"/></svg>'
IG_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 7.2A4.8 4.8 0 1 0 12 16.8 4.8 4.8 0 0 0 12 7.2zm0 7.9a3.1 3.1 0 1 1 0-6.2 3.1 3.1 0 0 1 0 6.2zM17 5.9a1.1 1.1 0 1 0 0 2.2 1.1 1.1 0 0 0 0-2.2zM21 7.9c-.1-1.5-.4-2.9-1.5-4S17.1 2.5 15.6 2.4C14.1 2.3 9.9 2.3 8.4 2.4 6.9 2.5 5.5 2.8 4.4 3.9S3 6.4 2.9 7.9c-.1 1.5-.1 5.7 0 7.2.1 1.5.4 2.9 1.5 4s2.5 1.4 4 1.5c1.5.1 5.7.1 7.2 0 1.5-.1 2.9-.4 4-1.5s1.4-2.5 1.5-4c.1-1.5.1-5.7 0-7.2zm-2 9.4a3.1 3.1 0 0 1-1.7 1.7c-1.2.5-4.1.4-5.3.4s-4.1.1-5.3-.4A3.1 3.1 0 0 1 5 17.3c-.5-1.2-.4-4.1-.4-5.3s-.1-4.1.4-5.3A3.1 3.1 0 0 1 6.7 5c1.2-.5 4.1-.4 5.3-.4s4.1-.1 5.3.4A3.1 3.1 0 0 1 19 6.7c.5 1.2.4 4.1.4 5.3s.1 4.1-.4 5.3z"/></svg>'
LI_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3V9.5zm7 0h3.8v1.6h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6.1V21h-4v-5.1c0-1.2 0-2.8-1.7-2.8s-2 1.3-2 2.7V21h-4V9.5z"/></svg>'


def ico(d):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'


I_CODE = ico('<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5.5l-3 13"/>')
I_WEB = ico('<rect x="3" y="4.5" width="18" height="15" rx="2"/><path d="M3 9h18M6.5 6.8h.01M9 6.8h.01"/>')
I_LINK = ico('<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8 7.3l2.8 8.4M16 7.3l-2.8 8.4M8.5 6h7"/>')
I_AI = ico('<path d="M12 3.5l1.9 4.6 4.6 1.9-4.6 1.9L12 16.5l-1.9-4.6L5.5 10l4.6-1.9z"/><path d="M18.5 15.5l.8 1.9 1.9.8-1.9.8-.8 1.9-.8-1.9-1.9-.8 1.9-.8z"/>')
I_RD = ico('<path d="M9 3.5h6M10 3.5v5.2L5 18a1.8 1.8 0 0 0 1.6 2.5h10.8A1.8 1.8 0 0 0 19 18l-5-9.3V3.5"/><path d="M7.5 14.5h9"/>')
I_FULL = ico('<path d="M4 7h16M4 12h16M4 17h10"/><circle cx="18.5" cy="17" r="2"/>')
I_TEAM = ico('<circle cx="8" cy="8.5" r="3"/><circle cx="16.5" cy="9.5" r="2.5"/><path d="M2.5 19.5c.6-3.3 2.9-5 5.5-5s4.9 1.7 5.5 5M14 15c.8-.6 1.6-.9 2.5-.9 2.2 0 4 1.5 4.5 4.4"/>')
I_GLOBE = ico('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.3 2.4 3.4 5.2 3.4 8.5s-1.1 6.1-3.4 8.5c-2.3-2.4-3.4-5.2-3.4-8.5S9.7 5.9 12 3.5z"/>')
I_APP = ico('<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2"/>')
I_CAL = ico('<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4M8 14h3"/>')
I_TOOL = ico('<path d="M14.5 6.5a4 4 0 0 0-5.3 5.1L4 16.8 7.2 20l5.2-5.2a4 4 0 0 0 5.1-5.3l-2.5 2.5-2.6-.7-.7-2.6z"/>')
I_DB = ico('<ellipse cx="12" cy="6" rx="7.5" ry="2.8"/><path d="M4.5 6v12c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8V6M4.5 12c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8"/>')
I_LOCK = ico('<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8.5 10.5V7.5a3.5 3.5 0 0 1 7 0v3"/>')
I_USER = ico('<circle cx="12" cy="8.5" r="3.5"/><path d="M5 20c.8-3.6 3.6-5.5 7-5.5s6.2 1.9 7 5.5"/>')
I_MOVE = ico('<path d="M4 8h13M13 4l4 4-4 4M20 16H7M11 12l-4 4 4 4"/>')
I_SEARCH = ico('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 20.5 20.5"/>')
I_LANG = ico('<path d="M4 5.5h9M8.5 3.5v2M6 5.5c.6 3 2.6 5.6 5.5 7M11 5.5c-.8 3.4-3.2 6.3-6.5 7.8"/><path d="M12.5 20.5l3.8-9 3.7 9M13.8 17.5h5"/>')
I_REFRESH = ico('<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v5h-5"/>')
I_EDIT = ico('<path d="M4 20h4.5L19 9.5 14.5 5 4 15.5z"/><path d="M12.5 7l4.5 4.5"/>')
I_TRAIN = ico('<path d="M3.5 9 12 5l8.5 4L12 13z"/><path d="M7 11v4.5c1.4 1.3 3.1 2 5 2s3.6-.7 5-2V11M20.5 9v5"/>')
I_EYE = ico('<path d="M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5S2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>')
I_COIN = ico('<circle cx="12" cy="12" r="8.5"/><path d="M14.8 9.2c-.5-.9-1.5-1.4-2.8-1.4-1.6 0-2.8.8-2.8 2.1 0 2.8 5.8 1.5 5.8 4.3 0 1.3-1.3 2.1-3 2.1-1.4 0-2.5-.6-3-1.6M12 6v1.8M12 16.3V18"/>')
I_CODEBASE = ico('<path d="M5 4.5h10l4 4v11H5z"/><path d="M15 4.5v4h4M9.5 12l-2 2 2 2M14.5 12l2 2-2 2"/>')

ICONS = {k[2:].lower(): v for k, v in dict(globals()).items() if k.startswith('I_')}  # 'code' -> I_CODE ... for content dicts

# Abstract feature visuals for services with no public screenshot (spec 2.3 allows them). No text, no data.
V_INT = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#F4F6F8"/>
<g fill="none" stroke="#C9D2DB" stroke-width="2"><path d="M86 46 C130 46 128 90 160 90"/><path d="M86 90 H160"/><path d="M86 134 C130 134 128 90 160 90"/><path d="M160 90 C192 90 190 52 234 52"/><path d="M160 90 C192 90 190 128 234 128"/></g>
<g fill="#E76229"><circle cx="118" cy="56" r="3"/><circle cx="124" cy="90" r="3"/><circle cx="200" cy="66" r="3"/></g>
<g fill="#fff" stroke="#E1E6EB"><rect x="30" y="30" width="56" height="32" rx="8"/><rect x="30" y="74" width="56" height="32" rx="8"/><rect x="30" y="118" width="56" height="32" rx="8"/><rect x="234" y="36" width="58" height="32" rx="8"/><rect x="234" y="112" width="58" height="32" rx="8"/></g>
<g fill="#9AA7B4"><rect x="40" y="43" width="30" height="6" rx="3"/><rect x="40" y="87" width="36" height="6" rx="3"/><rect x="40" y="131" width="26" height="6" rx="3"/><rect x="244" y="49" width="36" height="6" rx="3"/><rect x="244" y="125" width="30" height="6" rx="3"/></g>
<circle cx="160" cy="90" r="26" fill="#131C26"/><path d="M150 84h20M150 90h20M150 96h12" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/><circle cx="172" cy="96" r="3.5" fill="#E76229"/></svg>'''
V_AI = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#F4F6F8"/>
<g fill="none" stroke="#C9D2DB" stroke-width="2"><path d="M74 44 C120 44 120 90 150 90"/><path d="M74 90 H150"/><path d="M74 136 C120 136 120 90 150 90"/><path d="M196 90 H226"/></g>
<circle cx="56" cy="44" r="18" fill="#06C755"/><path d="M48 44h16M48 39h10" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="56" cy="90" r="18" fill="#0866FF"/><path d="M47 94l6-7 5 4 6-6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="56" cy="136" r="18" fill="#C13584"/><rect x="47" y="127" width="18" height="18" rx="5" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="56" cy="136" r="4" fill="none" stroke="#fff" stroke-width="2.2"/>
<rect x="150" y="66" width="46" height="48" rx="12" fill="#131C26"/><path d="M173 77l2.6 6.4 6.4 2.6-6.4 2.6L173 95l-2.6-6.4-6.4-2.6 6.4-2.6z" fill="#E76229"/>
<rect x="226" y="52" width="70" height="76" rx="10" fill="#fff" stroke="#E1E6EB"/>
<g fill="#C9D2DB"><rect x="238" y="66" width="46" height="6" rx="3"/><rect x="238" y="80" width="38" height="6" rx="3"/><rect x="238" y="94" width="44" height="6" rx="3"/></g>
<circle cx="244" cy="113" r="5" fill="#E3F3E8"/><path d="M241.5 113l1.8 1.8 3.4-3.6" fill="none" stroke="#2C7A4B" stroke-width="1.6" stroke-linecap="round"/><rect x="254" y="110" width="28" height="6" rx="3" fill="#E1E6EB"/></svg>'''


# ---------------------------------------------------------------- sample admin screens (home cards, Tadapop admin card)
SW_CSS = '''
.sw{position:relative;height:100%}
.sw svg[data-k]{position:absolute;inset:0;opacity:0;transition:opacity .45s var(--ease)}
.sw svg.on{opacity:1}
.sw.live g[data-k]{opacity:0;transform:translateY(8px);transition:opacity .35s var(--ease),transform .35s var(--ease)}
.sw.live g.on{opacity:1;transform:none}
.sw.lt .sw-btn{color:var(--color-muted-text)}.sw.lt .sw-btn:hover{color:var(--color-text)}
.sw .gy,.sw .gx{transform-box:fill-box;transform-origin:left bottom}
@media (prefers-reduced-motion:no-preference){.sw.live svg:first-child .gy,.sw svg.on .gy{animation:sw-y .7s var(--ease) backwards}.sw svg.on .gx{animation:sw-x .9s var(--ease) backwards}}
@keyframes sw-y{from{transform:scaleY(0)}}
@keyframes sw-x{from{transform:scaleX(0)}}
.sw-btn{position:absolute;left:4px;bottom:0;min-width:44px;min-height:44px;padding:0 10px;border:0;background:none;color:#C9D2DB;font:600 13px/1 var(--font);cursor:pointer}
.sw-btn:hover{color:#fff;text-decoration:underline;text-underline-offset:4px}
.sw-btn[hidden]{display:none}
.case .vis .sw{background:#131C26}
.case .vis .sw svg,.case .vis > svg{display:block;width:100%;height:100%;background:#131C26}
.case .vis > svg.lt{background:#F4F6F8}
'''


def v_soft(label, active, stay, audit, errs, btn):
    """Software card: four admin screens in turn (daily users, do new users stay, change record, error alerts), redrawn in large type from the
    Tadapop admin at Yufan's request. Every number is invented (the real pages show users), so it always carries the demo tag.
    motion.js play() covers screen 1 with the [data-k] ones; without JS screen 1 stays."""
    def scr(k, title, note, inner):
        on = f' data-k="{k}"' if k else ''
        return (f'<svg viewBox="0 0 320 180" aria-hidden="true"{on} font-size="14" font-family="inherit"><rect width="320" height="180" fill="#131C26"/>'
                f'<text x="24" y="32" font-size="18" font-weight="700" fill="#fff">{title}</text><text x="296" y="32" text-anchor="end" font-weight="700" fill="#FF9A6B">{note}</text>{inner}</svg>')

    def bars(hs, c, c2):
        return ''.join(f'<rect class="gy" x="{24 + i * 23}" y="{138 - h}" width="17" height="{h}" rx="3" fill="{c2 if i > 8 else c}"/>' for i, h in enumerate(hs)) + '<path d="M24 138.5h272" stroke="#2A3644"/>'
    keep = ''.join(f'<text x="24" y="{y + 15}" font-weight="600" fill="#fff">{a}</text><rect x="92" y="{y}" width="150" height="20" rx="6" fill="#2A3644"/>'
                   f'<rect class="gx" x="92" y="{y}" width="{n * 1.5:g}" height="20" rx="6" fill="{c}"/><text x="296" y="{y + 16}" text-anchor="end" font-size="17" font-weight="700" fill="#fff">{n}%</text>'
                   for y, (a, n), c in zip((52, 84, 116), stay[1], ('#4FD08A', '#5B9BFF', '#FF9A6B')))

    def rows(items):
        return ''.join(f'<rect x="24" y="{y}" width="272" height="27" rx="7" fill="#1E2935"/><text x="34" y="{y + 19}" font-weight="600" fill="#fff">{a}</text>'
                       f'<rect x="220" y="{y + 3.5}" width="68" height="20" rx="10" fill="{bg}"/><text x="254" y="{y + 18}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{fg}">{b}</text>'
                       for y, (a, b, bg, fg) in zip((48, 80, 112), items))
    pause, play, replay = btn
    return (f'<div class="sw" role="group" aria-label="{label}">{scr(0, *active, bars([52, 44, 58, 50, 64, 70, 48, 60, 56, 72, 66, 82], "#35A56A", "#4FD08A"))}'
            f'{scr(1, stay[0], "", keep)}{scr(2, *audit[:2], rows(audit[2]))}{scr(3, *errs[:2], rows(errs[2]))}'
            f'<button class="sw-btn" type="button" hidden data-pause="{pause}" data-play="{play}" data-replay="{replay}">{pause}</button></div>')


SW_G, SW_O, SW_N = ('#1F4A33', '#8FE3B2'), ('#5A2E1B', '#FFB08A'), ('#2A3644', '#C9D2DB')
# Tadapop admin card on /products/, /crm/, /software/ and /case-studies/: replaces the real dashboard screenshot, which showed real user counts and small English type.
V_TADA = {
 'zh': v_soft('Tadapop 營運後台示意，四個畫面：每天多少人在用、新用戶有沒有留下來、操作紀錄、錯誤通知', ('每天多少人在用', '今天 68 人'),
              ('新用戶有沒有留下來？', [('第 1 週', 80), ('第 2 週', 65), ('第 4 週', 50)]),
              ('操作紀錄', '誰改了什麼，都查得到', [('管理員 新增一個挑戰', '10:24', *SW_N), ('客服 回覆用戶回報', '11:05', *SW_N), ('管理員 隱藏一則留言', '14:30', *SW_N)]),
              ('錯誤通知', '系統一出錯，馬上知道', [('登入失敗', '已通知', *SW_O), ('圖片上傳失敗', '已修好', *SW_G), ('App 閃退', '已修好', *SW_G)]), ('暫停', '繼續', '重播')),
 'en': v_soft('Sample Tadapop admin, four screens: daily users, whether new users stay, the change record, and error alerts', ('Users per day', '68 today'),
              ('Do new users stay?', [('Week 1', 80), ('Week 2', 65), ('Week 4', 50)]),
              ('Change record', 'Who changed what', [('Admin added a challenge', '10:24', *SW_N), ('Support replied to a user', '11:05', *SW_N), ('Admin hid a comment', '14:30', *SW_N)]),
              ('Error alerts', 'Know right away', [('Sign-in failed', 'Alerted', *SW_O), ('Image upload failed', 'Fixed', *SW_G), ('App crash', 'Fixed', *SW_G)]), ('Pause', 'Resume', 'Replay')),
}


def _still(title, note, inner, alt):
    return (f'<svg class="lt" viewBox="0 0 320 180" role="img" aria-label="{alt}" font-size="14" font-family="inherit"><rect width="320" height="180" fill="#F4F6F8"/>'
            f'<text x="24" y="32" font-size="18" font-weight="700" fill="#192630">{title}</text><text x="296" y="32" text-anchor="end" font-weight="700" fill="#A3441A">{note}</text>{inner}</svg>')


def engine_still(lang):
    """AI Visibility Engine card: how often each AI mentions you, invented numbers, demo tag needed. Replaces the dashboard screenshot, too small to read on a card."""
    rows = ''.join(f'<text x="24" y="{y + 15}" font-weight="600" fill="#192630">{a}</text><rect x="104" y="{y + 1}" width="144" height="17" rx="5" fill="#E1E6EB"/><rect x="104" y="{y + 1}" width="{n * 14.4:g}" height="17" rx="5" fill="#BC4A17"/>'
                   f'<text x="296" y="{y + 15}" text-anchor="end" font-weight="700" fill="#192630">{n}/10</text>' for y, a, n in ((48, 'ChatGPT', 7), (72, 'Claude', 6), (96, 'Gemini', 4), (120, 'Perplexity', 3)))
    alt = {'zh': '夏裕 AI 曝光引擎：ChatGPT、Claude、Gemini、Perplexity 各提到您幾次的長條圖（示意資料）', 'en': 'AI Visibility Engine: bar chart of how often ChatGPT, Claude, Gemini and Perplexity mention you (sample data)'}[lang]
    return _still(*{'zh': ('AI 提到您幾次？', '每月檢測'), 'en': ('AI mentions', 'Checked monthly')}[lang], rows, alt)


def contract_still(lang):
    """Online contract card: both parties signed, invented, demo tag needed. Replaces the screenshot, too small to read on a card."""
    title, note, a, b, ok = {'zh': ('線上簽約', '簽完自動寄出合約', '甲方', '乙方', '已簽名'), 'en': ('Sign online', 'Emailed when signed', 'Party A', 'Party B', 'Signed')}[lang]
    cards = ''.join(f'<rect x="{x}" y="48" width="131" height="91" rx="10" fill="#fff" stroke="#E1E6EB"/><text x="{x + 12}" y="70" font-weight="700" fill="#192630">{n}</text>'
                    f'<rect x="{x + 67}" y="55" width="56" height="20" rx="10" fill="#E3F3E8"/><text x="{x + 95}" y="69.5" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1F6B3E">{ok}</text>'
                    f'<path d="{sig}" transform="translate({x + 12} 90)" fill="none" stroke="#192630" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M{x + 12} 126h66" stroke="#C6D0DA"/>'
                    f'<rect x="{x + 89}" y="94" width="32" height="32" rx="3" fill="none" stroke="#C8201D" stroke-width="3"/><path d="M{x + 96} 101h7v7h-7zm11 0h7v7h-7zm-11 11h7v7h-7zm11 0h7v7h-7z" fill="#C8201D"/>'
                    for x, n, sig in ((24, a, 'M2 20C8 2 14 2 13 14s4 10 9-2 8-6 7 3 6 8 11-2 8-3 8 3 5 3 10-2'), (165, b, 'M2 8c8-6 14-4 8 6s-2 12 6 2 10-14 9-4 4 10 9 1 9-6 9 2 6 6 15-3')))
    alt = {'zh': '線上簽約：甲乙雙方都已簽名、用印（示意資料）', 'en': 'Online contract signed and stamped by both parties (sample data)'}[lang]
    return _still(title, note, cards, alt)


def why_pics(lang):
    """Four small pictures for the why-us cards (home and about), in the order of `whys`. The still state is the finished picture; .js .in plays it once (home.css)."""
    zh = lang == 'zh'
    svg = lambda k, alt, body: f'<svg class="wp wp-{k}" viewBox="0 0 280 124" role="img" aria-label="{alt}" font-family="inherit" font-weight="700">{body}</svg>'
    ink, org, grn, line = '#192630', '#BC4A17', '#1F6B3E', '#E1E6EB'
    tile = lambda i, x, name, body: (f'<g class="a t{i}"><rect x="{x}" y="14" width="80" height="96" rx="10" fill="#fff" stroke="{line}"/>{body}'
                                     f'<text x="{x + 40}" y="100" text-anchor="middle" font-size="{15 if zh or i else 14}" fill="{ink}">{name}</text></g>')
    bars = ''.join(f'<rect class="bar" x="{x}" y="{78 - h}" width="11" height="{h}" rx="3" fill="{c}"/>' for x, h, c in ((28, 18, '#F0B79C'), (44, 32, '#DE7F52'), (60, 48, org)))
    clock = f'<circle cx="140" cy="53" r="24" fill="#EAF1F8" stroke="#2F5F8F" stroke-width="3.5"/><path d="M140 53h11" stroke="#2F5F8F" stroke-width="3.5" stroke-linecap="round"/><path class="hand" d="M140 53V37" stroke="{org}" stroke-width="3.5" stroke-linecap="round"/>'
    ticks = ''.join(f'<g class="tick k{i}"><circle cx="{x}" cy="{y}" r="12" fill="#2E8B57"/><path d="M{x - 5} {y}l4 4 7-8" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>' for i, (x, y) in enumerate(((213, 38), (243, 38), (213, 67), (243, 67))))
    a = svg('own', '自家產品：AI 曝光引擎、Tally、Tadapop' if zh else 'Our own products: AI Visibility Engine, Tally and Tadapop',
            tile(0, 10, 'AI 曝光' if zh else 'AI Engine', bars) + tile(1, 100, 'Tally', clock) + tile(2, 190, 'Tadapop', ticks))
    b = svg('live', '上線的網站正常運作，之後再加上新功能' if zh else 'A live website keeps running and gets a new feature',
            f'<rect x="24" y="12" width="232" height="100" rx="10" fill="#fff" stroke="{line}"/><path d="M24 40h232" stroke="{line}"/><circle cx="40" cy="26" r="4" fill="#C6D0DA"/><circle cx="53" cy="26" r="4" fill="#C6D0DA"/>'
            f'<circle class="pulse" cx="{180 if zh else 190}" cy="26" r="5" fill="#2E8B57"/><text x="246" y="31" text-anchor="end" font-size="14" fill="{grn}">{"正常運作" if zh else "Online"}</text>'
            f'<rect x="38" y="52" width="62" height="48" rx="7" fill="#EAF1F8"/><path d="M48 68h42M48 82h28" stroke="#9DB6CE" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="110" y="54" width="130" height="44" rx="6" fill="none" stroke="#C6D0DA" stroke-width="2" stroke-dasharray="5 5"/>'
            f'<g class="drop"><rect x="108" y="52" width="134" height="48" rx="7" fill="{org}"/><text x="175" y="82" text-anchor="middle" font-size="17" fill="#fff">{"＋ 新功能" if zh else "+ New feature"}</text></g>')
    x1, x2, c0, c1, c2 = (103, 182, 62, 149, 224) if zh else (98, 196, 59, 156, 235)
    # jigsaw row: each knob sits in the next piece's notch
    c = svg('fit', '設計、軟體、AI 三塊拼圖拼在一起' if zh else 'Three jigsaw pieces fit together: design, software and AI',
            f'<g class="p2"><path d="M{x2} 30H246a10 10 0 0 1 10 10v44a10 10 0 0 1-10 10H{x2}z" fill="#2F5F8F"/><text x="{c2}" y="69" text-anchor="middle" font-size="19" fill="#fff">AI</text></g>'
            f'<g class="p1"><path d="M{x1} 30H{x2}v22a11 11 0 1 1 0 20v22H{x1}z" fill="{org}"/><text x="{c1}" y="69" text-anchor="middle" font-size="{18 if zh else 15}" fill="#fff">{"軟體" if zh else "Software"}</text></g>'
            f'<g class="p0"><path d="M34 30H{x1}v22a11 11 0 1 1 0 20v22H34a10 10 0 0 1-10-10V40a10 10 0 0 1 10-10z" fill="{ink}"/><text x="{c0}" y="69" text-anchor="middle" font-size="{18 if zh else 15}" fill="#fff">{"設計" if zh else "Design"}</text></g>'
            f'<g class="ok"><circle cx="252" cy="28" r="15" fill="#2E8B57" stroke="#F4F6F8" stroke-width="4"/><path d="M245 28l5 5 9-10" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g>')
    d = svg('talk', '中文和英文的對話：我想做一個網站。Sure, let’s talk.' if zh else 'A chat in Chinese and English: 我想做一個網站。Sure, let’s talk.',
            f'<g class="b0"><path d="M34 14h140a12 12 0 0 1 12 12v18a12 12 0 0 1-12 12H36l-14 10V26a12 12 0 0 1 12-12z" fill="#fff" stroke="{line}"/><text x="103" y="41" text-anchor="middle" font-size="16" fill="{ink}">我想做一個網站</text></g>'
            f'<g class="b1"><path d="M106 68h140a12 12 0 0 1 12 12v36l-14-8H106a12 12 0 0 1-12-12V80a12 12 0 0 1 12-12z" fill="{org}"/><text x="176" y="94" text-anchor="middle" font-size="16" fill="#fff">Sure, let’s talk.</text></g>')
    return a, b, c, d


def tada_admin(lang, still=False):
    """still: only the first screen, for a card that is itself a link (no button inside a link)."""
    if not still:
        return V_TADA[lang]
    alt = 'Tadapop 營運後台：每天多少人在用的長條圖（示意資料）' if lang == 'zh' else 'Tadapop admin: bar chart of users per day (sample data)'
    return re.search(r'<svg.*?</svg>', V_TADA[lang], re.S).group(0).replace('aria-hidden="true"', f'role="img" aria-label="{alt}"', 1)


# ---------------------------------------------------------------- site-wide labels
# The six services, same order everywhere except the header menu, see MENU_ORDER (spec 3): (route key, home card id, name, en subtitle, card text, card points)
SERVICES = {
 'zh': [
  ('software', 'svc-software', '客製化軟體開發', 'Custom Software Development', '依照企業實際需求，設計及開發管理系統、App 與商業應用軟體。', '企業管理系統・App・會員平台'),
  ('website', 'svc-web', '網站設計與數位平台', 'Web & Digital Platforms', '建立兼具品牌形象、使用體驗及商業效益的專業網站與數位平台。', '企業網站・多語系網站・會員平台'),
  ('crm', 'svc-crm', '企業系統與 CRM', 'Business Systems & CRM', '整合客戶、業務、內容及內部營運資料，提升企業管理效率。', 'CRM・CMS・營運管理後台'),
  ('system-integration', 'svc-integration', '系統整合與流程自動化', 'System Integration & Automation', '串接不同系統與資料來源，減少重複作業及人工處理流程。', 'API 串接・資料整合・工作流程'),
  ('ai-solutions', 'svc-ai', 'AI 智慧客服', 'AI Customer Support', '將 AI 技術導入企業日常營運、客戶服務及資料處理。', 'LINE AI 客服・社群客服・AI 工作流程'),
  ('seo-aeo-geo', 'svc-seo', 'AI SEO 與數位成長', 'AI SEO & Digital Growth', '提升品牌在搜尋引擎與 AI 搜尋平台中的能見度，創造更多商業機會。', 'SEO・GEO・AEO・品牌曝光'),
 ],
 'en': [
  ('software', 'svc-software', 'Custom Software Development', '', 'Build business applications, mobile apps and management systems tailored to your operations.', 'Business Systems · Apps · Membership Platforms'),
  ('website', 'svc-web', 'Web & Digital Platforms', '', 'Create websites and digital platforms that balance brand identity, usability and business goals.', 'Corporate Websites · Multilingual Sites · Member Platforms'),
  ('crm', 'svc-crm', 'Business Systems & CRM', '', 'Connect customer, sales, content and operational information to streamline business management.', 'CRM · CMS · Admin Portals'),
  ('system-integration', 'svc-integration', 'System Integration & Automation', '', 'Connect systems and data sources to reduce repetitive tasks and manual workflows.', 'APIs · Data Integration · Workflows'),
  ('ai-solutions', 'svc-ai', 'AI Customer Support', '', 'Bring AI into daily operations, customer support and data processing.', 'LINE AI Support · Social Messaging · AI Workflows'),
  ('seo-aeo-geo', 'svc-seo', 'AI SEO & Digital Growth', '', 'Improve brand visibility in traditional and AI search to support digital growth.', 'SEO · GEO · AEO · Brand Visibility'),
 ],
}


# Header menu order only (Yufan 2026-12-30: AI SEO first, AI second, website third). Home cards, footer, about page and form keep the SERVICES order.
MENU_ORDER = ('seo-aeo-geo', 'ai-solutions', 'website', 'software', 'crm', 'system-integration')


def service(lang, key):
    """(key, id, name, en, desc, pts) for one service."""
    return next(s for s in SERVICES[lang] if s[0] == key)


NAV = {
 'zh': dict(
  lang='zh-Hant', other_lab='EN', other_full='English version', other_lang='en',
  brand='夏裕科技', brand_sub='SHIP TO LIVE', home_lab='夏裕科技 首頁', skip='跳到主要內容', menu='選單', home='首頁', crumbs='頁面路徑',
  n_svc='服務與解決方案', n_prod='自主研發產品', n_case='客戶案例', n_ins='技術觀點', n_about='關於我們', n_contact='聯絡我們',
  p_engine='夏裕 AI 曝光引擎', p_engine_alt='每月檢測後台畫面（示意資料）', p_engine_s='AI 搜尋分析與品牌能見度管理平台', p_tally_s='律師與顧問的工時與請款系統', p_tada_s='社群互動的習慣養成 App', p_all='產品總覽',
  check='免費 AI 曝光檢測', other_svc='其他服務',
  f_company='夏裕科技股份有限公司 Ship to Live', f_lines=['統一編號 90173045', '總部：台北・服務台灣與歐美', '母公司：QY LLC（美國加州聖地牙哥）'],
  motto=['敢想。', '敢作。', '敢創新。'], f_svc='服務與解決方案', f_prod='自主研發產品', f_more='公司', f_contact='聯絡方式',
  f_line='LINE 官方帳號', f_book='預約免費諮詢', f_privacy='隱私權政策', f_lang='English version',
  f_ai_pages=[('line-ai', 'LINE 官方帳號＋AI 客服'), ('facebook-ai', 'Facebook 粉專＋AI 客服'), ('instagram-ai', 'Instagram＋AI 客服')], f_seo_pages=[('seo', 'SEO 優化服務')],
  f_card='電子名片', f_card_url='https://admin.shiptolive.com/card', f_hatchy='養成蛋 Hatchy（beta）', f_skills='Claude 技能商店',
  f_guide='AI SEO 指南', f_social='社群帳號', f_rush=None,
  fab='加 LINE 好友，用 LINE 聯絡我們', fab_label='LINE 問我', demo='示意資料', colon='：', new_tab='（開新分頁）',
 ),
 'en': dict(
  lang='en', other_lab='中文', other_full='中文版', other_lang='zh-Hant',
  brand='Ship to Live', brand_sub='夏裕科技 · TAIPEI', home_lab='Ship to Live home', skip='Skip to content', menu='Menu', home='Home', crumbs='Breadcrumb',
  n_svc='Services & Solutions', n_prod='Our Products', n_case='Case Studies', n_ins='Insights', n_about='About', n_contact='Contact Us',
  p_engine='AI Visibility Engine', p_engine_alt='Monthly check dashboard (sample data)', p_engine_s='AI search analytics & brand visibility platform', p_tally_s='Time tracking & billing for professionals', p_tada_s='Social habit-building app', p_all='All Products',
  check='Free AI Visibility Check', other_svc='Other services',
  f_company='Ship to Live (夏裕科技股份有限公司)', f_lines=['Taiwan tax ID 90173045', 'Headquartered in Taipei, serving Taiwan, Europe and North America', 'Parent company: QY LLC, San Diego, California'],
  motto=['Dare to think.', 'Dare to build.', 'Dare to innovate.'], f_svc='Services & Solutions', f_prod='Our Products', f_more='Company', f_contact='Contact',
  f_line='LINE Official Account', f_book='Book a free consultation', f_privacy='Privacy policy', f_lang='中文版',
  f_ai_pages=[('line-ai', 'LINE AI customer service'), ('facebook-ai', 'Facebook Page AI customer service'), ('instagram-ai', 'Instagram AI customer service')], f_seo_pages=[('seo', 'SEO services')],
  f_card='Business card', f_card_url='https://admin.shiptolive.com/card?lang=en', f_hatchy='Hatchy (kids app, beta)', f_skills='Claude skills shop (Chinese)',
  f_guide='AI search optimization guide', f_social='Social media', f_rush=('As seen on DesignRush', 'https://www.designrush.com/agency/search-engine-optimization'),
  fab='Add us on LINE to chat', fab_label='Chat on LINE', demo='Sample data', colon=': ', new_tab=' (opens in a new tab)',
 ),
}

FORM = {
 'zh': dict(name='姓名', email='Email', company='公司名稱', opt='（選填）', need='有興趣的服務', msg='需求說明',
            heard='您是怎麼找到我們的？', choose='請選擇', send='送出需求', book='預約免費諮詢', mail='也可以直接寫信：',
            heard_opts=[('google', 'Google 搜尋'), ('ai', 'ChatGPT 或其他 AI 助理'), ('referral', '朋友或客戶介紹'), ('social', '社群媒體'), ('other', '其他')],
            other='其他需求'),
 'en': dict(name='Name', email='Email', company='Company', opt='(optional)', need='What do you need?', msg='Project details',
            heard='How did you find us?', choose='Choose one', send='Send', book='Book a free consultation', mail='Or email us directly:',
            heard_opts=[('google', 'Google search'), ('ai', 'ChatGPT or another AI assistant'), ('referral', 'A friend or client'), ('social', 'Social media'), ('other', 'Somewhere else')],
            other='Something else'),
}
# `need` value per service. ai / web / software / other are the values the live forms and ?need= links already use.
NEED_VALUE = {'software': 'software', 'website': 'web', 'crm': 'crm', 'system-integration': 'integration', 'ai-solutions': 'ai-support', 'seo-aeo-geo': 'ai'}


# ---------------------------------------------------------------- small helpers
def esc(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    return re.sub('<[^>]+>', '', s)


def ext(u):
    return ' target="_blank" rel="noopener"' if u.startswith('http') else ''


def img(src, w, h, alt, cls='', lazy=True, sizes=None, srcset=None, high=False):
    a = [f'src="{src}"', f'width="{w}"', f'height="{h}"', f'alt="{alt}"']
    if srcset:
        a.append(f'srcset="{srcset}"')
    if sizes:
        a.append(f'sizes="{sizes}"')
    if cls:
        a.append(f'class="{cls}"')
    if high:
        a.append('fetchpriority="high"')
    elif lazy:
        a.append('loading="lazy"')
    a.append('decoding="async"')
    return '<img ' + ' '.join(a) + '>'


def shot(key, alt, sizes='(max-width: 767px) 92vw, 640px', big=False, **kw):
    """Real screenshot /assets/v2/img/work/<key>-card.webp (640x400) + <key>-desktop.webp (1200x750) in srcset."""
    src, wh = (f'{W}/{key}-desktop.webp', (1200, 750)) if big else (f'{W}/{key}-card.webp', (640, 400))
    return img(src, *wh, alt, srcset=f'{W}/{key}-card.webp 640w, {W}/{key}-desktop.webp 1200w', sizes=sizes, **kw)


ENGINE_BAR = {'zh': '夏裕 AI 曝光引擎', 'en': 'Ship to Live AI Visibility Engine'}  # mockup bar label (Yufan 12-25: no admin URL)
BAR_TOKEN = '@@ENGINE_BAR@@'


def frame(inner, bar=BAR_TOKEN, cls=''):
    """Browser-window frame around a screenshot. cls='w90' leaves room for a phone() overlay in the hero."""
    return f'<div class="frame{" " + cls if cls else ""}"><div class="bar" aria-hidden="true"><i></i><i></i><i></i><span>{bar}</span></div>{inner}</div>'


def phone(src, w, h, alt):
    """Phone mock overlaid on the hero frame ."""
    return f'<div class="phone">{img(src, w, h, alt, lazy=False, sizes="(max-width: 767px) 28vw, 160px")}</div>'


def minify_css(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s+', ' ', css)
    return re.sub(r'\s*([{};>])\s*', r'\1', css).replace(';}', '}')


def read(name):
    return (HERE / name).read_text()


# ---------------------------------------------------------------- header / footer / document
def header(lang, home_path, other_path):
    """Site header + phone menu. home_path = brand link, other_path = this page in the other language."""
    t, zh = NAV[lang], lang == 'zh'
    engine, products, cases, ins, about = (href(lang, k) for k in ('ai-visibility-engine', 'products', 'case-studies', 'ai-search', 'about'))
    contact, check = href(lang, 'contact'), href(lang, 'ai-visibility-engine', 'check')
    ol = t['other_lang']
    # the accessible name must contain the visible text (EN / 中文): the full name is the label when it starts with
    # the visible text, else it is added as sr-only text after the visible text
    lang_lab = (f' aria-label="{t["other_full"]}">{t["other_lab"]}' if t['other_full'].startswith(t['other_lab'])
                else f'>{t["other_lab"]}<span class="sr-only"> ({t["other_full"]})</span>')
    svc_links = ''.join(f'<a href="{href(lang, k)}">{n}<small>{en}</small></a>' if zh else f'<a href="{href(lang, k)}">{n}</a>' for k, _, n, en, _, _ in (service(lang, m) for m in MENU_ORDER))
    prod_menu = (f'<a class="m-feat" href="{engine}"><img src="{W}/eng2-card.webp" width="640" height="400" alt="{t["p_engine_alt"]}" loading="lazy" decoding="async"><span><b>{t["p_engine"]}</b><small>{t["p_engine_s"]}</small></span></a>'
                 f'<a href="{TALLY_URL}" target="_blank" rel="noopener">Tally<small>{t["p_tally_s"]}</small></a>'
                 f'<a href="{TADAPOP_URL}" target="_blank" rel="noopener">Tadapop<small>{t["p_tada_s"]}</small></a>'
                 f'<a class="m-all" href="{products}">{t["p_all"]} {ARR}</a>')
    return f'''<a class="skip" href="#main">{t['skip']}</a>
<header class="hdr" id="top">
  <div class="wrap">
    <a class="brand" href="{home_path}">{MARK}<span>{t['brand']}<span class="sr-only"> </span><small>{t['brand_sub']}</small></span><span class="sr-only"> {t['home']}</span></a>
    <nav class="nav" aria-label="{t['menu']}">
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="dd-svc">{t['n_svc']}{CARET}</button><div class="menu menu-svc" id="dd-svc">{svc_links}</div></div>
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="dd-prod">{t['n_prod']}{CARET}</button><div class="menu" id="dd-prod">{prod_menu}</div></div>
      <a href="{cases}">{t['n_case']}</a>
      <a href="{ins}">{t['n_ins']}</a>
      <a href="{about}">{t['n_about']}</a>
      <a class="lang" href="{other_path}" lang="{ol}" hreflang="{ol}"{lang_lab}</a>
      <a class="btn btn-primary" href="{contact}">{t['n_contact']}</a>
    </nav>
    <a class="m-lang" href="{other_path}" lang="{ol}" hreflang="{ol}"{lang_lab}</a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="{t['menu']}"><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav" hidden>
  <div class="grp"><button type="button" aria-expanded="false" aria-controls="m-svc">{t['n_svc']}{CARET}</button><div class="sub" id="m-svc" hidden>{svc_links}</div></div>
  <div class="grp"><button type="button" aria-expanded="false" aria-controls="m-prod">{t['n_prod']}{CARET}</button><div class="sub" id="m-prod" hidden><a class="feat" href="{engine}">{t['p_engine']}<small>{t['p_engine_s']}</small></a><a href="{TALLY_URL}" target="_blank" rel="noopener">Tally<small>{t['p_tally_s']}</small></a><a href="{TADAPOP_URL}" target="_blank" rel="noopener">Tadapop<small>{t['p_tada_s']}</small></a><a href="{products}">{t['p_all']}</a></div></div>
  <a class="row" href="{cases}">{t['n_case']}</a>
  <a class="row" href="{ins}">{t['n_ins']}</a>
  <a class="row" href="{about}">{t['n_about']}</a>
  <a class="row" href="{LINE_URL}" target="_blank" rel="noopener">{t['f_line']} @shiptolive</a>
  <div class="m-cta"><a class="btn btn-primary" href="{contact}">{t['n_contact']}</a><a class="btn btn-ghost" href="{check}">{t['check']}</a></div>
</div>'''


def footer(lang, other_path):
    t, zh = NAV[lang], lang == 'zh'
    engine, products, cases, ins, about = (href(lang, k) for k in ('ai-visibility-engine', 'products', 'case-studies', 'ai-search', 'about'))
    contact, check = href(lang, 'contact'), href(lang, 'ai-visibility-engine', 'check')
    ai_sub = ''.join(f'<a class="fsub" href="{href(lang, k)}">{n}</a>' for k, n in t['f_ai_pages'])  # live AI service pages, under AI 智慧客服
    seo_sub = ''.join(f'<a class="fsub" href="{href(lang, k)}">{n}</a>' for k, n in t['f_seo_pages'])
    fsvc = ''.join(f'<a href="{href(lang, k)}">{n}</a>' + (ai_sub if k == 'ai-solutions' else seo_sub if k == 'seo-aeo-geo' else '') for k, _, n, _, _, _ in SERVICES[lang])
    rush = f'<a href="{t["f_rush"][1]}" target="_blank" rel="noopener">{t["f_rush"][0]}</a>' if t['f_rush'] else ''  # en only, required by the DesignRush listing
    soc = (f'<span class="soc" role="group" aria-label="{t["f_social"]}"><a href="{FB_URL}" target="_blank" rel="noopener me" aria-label="Facebook">{FB_ICON}</a>'
           f'<a href="{IG_URL}" target="_blank" rel="noopener me" aria-label="Instagram">{IG_ICON}</a>'
           f'<a href="{LI_URL}" target="_blank" rel="noopener me" aria-label="LinkedIn">{LI_ICON}</a></span>')
    motto = ('' if zh else ' ').join(f'<span>{m}</span>' for m in t['motto'])
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div><span class="fb">{MARK}<span>{t['brand']}</span></span><br>{t['f_company']}<br>{'<br>'.join(t['f_lines'])}<p class="motto">{motto}</p></div>
      <nav aria-label="{t['f_svc']}"><b class="h">{t['f_svc']}</b>{fsvc}</nav>
      <nav aria-label="{t['f_prod']}"><b class="h">{t['f_prod']}</b><a href="{engine}">{t['p_engine']}</a><a href="{TALLY_URL}" target="_blank" rel="noopener">Tally</a><a href="{TADAPOP_URL}" target="_blank" rel="noopener">Tadapop</a><a href="https://admin.shiptolive.com/hatchy" rel="nofollow noopener">{t['f_hatchy']}</a><a href="https://admin.shiptolive.com/skills" target="_blank" rel="noopener">{t['f_skills']}</a><a href="{products}">{t['p_all']}</a></nav>
      <nav aria-label="{t['f_more']}"><b class="h">{t['f_more']}</b><a href="{cases}">{t['n_case']}</a><a href="{ins}">{t['n_ins']}</a><a href="{href(lang, 'geo-guide')}">{t['f_guide']}</a><a href="{about}">{t['n_about']}</a><a href="{href(lang, 'privacy')}">{t['f_privacy']}</a>{rush}</nav>
      <div class="cl"><b class="h">{t['f_contact']}</b><a href="mailto:yufan@shiptolive.com">yufan@shiptolive.com</a><a href="{LINE_URL}" target="_blank" rel="noopener">{t['f_line']} @shiptolive</a><a href="{contact}">{t['n_contact']}</a><a href="{CAL}" target="_blank" rel="noopener">{t['f_book']}</a><a href="{t['f_card_url']}">{t['f_card']}</a><a href="{check}">{t['check']}</a>{soc}</div>
    </div>
    <div class="legal"><span>© 2026 {t['f_company']}</span><a href="{other_path}" lang="{t['other_lang']}">{t['f_lang']}</a></div>
  </div>
</footer>
<aside aria-label="LINE"><a class="line-fab" href="{LINE_URL}" target="_blank" rel="noopener" aria-label="{t['fab']}">{LINE_ICON}<span class="lf-t" aria-hidden="true">{t['fab_label']}</span></a></aside>'''


# ---------------------------------------------------------------- organization JSON-LD
# Ported verbatim from scripts/v2/build.py head() (the live home's Organization node, 2026-12-22).
# Home carries the full node; inner pages point at it with ORG_REF. Keep in step with v2 until cutover.
ORG_DESC = {
    'zh': "夏裕科技（Ship to Live）總部在台北，服務台灣與歐美，提供 AI SEO（AEO／GEO）、網站建置、客製化軟體開發與 LINE 官方帳號 AI 客服，支援中文與英文。自主研發「夏裕 AI 曝光引擎」。",
    'en': "Ship to Live (夏裕科技) is a Taipei software company serving Taiwan, Europe and North America with AI search optimization (AEO/GEO), websites, custom software and LINE AI customer service, in Chinese and English. It built its own AI Visibility Engine (夏裕 AI 曝光引擎) for the AI search work.",
}


def org_ld(lang):
    """Organization node of the live site (legal name, 統編, founded 2022, parent QY LLC 2016, sameAs, offers)."""
    org = {
        "@type": "Organization", "@id": BASE + "/#org", "name": "夏裕科技股份有限公司",
        "alternateName": ["Ship to Live", "夏裕科技", "Xiayu Technology"],
        "legalName": "夏裕科技股份有限公司", "taxID": "90173045", "foundingDate": "2022", "url": BASE + "/", "email": "yufan@shiptolive.com",
        "logo": BASE + "/assets/logo/logo-512.png", "slogan": "敢想。敢作。敢創新。",
        "description": ORG_DESC[lang],
        "address": {"@type": "PostalAddress", "addressLocality": "Taipei", "addressRegion": "Taipei City", "addressCountry": "TW"},
        # Parent company (Yufan, 2026-11-27): QY LLC, San Diego, founded 2016. Matches the directory profiles (Clutch, GoodFirms, DesignRush, Sortlist).
        "parentOrganization": {"@type": "Organization", "@id": BASE + "/#entity-us", "name": "QY LLC", "legalName": "QY LLC", "foundingDate": "2016",
                               "address": {"@type": "PostalAddress", "addressLocality": "San Diego", "addressRegion": "CA", "addressCountry": "US"}},
        # Profiles of this same company elsewhere (2026-11-27). Only live ones: add GoodFirms
        # (goodfirms.co/company/ship-to-live-qy-llc) and DesignRush once approved, and LinkedIn once the company page exists.
        "sameAs": ["https://www.linkedin.com/company/shiptolive/", "https://www.crunchbase.com/organization/ship-to-live", "https://clutch.co/profile/ship-live", "https://www.sortlist.com/agency/ship-to-live",
                   "https://vocus.cc/salon/6b097db8f516c90449a786cd", "https://vocus.cc/user/6b097db8f516c90449a786ca",
                   LINE_URL, FB_URL, IG_URL],
        "areaServed": [{"@type": "Country", "name": "Taiwan"}, {"@type": "Place", "name": "Europe"}, {"@type": "Place", "name": "North America"}],
        "knowsLanguage": ["zh-Hant", "en"],
        "knowsAbout": ["Website design and development", "Search engine optimization (SEO)", "Answer engine optimization (AEO)",
                       "Generative engine optimization (GEO)", "AI search visibility", "Custom software development", "App development",
                       "Booking and membership platforms", "API and system integration", "AI workflow automation", "Multilingual websites", "LINE Official Account AI customer service"],
        "founder": {"@type": "Person", "@id": BASE + "/#yufan", "name": "Yufan Chen", "jobTitle": "Founder & CTO",
                    "sameAs": ["https://www.linkedin.com/in/yufanchen8/"]},
        "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": "yufan@shiptolive.com", "availableLanguage": ["zh-Hant", "en"],
                         "url": BASE + "/#contact"},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "夏裕科技 services", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": BASE + "/seo-aeo-geo/#service", "name": "AI SEO（AEO／GEO）",
                                                "alternateName": "AI Search Optimization (AEO/GEO)", "url": BASE + "/seo-aeo-geo/"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": BASE + "/website/#service", "name": "網站建置與數位行銷",
                                                "alternateName": "Websites and Digital Marketing", "url": BASE + "/website/"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": BASE + "/software/#service", "name": "客製化軟體開發",
                                                "alternateName": "Custom Software Development", "url": BASE + "/software/"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": BASE + "/line-ai/#service", "name": "LINE 官方帳號＋AI 24 小時客服",
                                                "alternateName": "LINE Official Account with a 24/7 AI customer service assistant", "url": BASE + "/line-ai/"}},
            {"@type": "Offer", "itemOffered": {"@type": "SoftwareApplication", "@id": BASE + "/ai-visibility-engine/#product",
                                                "name": "夏裕 AI 曝光引擎", "alternateName": "Ship to Live AI Visibility Engine",
                                                "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
                                                "url": BASE + "/ai-visibility-engine/"}},
        ]},
    }
    return org


def site_ld(lang, path, title, desc):
    """WebSite + WebPage nodes for the home, same ids as the live home."""
    return [
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "夏裕科技 Ship to Live",
         "inLanguage": ["zh-Hant", "en"], "publisher": {"@id": BASE + "/#org"}},
        {"@type": "WebPage", "@id": BASE + path + "#page", "url": BASE + path, "name": title, "description": desc,
         "inLanguage": NAV[lang]['lang'], "isPartOf": {"@id": BASE + "/#site"}, "publisher": {"@id": BASE + "/#org"}},
    ]


ORG_REF = {"@type": "Organization", "@id": BASE + "/#org", "name": "夏裕科技股份有限公司", "url": BASE + "/"}  # Service.provider on inner pages


def document(lang, *, path, other_path, title, desc, css, body, js, preload='', ld=None, paired=True, og=None, single=False, foot_js=''):
    """Full HTML document. path/other_path are site paths (e.g. /new/crm/). Preview pages are noindex, nofollow;
    live mode (cutover) drops the robots tag, as the live v2 pages do. x-default = the zh page, as on live.
    og: og:image path (default /assets/img/og-<lang>.png?v=1). single=True: a page with no twin in the other language
    (hreflang = this page + x-default; other_path is only the header language link). foot_js: extra html before </body>."""
    url = BASE + path
    zh_path, en_path = (path, other_path) if lang == 'zh' else (other_path, path)
    # paired=False / single=True: the page has no translation (other_path is just the header language link), so list
    # only itself, as the v2 pages did; pointing hreflang at another page fails the reciprocal check.
    alts = (f'<link rel="alternate" hreflang="{NAV[lang]["lang"]}" href="{url}">\n<link rel="alternate" hreflang="x-default" href="{url}">' if (single or not paired) else
            f'<link rel="alternate" hreflang="zh-Hant" href="{BASE + zh_path}">\n<link rel="alternate" hreflang="en" href="{BASE + en_path}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{BASE + zh_path}">')
    og_img = BASE + (og or f'/assets/img/og-{lang}.png?v=1')
    ld_tag = f'\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>' if ld else ''
    return f'''<!doctype html>
<html lang="{NAV[lang]['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{'' if LIVE_MODE else '<meta name="robots" content="noindex, nofollow">' + chr(10)}<link rel="canonical" href="{url}">
{alts}
<meta name="theme-color" content="#131C26">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAV[lang]['brand']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-5W92T6J80C');
addEventListener('load',function(){{setTimeout(function(){{var s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id=G-5W92T6J80C';document.head.appendChild(s);}},1500);}});</script>
<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
{preload}<style>{css}</style>
<script src="https://admin.shiptolive.com/stl-track.js" data-site="shiptolive" defer></script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zwgr2nrmix");</script>
<script>document.documentElement.classList.add('js')</script>{ld_tag}
</head>
<body>
{header(lang, href(lang, 'home'), other_path)}
<main id="main">
{body}
</main>
{footer(lang, other_path)}
<script>{js}</script>
<script src="/assets/booking.js" defer></script>
{foot_js}</body>
</html>
'''


# ---------------------------------------------------------------- components (inner pages; styles in pages.css)
# All take plain strings / lists so a page module can fill them straight from a content dict.

def breadcrumb(lang, items):
    """items after Home: [(label, url_or_None), ...]; the last one is the current page. Returns (html, BreadcrumbList).
    A crumb with no URL is shown but left out of the JSON-LD (Google needs `item` on every non-last ListItem)."""
    allitems = [(NAV[lang]['home'], href(lang, 'home'))] + list(items)
    parts = []
    for i, (lab, u) in enumerate(allitems):
        if i == len(allitems) - 1:
            parts.append(f'<li aria-current="page">{lab}</li>')
        elif u:
            parts.append(f'<li><a href="{u}">{lab}</a></li>')
        else:
            parts.append(f'<li>{lab}</li>')
    ld_items = [(lab, u) for i, (lab, u) in enumerate(allitems) if u or i == len(allitems) - 1]
    ld = {'@type': 'BreadcrumbList', 'itemListElement': [
        dict({'@type': 'ListItem', 'position': i + 1, 'name': strip_tags(lab)}, **({'item': BASE + u} if u else {}))
        for i, (lab, u) in enumerate(ld_items)]}
    return f'<nav class="crumbs" aria-label="{NAV[lang]["crumbs"]}"><ol>{"".join(parts)}</ol></nav>', ld


def sec_head(h2, hid, lede='', center=False):
    lp = f'<p class="lede">{lede}</p>' if lede else ''
    return f'<div class="sec-head{" center" if center else ""} rv"><h2 class="h2" id="{hid}">{h2}</h2>{lp}</div>'


def section(sid, h2, inner, lede='', muted=False, center=False, foot=''):
    """Standard section: one H2 (id '<sid>-h'), optional lede, content, optional footer row (buttons/links)."""
    f = f'\n    <div class="sec-foot">{foot}</div>' if foot else ''
    return f'''<section class="sec{" muted" if muted else ""}" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap">
    {sec_head(h2, sid + '-h', lede, center)}
    {inner}{f}
  </div>
</section>'''


def btn(label, u, kind='primary', arrow=None):
    """kind: primary | ghost | light. Arrow on primary buttons by default."""
    arrow = (kind != 'ghost') if arrow is None else arrow
    return f'<a class="btn btn-{kind}" href="{u}"{ext(u)}>{label}{" " + ARR if arrow else ""}</a>'


def tlink(label, u):
    return f'<a class="tlink" href="{u}"{ext(u)}>{label} {ARR}</a>'


def cap_grid(items, cols=3):
    """Capability cards. items: dicts {icon: ICONS key or '', h: title, p: text, link: (label, url) optional}.
    Cards that went through pics.pics() carry a moving picture (`pic`) in place of the icon."""
    withpic = any(it.get('pic') for it in items)
    out = []
    for it in items:
        ic = it.get('pic') or (f'<span class="ic">{ICONS[it["icon"]]}</span>' if it.get('icon') else '')
        lk = tlink(*it['link']) if it.get('link') else ''
        out.append(f'<li class="rv">{ic}<div><h3>{it["h"]}</h3><p>{it["p"]}</p>{lk}</div></li>' if withpic else f'<li>{ic}<h3>{it["h"]}</h3><p>{it["p"]}</p>{lk}</li>')
    return f'<ul class="caps pics c{cols}">{"".join(out)}</ul><p class="pics-n rv">{items[0]["pic_note"]}</p>' if withpic else f'<ul class="caps c{cols} rv">{"".join(out)}</ul>'


def check_list(items, cols=2):
    """Short check-mark points (same look as the home engine features)."""
    return f'<ul class="feats c{cols}">{"".join(f"<li>{CHECK}<span>{x}</span></li>" for x in items)}</ul>'


def split(left, right, flip=False):
    """Two columns: text left, visual right (flip=True swaps on desktop)."""
    return f'<div class="split{" flip" if flip else ""}"><div class="rv">{left}</div><div class="rv">{right}</div></div>'


def svc_card(lang, key, vis, alt='', cta=None):
    """Service card, same markup as home S03. vis = work screenshot key (e.g. 'azw') or an SVG string."""
    t = NAV[lang]
    k, sid, name, en, d, pts = service(lang, key)
    v = vis if vis.startswith('<') else shot(vis, alt, sizes='(max-width: 767px) 92vw, (max-width: 1023px) 46vw, 400px')
    en_line = f'<p class="en" lang="en">{en}</p>' if en else ''
    cta = cta or ('了解服務' if lang == 'zh' else 'Explore Service')
    return (f'<li><article class="svc"><div class="vis">{v}</div><div class="body"><h3>{name}</h3>{en_line}<p class="d">{d}</p><p class="pts">{pts}</p>'
            f'<a class="tlink" href="{href(lang, k)}" aria-label="{cta}{t["colon"]}{name}">{cta} {ARR}</a></div></article></li>')


def svc_grid(cards):
    return f'<ul class="svc-grid">{"".join(cards)}</ul>'


def prod_card(lang, name, desc, u, vis, cta, feat=False, flag='', heading=None):
    """Product card, same markup as home S04. vis = ready image html. heading overrides the <h3> (e.g. a logo)."""
    sep = NAV[lang]['colon']
    fl = f'<span class="flag">{flag}</span>' if flag else ''
    return (f'<li><article class="prod{" feat" if feat else ""}"><div class="vis">{vis}</div><div class="body"><div class="nm">{heading or f"<h3>{name}</h3>"}{fl}</div><p>{desc}</p>'
            f'<a class="tlink" href="{u}"{ext(u)} aria-label="{cta}{sep}{name}">{cta} {ARR}</a></div></article></li>')


def case_card(cat, name, desc, vis, u=None, go='', demo='', bar=None):
    """Case card, same look as home S05. Without u it is a plain card (internal systems with nothing public to open).
    bar: wrap the screenshot in a browser frame with this address."""
    tag = f'<span class="demo-tag">{demo}</span>' if demo else ''
    body = f'<div class="vis">{vis}{tag}</div><div class="body"><span class="cat">{cat}</span><h3>{name}</h3><p>{desc}</p>'
    if u:
        return f'<li><a class="case" href="{u}"{ext(u)}>{body}<span class="go">{go} {ARR}</span></div></a></li>'
    return f'<li><div class="case">{body}</div></div></li>'


def case_grid(cards, cols=3, feature_first=False):
    return f'<ul class="cases c{cols}{" feat1" if feature_first else ""} rv">{"".join(cards)}</ul>'


def steps(items):
    """Process steps, same as home S07. items: (title, en subtitle or '', text)."""
    li = ''.join(f'<li><h3>{h}{f"<span class=en lang=en>{en}</span>" if en else ""}</h3><p>{p}</p></li>' for h, en, p in items)
    return f'<ol class="steps rv">{li}</ol>'


def faq(items):
    """FAQ accordion. items: (question, answer). Returns (html, FAQPage JSON-LD)."""
    d = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for i, (q, a) in enumerate(items))
    ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': strip_tags(q),
          'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in items]}
    return f'<div class="faq rv">{d}</div>', ld


def faq_section(lang, items, sid='faq', h2=None, lede='', muted=False):
    """FAQ section. Returns (section html, FAQPage JSON-LD)."""
    body, ld = faq(items)
    return section(sid, h2 or ('常見問題' if lang == 'zh' else 'FAQ'), body, lede=lede, muted=muted), ld


def note(html_text):
    """Small aside row under a section (e.g. 'we can also connect AI...')."""
    return f'<div class="note rv">{html_text}</div>'


# ---------------------------------------------------------------- LINE entry points (2026-12-30)
# The offer is the same free check as the #check form on /ai-visibility-engine/ (same input, same report, same 1-2 business
# days), asked for on LINE instead of by form. href stays the add-friend link (a QR code on computers); on phones home.js
# swaps it for LINE's oaMessage link, which opens the chat with data-line-msg already typed in.
LINE_COPY = {
 'zh': dict(check='用 LINE 免費檢測', ask='用 LINE 直接問',
            check_msg='我想免費檢測 AI 有沒有推薦我的公司。\n公司網址：\n主要服務城市：', ask_msg='您好，我想詢問「{}」。\n我的需求：',
            h='傳 LINE，免費檢測 AI 有沒有推薦您的公司',
            p='把公司網址和主要服務城市傳給我們，我們實際詢問 ChatGPT、Gemini 等 AI，1–2 個工作天內回覆報告。不用填表，也不用先簽約。',
            pts=['AI 有沒有提到您的公司', 'AI 推薦了哪些同業', '網站最該先改哪裡'], also='不想填表？加 LINE 好友，傳公司網址和主要服務城市就可以。'),
 'en': dict(check='Free check on LINE', ask='Ask us on LINE',
            check_msg='I would like a free check of whether AI recommends my business.\nWebsite: \nMain city served: ', ask_msg='Hi, I have a question about {}.\nWhat I need: ',
            h='Message us on LINE for a free AI visibility check',
            p='Send your website and the main city you serve. We ask ChatGPT, Gemini and other AI assistants, and reply with a report within 1–2 business days.',
            pts=['Whether AI mentions your business', 'Which competitors it recommends', 'What to fix on your site first'], also='Prefer chat? Add us on LINE and send your website and the main city you serve.'),
}


QUICK_CHECK = ('1 分鐘 AI 快測', '/ai-check/')  # the instant check (standalone page, zh only); no form or prices here


def line_link(lang, topic='', cls='btn btn-line', label=''):
    """LINE button. No topic = the free AI check; topic = a service name, for a general question about that service."""
    c = LINE_COPY[lang]
    msg = c['ask_msg'].format(topic) if topic else c['check_msg']
    return (f'<a class="{cls}" href="{LINE_URL}" target="_blank" rel="noopener" data-line-msg="{esc(msg).replace(chr(10), "&#10;")}">'
            f'{LINE_ICON}{label or c["ask" if topic else "check"]}</a>')


def line_band(lang, muted=False):
    """Closing 'free AI check on LINE' block of the service pages, right above the project form."""
    c = LINE_COPY[lang]
    pts = ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in c['pts'])
    return f'''<section class="sec line-sec{" muted" if muted else ""}" id="line-check" aria-labelledby="line-check-h">
  <div class="wrap">
    <div class="line-b rv"><div><h2 id="line-check-h">{c['h']}</h2><p>{c['p']}</p></div>
    <div class="line-act"><ul>{pts}</ul>{line_link(lang)}</div></div>
  </div>
</section>'''


def cta_band(h, p, primary, secondary=None, ai=False, sid='cta', line=''):
    """Closing call to action. primary/secondary = (label, url). ai=True uses the orange AI-check style.
    line: a line_link() button, placed right after the primary."""
    b2 = f'<a class="btn btn-ghost" href="{secondary[1]}"{ext(secondary[1])}>{secondary[0]}</a>' if secondary else ''
    kind = 'btn-light' if ai else 'btn-primary'
    return f'''<section class="sec" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap">
    <div class="cta-b {"cta-ai" if ai else "cta-a"} cta-wide rv"><div><h2 id="{sid}-h">{h}</h2><p>{p}</p></div>
    <div class="btns"><a class="btn {kind}" href="{primary[1]}"{ext(primary[1])}>{primary[0]} {ARR}</a>{line}{b2}</div></div>
  </div>
</section>'''


def table(head, rows, caption=''):
    """Comparison table that stacks into cards on phones. head: column labels. rows: lists of cells; the first cell
    is the row header (may contain html, e.g. '<span class="pick">推薦</span>')."""
    th = ''.join(f'<th scope="col">{h}</th>' if h else '<td></td>' for h in head)
    body = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td data-l="{strip_tags(h)}">{c}</td>' for h, c in zip(head[1:], r[1:])) + '</tr>' for r in rows)
    cap = f'<caption class="sr-only">{caption}</caption>' if caption else ''
    return f'<div class="tbl-wrap rv"><table class="tbl">{cap}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def hub(core, core_sub, left, right, label):
    """'One system in the middle, tools around it' diagram. left/right: lists of node labels. label: accessible summary."""
    l = ''.join(f'<li>{x}</li>' for x in left)
    r = ''.join(f'<li>{x}</li>' for x in right)
    return f'<div class="hub rv" role="group" aria-label="{label}"><ul class="l">{l}</ul><div class="core">{core}<small>{core_sub}</small></div><ul class="r">{r}</ul></div>'


def related(lang, keys, label=None):
    """'Other services' strip linking to other preview pages (route keys)."""
    names = {s[0]: s[2] for s in SERVICES[lang]}
    names.update({'ai-visibility-engine': NAV[lang]['p_engine'], 'products': NAV[lang]['p_all'], 'case-studies': NAV[lang]['n_case'], 'about': NAV[lang]['n_about']})
    lab = label or NAV[lang]['other_svc']
    links = ''.join(f'<li><a href="{href(lang, k)}">{names[k]} {ARR}</a></li>' for k in keys)
    return f'<nav class="related" aria-label="{lab}"><b>{lab}</b><ul>{links}</ul></nav>'



def dual_cta(lang):
    """Home S09 pair: 有新的科技專案構想？ (-> home form) + 想知道 AI 會不會推薦您？ (-> free check). Copy lives in home.T."""
    from home import T  # late import: home imports common
    t = {**NAV[lang], **T[lang]}
    return f'''<section class="sec" id="contact-options" aria-label="{t['n_contact']}">
  <div class="wrap dual">
    <div class="cta-b cta-a rv"><h2>{t['a_h']}</h2><p>{t['a_p']}</p><a class="btn btn-primary" href="{href(lang, 'contact')}">{t['a_b']} {ARR}</a></div>
    <div class="cta-b cta-ai rv"><h2>{t['b_h']}</h2><p>{t['b_p']}</p><div class="btns"><a class="btn btn-light" href="{href(lang, 'ai-visibility-engine', 'check')}">{t['b_b']} {ARR}</a>{line_link(lang)}</div></div>
  </div>
</section>'''

def project_form(lang, h2, intro, selected, placeholder, sid='contact', extra='', muted=True, note='', links=''):
    """Project inquiry form. Same endpoint, field names and submit logic as the live forms (forms.js ->
    POST https://admin.shiptolive.com/api/contact). selected = service key preselected; its label is sent as the topic.
    extra: html under the form row, full width (e.g. a related() strip). muted: grey background.
    note: optional html paragraph(s) under the intro (e.g. the home's reply-time line). selected=None: nothing preselected.
    links: optional html right under the email line (e.g. the home's LINE button)."""
    f = FORM[lang]
    opts = ''.join(f'<label><input type="radio" name="need" value="{NEED_VALUE[k]}"{" checked" if k == selected else ""} data-label="{esc(n)}"> {n}</label>' for k, _, n, _, _, _ in SERVICES[lang])
    opts += f'<label><input type="radio" name="need" value="other"{" checked" if selected == "other" else ""} data-label="{f["other"]}"> {f["other"]}</label>'
    heard = ''.join(f'<option value="{v}">{l}</option>' for v, l in f['heard_opts'])
    return f'''<section class="sec{" muted" if muted else ""}" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap">
  <div class="contact-g">
    <div class="aside rv">
      <h2 class="h2" id="{sid}-h">{h2}</h2>
      <p class="lede">{intro}</p>{note}
      <p class="mail">{f['mail']} <a class="tlink" href="mailto:yufan@shiptolive.com">yufan@shiptolive.com</a></p>{links}
      <p><a class="btn btn-ghost" href="{CAL}" target="_blank" rel="noopener">{f['book']}</a></p>
    </div>
    <form class="form rv" data-form="project" novalidate>
      <div class="row2">
        <label class="fld"><span>{f['name']}</span><input name="name" required autocomplete="name"></label>
        <label class="fld"><span>{f['email']}</span><input name="email" type="email" required autocomplete="email" inputmode="email"></label>
      </div>
      <label class="fld"><span>{f['company']} <em>{f['opt']}</em></span><input name="company" autocomplete="organization"></label>
      <fieldset class="need"><legend>{f['need']}</legend><div class="opts">{opts}</div></fieldset>
      <label class="fld"><span>{f['msg']}</span><textarea name="message" rows="4" required placeholder="{placeholder}"></textarea></label>
      <label class="fld"><span>{f['heard']} <em>{f['opt']}</em></span><select name="heard"><option value="">{f['choose']}</option>{heard}</select></label>
      <div class="hp" aria-hidden="true"><input name="_honey" tabindex="-1" autocomplete="off"></div>
      <div class="send"><button class="btn btn-primary" type="submit">{f['send']}</button><p class="status" role="status" aria-live="polite"></p></div>
    </form>
  </div>
  {extra}
  </div>
</section>'''


def page_hero(crumbs_html, h1, en, sub, lede, buttons, visual='', caption='', eyebrow='', extra=''):
    """Inner-page hero (dark band). buttons: [(label, url, kind)]. visual: html for the right column.
    lede: a string or a list of strings (one <p class="sub2"> each). eyebrow: small line above the H1.
    extra: html under the buttons (e.g. a price line or a demo card)."""
    en_line = f'<p class="h1-en" lang="en">{en}</p>' if en else ''
    bs = ''.join(b if isinstance(b, str) else btn(*b) for b in buttons)  # (label, url, kind[, arrow]) or ready html (line_link)
    cap = f'<figcaption class="demo-tag">{caption}</figcaption>' if caption else ''
    vis = f'<figure class="ph-vis">{visual}{cap}</figure>' if visual else ''
    ledes = [lede] if isinstance(lede, str) else list(lede)
    lp = ''.join(f'<p class="sub2">{p}</p>' for p in ledes if p)
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ''
    return f'''<section class="hero dark page-hero{" no-vis" if not visual else ""}" aria-labelledby="h1">
  <div class="wrap">
    {crumbs_html}
    <div class="ph-g">
      <div>
        {eb}<h1 id="h1">{h1}</h1>{en_line}
        <p class="sub">{sub}</p>{lp}
        <div class="btns">{bs}</div>{extra}
      </div>
      {vis}
    </div>
  </div>
</section>'''


def inner_page(lang, slug, *, title, desc, crumbs, h1, sub, sections, en='', lede='', buttons=(), visual='', caption='',
               ld=(), css='', preload='', eyebrow='', hero_extra='', og=None, foot_js=''):
    """Render a complete inner page and return the HTML document.
    crumbs: [(label, url_or_None), ...] after Home, last = this page. sections: list of html strings.
    ld: extra JSON-LD objects (BreadcrumbList is added for you). css: extra CSS for this page only.
    preload: extra <link rel=preload ...> lines for the hero image. lede: string or list of paragraphs. eyebrow: line above the H1.
    hero_extra: html under the hero buttons."""
    other = 'en' if lang == 'zh' else 'zh'
    path, other_path = href(lang, slug), href(other, slug)
    crumbs = list(crumbs)
    if crumbs and not crumbs[-1][1]:  # current page: shown as plain text, but its ListItem gets the page URL
        crumbs[-1] = (crumbs[-1][0], path)
    crumbs_html, crumb_ld = breadcrumb(lang, crumbs)
    body = page_hero(crumbs_html, h1, en, sub, lede, list(buttons), visual, caption, eyebrow, hero_extra) + '\n' + '\n'.join(sections)
    full_css = minify_css(read('home.css') + read('pages.css') + (read('forms.css') if 'data-form=' in body else '') + (SW_CSS if '<div class="sw' in body or 'class="vis"><svg' in body else '') + css)
    js = read('home.js') + ('\n' + read('forms.js') if 'data-form=' in body else '')
    js += ('\n' + PROMO_JS) if 'data-promo-until=' in body else ''
    js += ('\n' + read('motion.js')) if '<div class="sw' in body else ''
    return document(lang, path=path, other_path=other_path, title=title, desc=desc, css=full_css, body=body, js=js,
                    preload=preload, ld={'@context': 'https://schema.org', '@graph': [crumb_ld] + list(ld)}, og=og, foot_js=foot_js)
