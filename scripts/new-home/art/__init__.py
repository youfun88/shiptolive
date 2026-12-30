"""Pictures of the insights page (pages/ai-search.py): one drawing per article, written as SVG files with real alt text.

kit.py = shapes and colours; set_a.py = AI search guides; set_b.py = industries, websites, software, LINE AI. Each ART entry has draw(lang) ->
(background, svg), alt (what the picture shows) and sum (the card's one-line summary), zh and en. Keys = the article's URL slug, 'line/<slug>' for
/line-ai/ articles. An article without an entry gets its category's cover picture and its own summary, so publishing never breaks the page.
"""
import hashlib
import html
import pathlib

from . import kit, set_a, set_b

ART = {**set_a.ART, **set_b.ART}
COVER = {'ai-search': 'what-is-geo', 'web': 'page-design', 'software': 'development-process', 'ai-apps': 'line/guide'}
DIR = 'assets/v2/img/insights'
ROOT = pathlib.Path(__file__).resolve().parents[3]


def key(u):
    slug = u.split('#')[0].strip('/').split('/')[-1]
    return ('line/' if '/line-ai/' in u else '') + slug


def summary(u, lang):
    """The card's own one-line summary, or '' when the article has no entry."""
    return ART.get(key(u), {}).get('sum', {}).get(lang, '')


def img(u, cat, lang, lazy=True):
    """<img> for an article URL; writes the SVG file. No entry for u (or u = ''): the category's cover picture."""
    k = key(u)
    if lang not in ART.get(k, {}).get('alt', {}):
        k = COVER[cat]
    a = ART[k]
    bg, inner = a['draw'](lang)
    doc = kit.svg(bg, inner, a['alt'][lang])
    name = f'{k.replace("line/", "line-ai-")}-{lang}.svg'
    out = ROOT / DIR / name
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists() or out.read_text() != doc:
        out.write_text(doc)
    return (f'<img src="/{DIR}/{name}?v={hashlib.md5(doc.encode()).hexdigest()[:8]}" width="640" height="360" alt="{html.escape(a['alt'][lang])}"'
            + (' loading="lazy" decoding="async">' if lazy else '>'))
