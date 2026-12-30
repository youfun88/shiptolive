"""Small drawings for the article cards on the insights page (pages/ai-search.py): one per article slug, zh and en share them.

Inline SVG, 320x180, drawn so that the middle 180x180 also works as a square crop (the compact cards slice the sides off).
Site palette only. Almost no text and no figures that could read as a result or a promise. Decorative: aria-hidden, the card title says it all.
A new article without a drawing gets GENERIC for its category, so publishing never breaks the page. To add one: a line in ART.
"""
INK, ORANGE, WHITE, LINE, GREY, TINT, GREEN, SOFT = '#131C26', '#E76229', '#fff', '#D5DDE5', '#C3CDD7', '#FFE9DD', '#06C755', '#F4F6F8'
BG = {'peach': '#FFE4D5', 'ink': INK, 'slate': '#DFE8F0', 'mint': '#D9F2E2', 'sand': '#F3EBDD'}


def r(x, y, w, h, rx=8, f=WHITE, s=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"' + (f' stroke="{s}" stroke-width="2"' if s else '') + '/>'


def c(x, y, rad, f=ORANGE):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{f}"/>'


def p(d, s=INK, w=5, f='none'):
    return f'<path d="{d}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else '') + '/>'


def t(x, y, s, size=40, f=INK, a='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="800" fill="{f}" text-anchor="{a}">{s}</text>'


def bar(x, y, w, f=GREY, h=8):
    return r(x, y, w, h, h / 2, f)


def ok(x, y, rad=12, f=ORANGE):
    k = rad / 12
    return c(x, y, rad, f) + p(f'M{x - 5 * k:g} {y + .5 * k:g}l{3.6 * k:g} {3.6 * k:g} {6.6 * k:g}-{7.4 * k:g}', WHITE, round(2.8 * k, 1))


def spark(x, y, k=1.0, f=ORANGE):
    return p(f'M{x} {y - 16 * k:g}l{4.4 * k:g} {11.6 * k:g} {11.6 * k:g} {4.4 * k:g}-{11.6 * k:g} {4.4 * k:g}-{4.4 * k:g} {11.6 * k:g}-{4.4 * k:g}-{11.6 * k:g}-{11.6 * k:g}-{4.4 * k:g} {11.6 * k:g}-{4.4 * k:g}z', '', 0, f)


def bub(x, y, w, h, f=WHITE, left=True):
    """Speech bubble with its tail at the bottom left or right."""
    tx = x + 22 if left else x + w - 22
    d = 1 if left else -1
    return r(x, y, w, h, 16, f) + p(f'M{tx} {y + h - 2}v18l{20 * d}-18z', '', 0, f)


def named(icon):
    """Industry drawing: the AI's answer names one shop (orange row), the shop's own symbol in front."""
    return c(160, 82, 54, WHITE) + icon + r(92, 134, 136, 30, 15, ORANGE) + bar(108, 145, 70, WHITE) + ok(209, 149, 10, INK)


def line(icon):
    """LINE articles: a green reply bubble holding the subject."""
    return bub(88, 24, 144, 104, GREEN) + icon + r(150, 138, 86, 24, 12, WHITE) + bar(164, 146, 58)


TOOTH = 'M136 66c0-16 13-20 24-13 11-7 24-3 24 13 0 14-6 18-8 32-2 13-11 13-12 1-1-9-7-9-8 0-1 12-10 12-12-1-2-14-8-18-8-32z'
FORK = 'M143 54v16c0 8 12 8 12 0V54M149 54v56M174 110V54c-9 4-12 16-12 30h12'
BOOK = 'M160 62c-9-7-22-8-34-6v46c12-2 25-1 34 6 9-7 22-8 34-6V56c-12-2-25-1-34 6zM160 62v46'
SHOP = 'M130 74l6-20h48l6 20M130 74c0 13 15 13 15 0 0 13 15 13 15 0 0 13 15 13 15 0 0 13 15 13 15 0M136 86v24h48V86M153 110V96h14v14'

ART = {
    # basics
    'what-is-ai-seo': ('peach', r(82, 34, 156, 40, 20) + p('M104 60l8 8', INK, 5) + p('M91 52a9 9 0 1 0 18 0a9 9 0 1 0-18 0', INK, 5) + bar(124, 50, 62) + spark(214, 54, .9)
                       + r(82, 90, 156, 62, 12) + bar(98, 104, 60, INK) + bar(98, 120, 122) + bar(98, 135, 92)),
    'what-is-geo': ('ink', bub(82, 26, 156, 118) + bar(100, 46, 74) + r(94, 64, 132, 28, 8, SOFT) + bar(106, 74, 60) + r(94, 98, 132, 32, 8, ORANGE) + bar(106, 110, 74, WHITE) + ok(208, 114, 10, INK)),
    'what-is-aeo': ('slate', bub(80, 28, 76, 66, INK) + t(118, 76, 'Q', 42, WHITE) + bub(164, 72, 76, 66, ORANGE, False) + t(202, 120, 'A', 42, WHITE)),
    'google-ai-overviews': ('slate', r(82, 22, 156, 136, 12) + r(94, 34, 132, 58, 10, TINT) + spark(112, 54, .7) + bar(130, 48, 80, ORANGE) + bar(106, 68, 104, '#F3B795') + bar(94, 106, 96, INK) + bar(94, 121, 124) + bar(94, 136, 70)),
    'get-recommended-by-chatgpt': ('peach', bub(82, 26, 156, 112, INK) + p('M160 48l9.6 19.6 21.6 3.1-15.6 15.2 3.7 21.5L160 97.200l-19.300 10.200 3.700-21.500-15.600-15.200 21.600-3.100z', '', 0, ORANGE)),
    'how-ai-chooses': ('ink', p('M118 46C146 46 140 90 160 90M118 90H160M118 134C146 134 140 90 160 90M160 90H214', '#6B7C8C', 3) + ''.join(r(80, y, 42, 32, 8) + bar(89, y + 9, 24, GREY, 5) + bar(89, y + 18, 16, GREY, 5) for y in (30, 74, 118)) + c(164, 90, 21) + spark(164, 90, .75, WHITE) + ok(222, 90, 18, GREEN)),
    'geo-for-small-business': ('peach', f'<g transform="translate(-64 -28) scale(1.4)">{p(SHOP, INK, 5, WHITE)}</g>' + spark(222, 40, 1.1)),
    # how to
    'faq-for-ai': ('peach', r(82, 26, 156, 36, 10, INK) + t(102, 52, '?', 24, ORANGE) + bar(120, 40, 92, WHITE) + r(82, 70, 156, 48, 10) + bar(98, 84, 122) + bar(98, 99, 84) + r(82, 126, 156, 32, 10) + t(102, 150, '?', 22, ORANGE) + bar(120, 138, 72)),
    'structured-data': ('ink', t(98, 122, '{', 96, ORANGE) + t(222, 122, '}', 96, ORANGE) + bar(130, 62, 60, WHITE) + bar(130, 86, 40, GREY) + bar(130, 110, 52, GREY)),
    'llms-txt': ('slate', p('M108 22h72l34 34v102h-106z', '', 0, WHITE) + p('M180 22v34h34z', '', 0, GREY) + r(92, 72, 104, 34, 8, INK) + t(144, 95, 'llms.txt', 20, WHITE) + bar(122, 120, 74) + bar(122, 136, 50)),
    'google-business-profile': ('slate', r(80, 24, 160, 132, 14) + p('M80 112c40-26 58 18 160-22M136 24c-6 50 20 80 10 132', LINE, 7) + p('M160 130c-20-26-34-38-34-56a34 34 0 0 1 68 0c0 18-14 30-34 56z', '', 0, ORANGE) + c(160, 74, 13, WHITE)),
    'check-ai-visibility': ('ink', p('M182 112l32 34', ORANGE, 15) + c(150, 78, 50, WHITE) + p('M128 79l15 15 28-31', ORANGE, 10)),
    'sme-30-day-plan': ('peach', r(88, 28, 144, 130, 14) + p('M88 60V42a14 14 0 0 1 14-14h116a14 14 0 0 1 14 14v18z', '', 0, ORANGE) + p('M122 20v18M198 20v18', INK, 7) + t(160, 134, '30', 66)),
    # choosing
    'ai-search-recommend': ('sand', ''.join(r(82, y, 156, 38, 10, f) + bar(98, y + 15, w, b) for y, f, w, b in ((24, WHITE, 60, GREY), (70, INK, 50, WHITE), (116, WHITE, 44, GREY)))
                            + ''.join(p(f'M{x} {y}l3.5 7 7.700 1.100-5.600 5.400 1.300 7.700-6.900-3.600-6.900 3.600 1.300-7.700-5.600-5.400 7.700-1.100z', '', 0, ORANGE if i < n else LINE) for y, n in ((33, 1), (79, 3), (125, 2)) for i, x in enumerate((178, 200, 222)))),
    'choose-geo-agency': ('peach', r(98, 26, 124, 134, 12) + r(134, 16, 52, 22, 8, INK) + ''.join(ok(122, y, 11) + bar(142, y - 4, w) for y, w in ((62, 60), (94, 48), (126, 56)))),
    'taiwan-geo-companies': ('slate', r(80, 26, 160, 128, 12) + p('M80 58V38a12 12 0 0 1 12-12h136a12 12 0 0 1 12 12v20z', '', 0, INK) + r(134, 26, 52, 128, 0, ORANGE) + ''.join(bar(x, 38, 28, WHITE) for x in (93, 146, 199)) + ''.join(c(x, y, 7, WHITE if x == 160 else GREY) for x in (107, 160, 213) for y in (76, 104, 132))),
    'chatgpt-not-mentioning-my-company': ('ink', bub(82, 24, 156, 118) + bar(100, 44, 96) + bar(100, 62, 74) + '<rect x="96" y="84" width="128" height="42" rx="10" fill="none" stroke="#E76229" stroke-width="4" stroke-dasharray="9 7"/>' + t(160, 115, '?', 30, ORANGE)),
    'seo-company-ai': ('slate', bub(84, 24, 152, 110, INK) + t(142, 104, '5', 76, WHITE) + t(188, 104, '?', 76, ORANGE)),
    'seo-company-services': ('sand', r(102, 20, 116, 140, 10) + bar(118, 36, 56, INK) + bar(118, 52, 84) + r(118, 116, 16, 28, 3, GREY) + r(143, 100, 16, 44, 3, GREY) + r(168, 84, 16, 60, 3, ORANGE) + r(190, 72, 12, 72, 3, INK)),
    # results and cost
    'geo-cost': ('sand', r(108, 20, 104, 140, 14, INK) + r(120, 32, 80, 32, 6, WHITE) + t(192, 56, '$', 24, ORANGE, 'end') + ''.join(r(x, y, 20, 18, 5, ORANGE if (x, y) == (180, 130) else '#4A5A69') for x in (120, 150, 180) for y in (76, 103, 130))),
    'geo-results-timeline': ('ink', p('M92 34v112h140', '#6B7C8C', 5) + p('M108 128L138 116 166 90 192 80 222 44', ORANGE, 8) + ''.join(c(x, y, 8, WHITE) for x, y in ((138, 116), (166, 90), (192, 80))) + c(222, 44, 11)),
    # industries
    'clinics': ('slate', named(p(TOOTH, INK, 5, '#EEF3F7'))),
    'law-accounting-firms': ('sand', named(p('M160 48v62M142 110h36M126 60h68M126 60l-13 28h26zM194 60l-13 28h26z', INK, 5))),
    'education': ('peach', named(p('M160 50l46 20-46 20-46-20z', INK, 5, INK) + p('M134 84v16c12 12 40 12 52 0V84', INK, 5) + p('M206 70v26', ORANGE, 5))),
    'local-restaurants-retail': ('mint', named(p(FORK, INK, 6))),
    'b2b-manufacturing': ('slate', named(p('M122 108V74l22 14V74l22 14V52h12l4 56z', INK, 5, '#EEF3F7') + p('M134 98h8M154 98h8', ORANGE, 6))),
    'interior-design': ('sand', named(p('M128 86V70a12 12 0 0 1 12-12h40a12 12 0 0 1 12 12v16', INK, 5) + p('M120 84a7 7 0 0 1 14 0v8h52v-8a7 7 0 0 1 14 0v20h-80zM128 104v7M192 104v7', INK, 5, '#EEF3F7'))),
    'study-abroad-immigration': ('peach', named(p('M116 84l84-34-22 62-20-20zM158 92l42-42M158 92l-2 20 10-12', INK, 5, '#EEF3F7'))),
    'long-term-care': ('mint', named(p('M160 112c-26-18-40-30-40-46 0-20 28-26 40-6 12-20 40-14 40 6 0 16-14 28-40 46z', '', 0, ORANGE) + p('M160 70v24M148 82h24', WHITE, 6))),
    'agency-partners': ('slate', named(r(116, 56, 50, 40, 8, INK) + bar(125, 66, 26, WHITE, 6) + bar(125, 78, 18, GREY, 6) + r(154, 72, 50, 40, 8, ORANGE) + bar(163, 82, 26, WHITE, 6) + bar(163, 94, 18, TINT, 6))),
    # websites and software
    'page-design': ('slate', r(82, 22, 156, 136, 12) + ''.join(c(x, 34, 3.5, GREY) for x in (96, 107, 118)) + r(94, 46, 132, 44, 6, ORANGE) + bar(106, 58, 60, WHITE) + bar(106, 72, 38, TINT) + ''.join(r(x, 100, 38, 28, 5, LINE) for x in (94, 141, 188)) + bar(94, 138, 132, SOFT)),
    'web-design-company': ('peach', r(94, 32, 132, 90, 10, INK) + r(102, 40, 116, 74, 4) + ''.join(ok(118, y, 8) + bar(134, y - 3, w, GREY, 7) for y, w in ((56, 66), (77, 50), (98, 60))) + p('M78 128h164l-8 14H86z', '', 0, INK)),
    'development-process': ('ink', p('M92 140h32v-24h32V92h32V68h32V44', '#6B7C8C', 6) + ''.join(c(x, y, 13, f) for x, y, f in ((92, 140, WHITE), (124, 116, WHITE), (156, 92, WHITE), (188, 68, WHITE), (222, 40, ORANGE))) + p('M216 40l4.500 4.500 8.500-9', WHITE, 3.5)),
    # LINE AI
    'line/guide': ('mint', bub(82, 24, 112, 62) + bar(100, 44, 74) + bar(100, 60, 48) + bub(118, 90, 120, 56, GREEN, False) + spark(142, 118, .9, WHITE) + bar(164, 108, 56, WHITE) + bar(164, 123, 38, WHITE)),
    'line/small-shops': ('mint', line(p(SHOP, WHITE, 5))),
    'line/restaurants': ('sand', line(f'<g transform="translate(0 -6)">{p(FORK, WHITE, 6)}</g>')),
    'line/tutoring': ('peach', line(f'<g transform="translate(0 -6)">{p(BOOK, WHITE, 5)}</g>')),
    'line/qa-writing': ('slate', line(t(134, 92, 'Q', 44, WHITE) + p('M168 94l6-18 26-26 12 12-26 26z', WHITE, 5))),
    'line/clinics': ('mint', line(p('M160 50v52M134 76h52', WHITE, 14))),
}
GENERIC = {
    'ai-search': ART['what-is-ai-seo'],
    'web': ART['page-design'],
    'software': ART['development-process'],
    'ai-apps': ART['line/guide'],
}


def art(u, cat):
    """Drawing for an article URL (/ai-search/clinics/, /en/line-ai/clinics/ ...); cat = its category key for the fallback."""
    slug = u.split('#')[0].strip('/').split('/')[-1]
    bg, inner = ART.get(('line/' if '/line-ai/' in u else '') + slug) or GENERIC[cat]
    return (f'<svg viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            f'<rect width="320" height="180" fill="{BG[bg]}"/>{inner}</svg>')
