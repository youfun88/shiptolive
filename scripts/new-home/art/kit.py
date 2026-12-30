"""Drawing kit for the article pictures (640x360 SVG files, one per article and language). Used by set_a.py and set_b.py.

Every helper returns an SVG string. Colours are the site palette. Text uses the system font stack because an SVG inside <img> can't load the
site's web font, so leave about 10% spare width around every text.
"""
import html

INK, INK2, ORANGE, DEEP, WHITE, LINE, GREY, MUTED = '#131C26', '#24323F', '#E76229', '#B84C1D', '#FFFFFF', '#D5DDE5', '#C3CDD7', '#536273'
PEACH, SLATE, MINT, SAND, GREEN, PALE = '#FFE4D5', '#DFE8F0', '#D9F2E2', '#F3EBDD', '#06C755', '#F4F6F8'
FONT = "Inter,'PingFang TC','Noto Sans TC','Noto Sans CJK TC','Microsoft JhengHei',system-ui,sans-serif"


def rect(x, y, w, h, r=16, fill=WHITE, stroke='', sw=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '') + '/>'


def card(x, y, w, h, r=20, fill=WHITE):
    """Panel with a soft flat shadow."""
    return rect(x, y + 6, w, h, r, 'rgba(19,28,38,.12)') + rect(x, y, w, h, r, fill)


def circle(x, y, r, fill=ORANGE, stroke='', sw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '') + '/>'


def path(d, stroke=INK, sw=8, fill='none'):
    return f'<path d="{d}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else '') + '/>'


def text(x, y, s, size=34, fill=INK, anchor='start', weight=800):
    """y = baseline. anchor: start | middle | end."""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{html.escape(s)}</text>'


def width(s, size):
    """Rough text width, CJK = 1em, others about 0.6em (bold)."""
    return sum(size if ord(ch) > 0x2E7F else size * .6 for ch in s)


def tag(x, y, s, size=28, fill=ORANGE, color=WHITE, pad=20):
    """Pill with text; x, y = top left. Height = size * 1.7."""
    h = round(size * 1.7)
    return rect(x, y, round(width(s, size) + pad * 2), h, h / 2, fill) + text(x + pad, y + h * .5 + size * .36, s, size, color)


def bubble(x, y, w, h, fill=WHITE, tail='left', r=24):
    """Speech bubble; tail: left | right (bottom corner)."""
    tx, d = (x + 34, 1) if tail == 'left' else (x + w - 34, -1)
    return rect(x, y, w, h, r, fill) + path(f'M{tx} {y + h - 3}v28l{34 * d}-28z', '', 0, fill)


def check(x, y, r=20, fill=ORANGE, mark=WHITE):
    k = r / 12
    return circle(x, y, r, fill) + path(f'M{x - 5 * k:g} {y + .5 * k:g}l{3.6 * k:g} {3.6 * k:g} {6.6 * k:g}-{7.4 * k:g}', mark, round(2.8 * k, 1))


def cross(x, y, r=20, fill=GREY, mark=WHITE):
    k = r / 12
    return circle(x, y, r, fill) + path(f'M{x - 4 * k:g} {y - 4 * k:g}l{8 * k:g} {8 * k:g}M{x + 4 * k:g} {y - 4 * k:g}l{-8 * k:g} {8 * k:g}', mark, round(2.8 * k, 1))


def spark(x, y, r=24, fill=ORANGE):
    """Four-point AI star."""
    a, b = r * .27, r
    return path(f'M{x} {y - b:g}L{x + a:g} {y - a:g}L{x + b:g} {y}L{x + a:g} {y + a:g}L{x} {y + b:g}L{x - a:g} {y + a:g}L{x - b:g} {y}L{x - a:g} {y - a:g}z', '', 0, fill)


def svg(bg, inner, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 360" width="640" height="360" font-family="{FONT}">'
            f'<title>{html.escape(title)}</title><rect width="640" height="360" fill="{bg}"/>{inner}</svg>\n')
