"""/facebook-ai/ and /en/facebook-ai/: Facebook 粉專＋AI 客服 in the new design. Copy from scripts/v2/bodies/<lang>/facebook-ai.html
(see pages/_meta_ai.py)."""
from pages import _meta_ai

SLUG = 'facebook-ai'


def render(lang):
    return _meta_ai.render(lang, SLUG, 'facebook-ai')
