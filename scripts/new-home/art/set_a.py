"""Article pictures, set A: basics, how to, choosing a provider, results. One scene per article; see kit.py for the helpers."""
from .kit import *


# ---------- shapes used by more than one scene ----------
def move(x, y, inner, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{inner}</g>'


def person(x, y, s=1, body=INK, head='#F2B591'):
    """Flat figure; x = centre, y = bottom."""
    return move(x, y, path('M-46 0v-34a46 46 0 0 1 92 0v34z', '', 0, body) + circle(0, -112, 30, head), s)


def robot(x, y, s=1, body=INK, face=WHITE, eye=INK, look=0):
    """AI robot; x = centre, y = bottom. look = eye shift."""
    return move(x, y, path('M0 -166v-20', body, 7) + circle(0, -190, 10, ORANGE) + rect(-16, -84, 32, 30, 0, GREY) + rect(-62, -168, 124, 92, 30, body) + rect(-48, -152, 96, 58, 22, face)
                + circle(-20 + look, -123, 8, eye) + circle(20 + look, -123, 8, eye) + path('M-52 0v-34a30 30 0 0 1 30 -30h44a30 30 0 0 1 30 30v34z', '', 0, body) + spark(0, -30, 18), s)


def awning(x, y, w, h=44, n=6, a=ORANGE, b=WHITE):
    k = w / n
    return ''.join(path(f'M{x + i * k:g} {y}h{k:g}v{h}a{k / 2:g} {k / 2:g} 0 0 1 {-k:g} 0z', '', 0, a if i % 2 == 0 else b) for i in range(n))


def pin(x, y, r=34, fill=ORANGE, dot=WHITE):
    """Map pin; x, y = the tip."""
    return path(f'M{x} {y}C{x - r * .45:g} {y - r * .9:g} {x - r} {y - r * 1.15:g} {x - r} {y - r * 1.75:g}a{r} {r} 0 0 1 {2 * r} 0C{x + r} {y - r * 1.15:g} {x + r * .45:g} {y - r * .9:g} {x} {y}z', '', 0, fill) + circle(x, y - r * 1.75, r * .4, dot)


def lens(x, y, r, ring=INK, glass=WHITE, sw=12):
    k = r * .72
    return path(f'M{x + k:g} {y + k:g}l{r * .75:g} {r * .75:g}', ring, sw * 1.5) + circle(x, y, r, glass, ring, sw)


def star(x, y, r, fill=ORANGE):
    import math
    p = [(x + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5)) for i in range(10)]
    return path('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p) + 'z', fill, r * .18, fill)


# ---------- basics ----------
def what_is_ai_seo(lang):
    zh = lang == 'zh'
    a, b = ('用 AI 做 SEO', '讓 AI 提到您') if zh else ('Use AI for SEO', 'Get named by AI')
    s = 48 if zh else 44
    return PEACH, (path('M0 318Q320 286 640 318V360H0z', '', 0, '#F6C7AE') + rect(309, 60, 22, 262, 6, INK2)
                   + rect(222, 26, 196, 66, 33, INK) + text(320, 73, 'AI SEO', 42, WHITE, 'middle')
                   + path('M90 112H496a10 10 0 0 1 10 10V182a10 10 0 0 1 -10 10H90L42 152z', '', 0, WHITE) + text(290, 169, a, s, INK, 'middle')
                   + path('M550 208H134a10 10 0 0 0 -10 10V278a10 10 0 0 0 10 10H550L598 248z', '', 0, ORANGE) + text(346, 265, b, s, WHITE, 'middle'))


def what_is_geo(lang):
    zh = lang == 'zh'
    tooth = path('M-24 -26C-42 -20 -36 6 -28 20C-22 40 -12 36 -8 14C-6 4 6 4 8 14C12 36 22 40 28 20C36 6 42 -20 24 -26C12 -30 8 -22 0 -22S-12 -30 -24 -26z', '', 0, ORANGE)
    return INK, (person(566, 360, 1.12, ORANGE) + bubble(74, 26, 420, 92, WHITE, 'right') + text(284, 87, '台北推薦的牙醫？' if zh else 'Best dentist nearby?', 46 if zh else 35, INK, 'middle')
                 + rect(28, 158, 462, 174, 26, INK2) + spark(68, 196, 20) + text(98, 208, 'AI 推薦' if zh else 'AI recommends', 34, WHITE)
                 + rect(46, 230, 426, 84, 18, ORANGE) + circle(92, 272, 30, WHITE) + move(92, 269, tooth, .6)
                 + text(138, 290, '您的診所' if zh else 'Your clinic', 50 if zh else 46, WHITE) + check(434, 272, 22, WHITE, ORANGE))


def what_is_aeo(lang):
    zh = lang == 'zh'
    lab = [('SEO', '排前面'), ('AEO', '被引用'), ('GEO', '被推薦')] if zh else [('SEO', 'Ranked'), ('AEO', 'Cited'), ('GEO', 'Named')]
    out = path('M0 322H640V360H0z', '', 0, '#C6D3DF')
    for i, (a, b) in enumerate(lab):
        on = i == 1
        x, w, y = (28, 222, 412)[i], (180, 196, 200)[i], (96, 28, 96)[i]
        w = 196 if on else 180; x = (28, 222, 432)[i]
        h = 322 - y; c = x + w / 2; fg = WHITE if on else INK
        out += rect(x, y, w, h + 14, 20, ORANGE if on else WHITE) + rect(x, 322, w, 14, 0, '#C6D3DF')
        out += text(c, 306, b, (50 if on else 44) if zh else (48 if on else 40), fg, 'middle')
        out += text(c, y + (62 if on else 52), a, 52 if on else 40, fg, 'middle')
        t = y + 100
        if i == 0:  # first in a ranked list
            out += rect(c - 56, y + 74, 112, 26, 8, INK) + rect(c - 56, y + 108, 80, 14, 7, GREY) + rect(c - 56, y + 130, 80, 14, 7, GREY)
        elif on:  # quotation marks
            q = lambda px: path(f'M{px} 180v-34c0 -26 14 -42 38 -46v16c-12 4 -18 12 -18 24h18v40z', '', 0, WHITE)
            out += move(0, 22, q(c - 48) + q(c + 8))
        else:  # thumbs-up style speech bubble with star
            out += bubble(c - 52, y + 70, 104, 64, INK, 'left', 16) + star(c, y + 103, 18)
    return SLATE, out


def google_ai_overviews(lang):
    zh = lang == 'zh'
    return MINT, (card(28, 28, 584, 352, 24) + rect(50, 48, 540, 66, 33, PALE, LINE, 3) + text(80, 93, 'Google', 36, INK) + lens(544, 78, 14, INK, PALE, 6)
                  + rect(50, 132, 540, 170, 22, PEACH) + spark(88, 172, 24) + text(122, 185, 'AI 摘要' if zh else 'AI Overview', 38, DEEP)
                  + rect(72, 212, 496, 72, 16, ORANGE) + rect(94, 226, 50, 44, 8, WHITE) + rect(101, 240, 36, 23, 3, ORANGE)
                  + text(160, 263, '來源：您的網站' if zh else 'Source: your site', 42 if zh else 40, WHITE)
                  + rect(50, 322, 340, 18, 9, LINE))


def get_recommended(lang):
    zh = lang == 'zh'
    return SAND, (rect(28, 26, 330, 380, 40, INK) + rect(42, 40, 302, 366, 28, WHITE) + rect(148, 50, 90, 14, 7, INK)
                  + text(193, 112, 'ChatGPT', 38, INK, 'middle') + rect(42, 130, 302, 3, 0, LINE)
                  + spark(78, 170, 20) + text(108, 183, '推薦這家' if zh else 'Try this one', 34 if zh else 32, MUTED)
                  + rect(58, 206, 270, 122, 22, ORANGE) + text(193, 264 if zh else 260, '您的公司' if zh else 'Your', 54 if zh else 44, WHITE, 'middle')
                  + (check(193, 298, 18, WHITE, ORANGE) if zh else text(193, 308, 'business', 44, WHITE, 'middle'))
                  + text(496, 236, '7', 270, INK, 'middle', 900) + rect(394, 262, 204, 70, 35, INK) + text(496, 311, '個做法' if zh else 'steps', 42, WHITE, 'middle'))


def how_ai_chooses(lang):
    zh = lang == 'zh'
    def sheet(x, y, rot, s, c):
        return move(x, y, rect(-100, -42, 200, 92, 14, 'rgba(19,28,38,.12)') + rect(-100, -48, 200, 92, 14, WHITE) + circle(-70, -2, 13, c) + text(-46, 13, s, 38 if zh else 32, INK), 1, rot)
    a = ('官網', '評價', '名錄') if zh else ('Website', 'Reviews', 'Listings')
    return PEACH, (path('M236 78Q280 82 306 150M236 182H300M236 286Q280 280 306 214', INK, 6) + sheet(136, 78, -4, a[0], ORANGE) + sheet(136, 182, 2, a[1], ORANGE) + sheet(136, 286, -3, a[2], ORANGE)
                   + path('M420 316L526 286', INK, 26) + robot(376, 360, 1.4, INK, WHITE, INK, -6)
                   + rect(535, 150, 12, 182, 6, INK2) + circle(541, 284, 17, INK) + rect(470, 32, 142, 132, 18, ORANGE)
                   + (text(541, 88, '就選', 50, WHITE, 'middle') + text(541, 144, '這家', 50, WHITE, 'middle') if zh else text(541, 88, 'This', 44, WHITE, 'middle') + text(541, 138, 'one', 44, WHITE, 'middle')))


# ---------- how to ----------
def faq_for_ai(lang):
    zh = lang == 'zh'
    return INK, (rect(28, 26, 420, 360, 24, WHITE) + text(58, 82, '常見問題' if zh else 'FAQ', 38, MUTED) + rect(58, 104, 360, 3, 0, LINE)
                 + text(58, 168, 'Q', 48, ORANGE, 'start', 900) + text(108, 166, '週六有開嗎？' if zh else 'Open Saturday?', 44 if zh else 36, INK)
                 + robot(554, 330, 1.12, '#DFE8F0', INK, WHITE, -8) + rect(496, 326, 116, 40, 0, '#DFE8F0')
                 + move(270, 284, rect(-228, -42, 470, 100, 20, 'rgba(19,28,38,.25)') + rect(-228, -50, 470, 100, 20, ORANGE) + text(-200, 18, 'A', 50, WHITE, 'start', 900)
                        + text(-148, 17, '有，週六有開。' if zh else 'Yes, we are open.', 48 if zh else 38, WHITE), 1, -3)
                 + rect(474, 262, 52, 34, 17, '#DFE8F0', INK, 5))


def structured_data(lang):
    zh = lang == 'zh'
    rows = [('名稱', '您的公司'), ('地點', '台北'), ('服務', '牙醫')] if zh else [('Name', 'Your clinic'), ('City', 'Taipei'), ('Service', 'Dentist')]
    out = path('M70 60C24 60 62 168 22 180C62 192 24 300 70 300M570 60C616 60 578 168 618 180C578 192 616 300 570 300', ORANGE, 18)
    out += path('M276 0L306 62M364 0L334 62', INK, 14) + card(98, 48, 444, 284, 26) + rect(280, 62, 80, 16, 8, INK)
    for i, (a, b) in enumerate(rows):
        y = 148 + i * 74
        out += text(122, y, a, 34 if zh else 32, MUTED) + text(222 if zh else 274, y, b, 50 if zh else 41, ORANGE if i == 0 else INK)
        if i < 2: out += rect(126, y + 20, 388, 3, 0, LINE)
    if zh:
        out += circle(464, 250, 30, PEACH) + path('M418 316a46 46 0 0 1 92 0z', '', 0, PEACH)
    return PEACH, out


def llms_txt(lang):
    s = path('M0 322H640V360H0z', '', 0, '#D9CDB8')
    s += rect(40, 90, 372, 236, 10, WHITE) + rect(28, 26, 396, 70, 14, INK) + text(226, 76, '您的網站', 44, WHITE, 'middle') + awning(28, 96, 396, 26, 8)
    s += rect(56, 170, 96, 152, 8, SLATE) + path('M104 170v152M56 240h96', WHITE, 6)
    s += rect(172, 158, 224, 164, 8, INK2) + move(284, 236, rect(-96, -52, 192, 112, 10, 'rgba(0,0,0,.25)') + rect(-96, -58, 192, 112, 10, WHITE) + text(0, 12, 'llms.txt', 42, DEEP, 'middle') + circle(0, -48, 8, ORANGE), 1, -3)
    s += robot(530, 336, 1.28, INK, WHITE, INK, -12) + path('M486 306L414 268', INK, 22)
    return SAND, s


def google_business_profile(lang):
    m = rect(0, 0, 640, 360, 0, '#CFEBDA') + path('M-10 120C120 90 160 190 300 170S520 40 650 70', '#A9D3EA', 46)
    m += path('M-10 250L650 190M190 -10L250 370M470 -10L440 370M-10 40L200 20', WHITE, 20)
    c = card(262, 48, 350, 264, 24) + text(290, 116, '您的店', 56, INK) + tag(476, 72, '營業中', 28, INK, WHITE, 12).replace('rx="24.0"', 'rx="12"')
    for i, s in enumerate(('地址', '電話', '營業時間')):
        y = 170 + i * 50
        c += check(308, y - 11, 17) + text(340, y, s, 34, INK)
    c += circle(552, 250, 34, PEACH) + path('M552 230V250L566 259', DEEP, 6)
    return MINT, m + path('M80 318a52 14 0 0 1 104 0a52 14 0 0 1 -104 0', '', 0, 'rgba(19,28,38,.18)') + pin(132, 318, 84) + move(132, 171, rect(-30, -12, 60, 34, 4, ORANGE) + awning(-36, -26, 72, 14, 4, INK, SLATE) + rect(-8, 0, 16, 22, 2, WHITE), .0) + c


def check_ai_visibility(lang):
    zh = lang == 'zh'
    out = move(0, 0, rect(40, 40, 430, 360, 24, INK2) + rect(58, 62, 394, 340, 12, WHITE) + rect(180, 20, 150, 56, 16, ORANGE) + circle(255, 44, 9, WHITE))
    out += text(255, 126, '有提到您嗎？' if zh else 'Named you?', 42, INK, 'middle') + rect(80, 144, 350, 4, 0, INK)
    for i, (n, ok) in enumerate((('ChatGPT', 0), ('Gemini', 1), ('Claude', 0))):
        y = 200 + i * 62
        out += text(84, y, n, 40, INK) + (check if ok else cross)(398, y - 14, 23)
        if i < 2: out += rect(80, y + 20, 350, 3, 0, LINE)
    # pencil
    p = rect(-22, -190, 44, 34, 10, ORANGE) + rect(-22, -166, 44, 14, 0, GREY) + rect(-22, -152, 44, 150, 0, INK) + rect(-7, -152, 14, 150, 0, INK2) + path('M-22 -2L0 44L22 -2z', '', 0, '#F2B591') + path('M-8 27L0 44L8 27z', '', 0, INK)
    return SLATE, out + move(518, 262, p, 1.2, 20)


def sme_30(lang):
    zh = lang == 'zh'
    a = ('先檢測', '補答案', '對資料', '再檢測') if zh else ('Check', 'Answer', 'Match', 'Re-check')
    out = rect(28, 48, 584, 292, 24, WHITE) + path('M28 126V72a24 24 0 0 1 24 -24H588a24 24 0 0 1 24 24V126z', '', 0, ORANGE)
    out += ''.join(rect(x, 22, 18, 50, 9, INK) for x in (110, 512)) + text(320, 108, '30 天' if zh else '30 days', 54, WHITE, 'middle')
    for i, s in enumerate(a):
        x, y = 46 + (i % 2) * 278, 142 + (i // 2) * 94
        out += rect(x, y, 270, 84, 14, PEACH if i == 3 else PALE) + circle(x + 44, y + 42, 27, INK) + text(x + 44, y + 54, str(i + 1), 34, WHITE, 'middle') + text(x + 86, y + (58 if zh else 56), s, 46 if zh else 35, INK)
    return MINT, out


# ---------- choosing a provider ----------
def ai_search_recommend(lang):
    out = path('M-10 44Q320 92 650 44', INK, 7)
    items = (('定期量測', 121, 61, -3), ('先審再改', 320, 69, 0), ('報價清楚', 519, 61, 3))
    for i, (s, x, y, r) in enumerate(items):
        on = i == 1; fg = WHITE if on else INK
        g = rect(-91, 12, 182, 252, 18, 'rgba(19,28,38,.14)') + rect(-91, 4, 182, 252, 18, ORANGE if on else WHITE)
        if i == 0: g += rect(-52, 104, 24, 36, 5, GREY) + rect(-12, 78, 24, 62, 5, GREY) + rect(28, 92, 24, 48, 5, INK) + path('M-60 148H60', INK, 6)
        elif on: g += check(0, 98, 46, WHITE, ORANGE)
        else: g += rect(-42, 46, 84, 104, 10, SLATE) + text(0, 116, '$', 52, INK, 'middle')
        g += text(0, 206, s, 38, fg, 'middle') + rect(-10, -22, 20, 50, 6, INK)
        out += move(x, y, g, 1, r)
    return SAND, out


def choose_geo_agency(lang):
    zh = lang == 'zh'
    return PEACH, (person(110, 300, 1.5, ORANGE) + person(536, 300, 1.5, INK)
                   + bubble(168, 26, 304 if zh else 312, 112, WHITE, 'left') + (text(320, 102, '先問 10 題', 54, INK, 'middle') if zh else text(324, 100, '10 questions', 42, INK, 'middle'))
                   + rect(0, 276, 640, 84, 0, INK2) + rect(0, 276, 640, 12, 0, '#3A4B5B')
                   + path('M218 178H422L446 326H194z', '', 0, WHITE) + text(320, 232, '合約' if zh else 'Contract', 48 if zh else 38, INK, 'middle')
                   + path('M224 298H336', GREY, 5) + path('M364 288L408 254', ORANGE, 14) + path('M350 299L358 293', INK, 8))


def taiwan_geo(lang):
    # simplified outline of the island
    tw = path('M196 26C214 24 232 34 246 44C240 60 232 70 234 88C230 116 222 146 210 178C200 206 190 226 184 250C180 270 180 292 172 316C168 330 160 330 156 316C152 292 136 280 124 262C108 238 104 212 106 186C108 158 120 134 134 110C148 84 164 44 196 26z', WHITE, 12, '#8FCBA8')
    pins = pin(212, 84, 26) + pin(166, 108, 18, INK) + pin(142, 190, 18, INK) + pin(136, 262, 18, INK)
    c = move(0, 0, card(286, 40, 326, 280, 24) + text(449, 152, '13 家', 100, ORANGE, 'middle', 900) + rect(314, 186, 270, 4, 0, LINE) + text(449, 244, '只比較', 46, INK, 'middle') + text(449, 298, '不排名', 46, INK, 'middle'))
    return SLATE, path('M20 200q14 -12 28 0t28 0M20 60q14 -12 28 0t28 0M210 300q14 -12 28 0t28 0', '#B5C8D8', 6) + move(18, 0, tw + pins) + c


def chatgpt_not(lang):
    out = rect(28, 26, 372, 308, 26, INK2) + spark(68, 68, 20) + text(98, 82, 'ChatGPT', 38, WHITE)
    for i, s in enumerate(('同業 A', '同業 B')):
        out += rect(48, 108 + i * 68, 332, 58, 14, WHITE) + text(76, 150 + i * 68, s, 36, INK)
    out += '<rect x="50" y="246" width="328" height="68" rx="14" fill="none" stroke="%s" stroke-width="5" stroke-dasharray="14 11"/>' % ORANGE + text(214, 294, '沒有您？', 44, '#FF9A6B', 'middle')
    shop = rect(434, 196, 178, 138, 6, '#F3EBDD') + rect(424, 150, 198, 48, 10, WHITE) + awning(424, 192, 198, 24, 6)
    shop += rect(450, 250, 62, 84, 4, INK2) + rect(528, 250, 66, 50, 4, INK2) + text(523, 183, '您的公司', 32, INK, 'middle')
    return INK, out + shop + text(523, 128, '?', 110, ORANGE, 'middle', 900)


def seo_company_ai(lang):
    out = path('M0 334H640V360H0z', '', 0, '#D9CDB8') + rect(150, 26, 340, 66, 12, INK) + text(320, 74, 'SEO 公司', 44, WHITE, 'middle') + rect(72, 92, 496, 246, 10, INK2)
    for i, (s, on) in enumerate((('AI 推薦', 1), ('AI 摘要', 1), ('Google 排名', 0))):
        y = 104 + i * 77
        out += rect(84, y, 472, 69, 6, ORANGE if on else WHITE) + text(112, y + 50, s, 44, WHITE if on else INK)
        out += (rect(338, y + 12, 104, 57, 6, PEACH) + person(390, y + 69, .34, INK) if on else rect(400, y + 10, 42, 59, 4, INK2) + circle(433, y + 42, 3, ORANGE))
        if on: out += circle(506, y + 35, 25, WHITE) + text(506, y + 49, '?', 40, ORANGE, 'middle', 900)
        else: out += check(506, y + 35, 25, INK)
    return SAND, out


def seo_company_services(lang):
    zh = lang == 'zh'
    lab = ('技術', '內容', '站外', '報告') if zh else ('Fixes', 'Content', 'Listings', 'Report')
    out = ''
    w = 137
    def tool(i, c):
        if i == 0: return path(f'M{c} 262V90', INK, 28) + circle(c, 72, 42, INK) + path(f'M{c - 16} 24h32v44l-16 12l-16 -12z', '', 0, MINT)
        if i == 1: return rect(c - 20, 60, 40, 200, 0, ORANGE) + path(f'M{c - 20} 62L{c} 20L{c + 20} 62z', '', 0, '#F2B591') + path(f'M{c - 7} 35L{c} 20L{c + 7} 35z', '', 0, INK)
        if i == 2: return rect(c - 8, 100, 16, 160, 8, INK2) + pin(c, 150, 38, INK)
        return rect(c - 44, 34, 88, 220, 10, WHITE) + rect(c - 28, 96, 14, 34, 3, GREY) + rect(c - 7, 78, 14, 52, 3, GREY) + rect(c + 14, 58, 14, 72, 3, ORANGE)
    xs = [104 + i * 144 for i in range(4)]
    out += ''.join(tool(i, x) for i, x in enumerate(xs))
    out += rect(28, 160, 584, 176, 22, INK) + rect(28, 160, 584, 22, 0, INK2)
    for x, s in zip(xs, lab):
        out += rect(x - 67, 196, 134, 60, 12, WHITE) + text(x, 238 if zh else 236, s, 40 if zh else 29, INK, 'middle')
    return MINT, out + text(320, 312, 'SEO 公司的工作' if zh else 'What an SEO company does', 36 if zh else 34, WHITE, 'middle')


# ---------- results ----------
def geo_cost(lang):
    zh = lang == 'zh'
    out = card(28, 28, 396, 304, 22) + path('M28 104V50a22 22 0 0 1 22 -22H402a22 22 0 0 1 22 22V104z', '', 0, INK) + text(58, 81, '報價單' if zh else 'Quote', 42, WHITE)
    for i, (s, k) in enumerate(zip(('問題數', 'AI 平台', '內容量') if zh else ('Questions', 'AI tools', 'Content'), (.35, .75, .5))):
        y = 162 + i * 64
        out += text(54, y, s, 36 if zh else 33, INK) + rect(238, y - 18, 160, 12, 6, LINE) + rect(238, y - 18, round(160 * k), 12, 6, ORANGE) + circle(238 + round(160 * k), y - 12, 17, WHITE, ORANGE, 7)
    tagp = path('M-84 -70L0 -140L84 -70V120a16 16 0 0 1 -16 16H-68a16 16 0 0 1 -16 -16z', '', 0, ORANGE) + circle(0, -84, 14, PEACH) + text(0, 14, 'NT$', 48, WHITE, 'middle') + text(0, 108, '?', 100, WHITE, 'middle', 900)
    return PEACH, out + path('M524 104Q500 40 560 10', INK, 6) + move(528, 192, tagp, .94, 5)


def geo_results_timeline(lang):
    zh = lang == 'zh'
    road = 'M-20 318C120 330 150 236 270 244S420 214 470 160S560 92 660 96'
    out = path(road, INK2, 74) + f'<path d="{road}" fill="none" stroke="{GREY}" stroke-width="5" stroke-dasharray="20 18"/>'
    def sign(x, y, n, on=0):
        s = f'第 {n} 個月' if zh else f'Month {n}'
        w = 164
        return rect(x - 5, y, 10, 74, 4, SLATE) + rect(x - w / 2, y - 62, w, 66, 14, ORANGE if on else WHITE) + text(x, y - 17, s, 32, WHITE if on else INK, 'middle')
    return INK, (out + sign(172, 216, 1) + sign(346, 148, 2) + sign(526, 92, 3, 1) + person(58, 330, .82, ORANGE)
                 + text(612, 322, '用同一組問題量' if zh else 'Same questions each time', 38 if zh else 30, WHITE, 'end'))


def _a(draw, zh, en, szh, sen):
    alt, s = {'zh': zh}, {'zh': szh}
    if en: alt['en'], s['en'] = en, sen
    return dict(draw=draw, alt=alt, sum=s)


ART = {
    'what-is-ai-seo': _a(what_is_ai_seo, '寫著 AI SEO 的路標指向兩邊，一邊是用 AI 做 SEO，另一邊是讓 AI 提到您',
                         'A signpost labeled AI SEO points two ways: use AI for SEO, or get named by AI',
                         '讓 AI 回答時提到您，傳統 SEO 是基礎', 'The goal: AI names you in its answers. Classic SEO is the base'),
    'what-is-geo': _a(what_is_geo, '客人問 AI 台北推薦的牙醫，AI 的回答把您的診所標成推薦',
                      'A customer asks for the best dentist nearby and the AI answer recommends your clinic',
                      'AI 看三件事：網站讀得到、答得清楚、別處也提到您', 'AI looks for a readable site, clear answers and outside mentions'),
    'what-is-aeo': _a(what_is_aeo, '三張卡片並排：SEO 排前面、AEO 被引用、GEO 被推薦，中間的 AEO 最醒目',
                      'Three cards side by side: SEO gets you ranked, AEO cited and GEO named, with AEO highlighted',
                      '把客人會問的問題，用一句話直接回答在網站上', 'Answer what customers ask, in one direct sentence on your site'),
    'google-ai-overviews': _a(google_ai_overviews, 'Google 搜尋結果最上方的 AI 摘要，把您的網站列為來源',
                              'A Google results page where the AI Overview at the top lists your site as its source',
                              '先被 Google 收錄，再直接回答客人的問題', 'Get indexed, then answer clearly. No special files needed'),
    'get-recommended-by-chatgpt': _a(get_recommended, '手機上的 ChatGPT 推薦您的公司，旁邊寫著 7 個做法',
                                     'A phone shows ChatGPT suggesting your business, next to a large 7 steps label',
                                     '先讓它讀得到網站，再寫清楚您做什麼、服務哪裡', 'Let ChatGPT read your site, and state clearly what you do'),
    'how-ai-chooses': _a(how_ai_chooses, 'AI 機器人讀完官網、評價和名錄，舉起「就選這家」的牌子',
                         'An AI robot reads a website, reviews and listings, then holds up a sign saying This one',
                         'AI 先搜尋、閱讀、比對，再把最符合的業者寫進答案', 'It searches, reads and compares, then writes the best fits in'),
    'faq-for-ai': _a(faq_for_ai, '常見問題頁上問週六有開嗎，AI 機器人直接拿走「有，週六有開」這句答案',
                     'An FAQ asks about Saturday opening and an AI robot takes the one-line answer from the page',
                     '用客人的問法當題目，第一句就給答案', "Use customers' own questions and answer in the first sentence"),
    'structured-data': _a(structured_data, '一張給機器看的公司識別證，寫著名稱、地點和服務，兩旁是程式碼的大括號',
                          'An ID badge between two code brackets lists a clinic name, city and service for machines to read',
                          '幫機器認對您是誰、在哪裡，但不是被推薦的捷徑', 'Helps machines get your details right, but it is no shortcut'),
    'llms-txt': _a(llms_txt, '您的網站畫成一間店，門口貼著 llms.txt，AI 機器人正在看', None,
                   '可以做，但先把網站內容和商家檔案顧好', None),
    'google-business-profile': _a(google_business_profile, '地圖上的店家圖釘，旁邊的商家卡片把地址、電話和營業時間都打勾', None,
                                  '資料完整、正確、和網站一致，AI 比較不會說錯', None),
    'check-ai-visibility': _a(check_ai_visibility, '夾板上的紀錄表，逐一記下 ChatGPT、Gemini、Claude 有沒有提到您',
                              'A clipboard checklist records whether ChatGPT, Gemini and Claude named you',
                              '用客人會問的 5 個問題去問，每月重測看變化', 'Ask 5 customer questions, log the answers, repeat every month'),
    'sme-30-day-plan': _a(sme_30, '30 天月曆分成四週：先檢測、補答案、對資料、再檢測',
                          'A 30-day calendar split into four weeks: check, answer, match and re-check',
                          '一週做一件事，大部分不需要技術背景', 'One job a week, and most of it needs no technical background'),
    'ai-search-recommend': _a(ai_search_recommend, '繩子上掛著三張卡片：定期量測、先審再改、報價清楚', None,
                              '不必先看名氣，先看量測、審核和報價這三件事', None),
    'choose-geo-agency': _a(choose_geo_agency, '老闆和服務商隔著桌上的合約對坐，老闆說先問 10 題',
                            'A business owner sits across a contract from an agency and raises 10 questions first',
                            '說不出怎麼量測、又保證 AI 會推薦的，要小心', 'Be wary of anyone who guarantees that AI will recommend you'),
    'taiwan-geo-companies': _a(taiwan_geo, '台灣地圖插著圖釘，旁邊寫著 13 家，只比較、不排名', None,
                               '整理各家官網寫的服務、價格與監測工具，附來源', None),
    'chatgpt-not-mentioning-my-company': _a(chatgpt_not, 'ChatGPT 的名單上只有同業 A 和同業 B，您的公司那一格是空的', None,
                                            '先查三個原因：讀不到、沒寫清楚、別處很少提到您', None),
    'seo-company-ai': _a(seo_company_ai, '三層樓的 SEO 公司，一樓 Google 排名打勾，樓上的 AI 摘要和 AI 推薦還是問號', None,
                         '不只看排名，也問有沒有做 AI 摘要和推薦', None),
    'seo-company-services': _a(seo_company_services, 'SEO 公司的工具箱裝著四種工具：技術、內容、站外、報告',
                               'A toolbox holds the four parts of SEO work: fixes, content, listings and a report',
                               '每月要拿到改了什麼、成效數據和下個月的計畫', 'Expect a monthly report: changes made, search data, next steps'),
    'geo-cost': _a(geo_cost, '報價單上有問題數、AI 平台、內容量三個可調的拉桿，旁邊的價格牌是問號',
                   'A quote with sliders for questions, AI tools and content, beside a price tag with a question mark',
                   '沒有統一價，比較前先把各家的服務範圍對齊', 'There is no standard price, so line up the scope before comparing'),
    'geo-results-timeline': _a(geo_results_timeline, '一個人沿著路走過第 1、第 2、第 3 個月的路牌，每次都用同一組問題量',
                               'A person walks a road past signs for month 1, 2 and 3, asking the same questions each time',
                               '以月為單位看趨勢，網站和外部資料都要時間累積', 'Think in months: AI needs time to re-read your site and sources'),
}
