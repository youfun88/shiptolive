"""/instagram-ai/ and /en/instagram-ai/: Instagram＋AI 客服 in the new design. Copy from scripts/v2/bodies/<lang>/instagram-ai.html
(see pages/_meta_ai.py)."""
from pages import _meta_ai

SLUG = 'instagram-ai'


def render(lang):
    return _meta_ai.render(lang, SLUG, 'instagram-ai')
