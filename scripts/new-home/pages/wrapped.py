"""Pages with no new-design version yet: their old body, word for word, inside the new header and footer (legacy.py).

- v2 bodies (scripts/v2/bodies/<lang>/<name>.html, edit there): LINE AI demo, terms of service, refunds, en privacy.
- hand-written pages (scripts/new-home/legacy/<name>.html, edit there): geo-guide (zh + en), zh privacy, and the
  English-only /ideas/ and two /ai-video/ research pages.
Not here on purpose: /start/* (ad landing pages, noindex, no site nav), /ai-check/, /ig/, /ai-video/ and the
tadapop-promo pages (noindex, standalone), /glp1-protein-calculator/, client demos (/joie/, /josie/, /namyang/).
"""
from common import *
import legacy

# route key -> how each language is built: ('v2', body name) or ('legacy', source file)
SRC = {
    'line-demo': {'zh': ('v2', 'line-demo'), 'en': ('v2', 'line-demo')},
    'line-terms': {'zh': ('v2', 'line-terms'), 'en': ('v2', 'line-terms')},
    'line-refund': {'zh': ('v2', 'line-refund'), 'en': ('v2', 'line-refund')},
    'privacy': {'zh': ('legacy', 'privacy.zh.html'), 'en': ('v2', 'privacy')},
    'geo-guide': {'zh': ('legacy', 'geo-guide.zh.html'), 'en': ('legacy', 'geo-guide.en.html')},
    'ideas': {'en': ('legacy', 'ideas.en.html')},
    'ai-video-topics': {'en': ('legacy', 'ai-video-topics.en.html')},
    'ai-video-research': {'en': ('legacy', 'ai-video-research.en.html')},
}
SLUGS = list(SRC)


def render(lang, slug):
    kind, name = SRC[slug][lang]
    if kind == 'v2':
        return legacy.v2_page(lang, slug, name)
    single = slug in NEW_LANGS
    # English-only pages: the header language link goes to the Chinese home, as before
    return legacy.legacy_page(lang, slug, name, single=single, other_path=href('zh', 'home') if single else None)
