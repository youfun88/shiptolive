"""Article pictures, set B: industries, websites and software, LINE AI, small-business GEO (English)."""
from .kit import *


# ---- shapes used in this set ----

def at(x, y, s, inner, rot=0):
    r = f' rotate({rot})' if rot else ''
    return f'<g transform="translate({x} {y}) scale({s}){r}">{inner}</g>'


def fit(x, y, s, room, size=44, fill=INK, anchor='middle', low=30):
    """Text at `size`, stepped down until it fits in `room` units."""
    while size > low and width(s, size) > room:
        size -= 1
    return text(x, y, s, size, fill, anchor)


def same(items, room, size, low=30):
    """One size that fits every item."""
    while size > low and max(width(i, size) for i in items) > room:
        size -= 1
    return size


def person(x, y, s=1, body=INK2, skin=PEACH, hair=INK, extra=''):
    """Bust, bottom centre at x, y. 120 wide, 140 high at s=1."""
    return at(x, y, s, path('M-60 0v-14a44 44 0 0 1 44-44h32a44 44 0 0 1 44 44v14z', '', 0, body) + rect(-11, -76, 22, 28, 9, skin)
              + circle(0, -104, 33, skin) + path('M-35 -103a35 35 0 0 1 70 0c-14 0-26-6-34-17c-8 11-20 17-36 17z', '', 0, hair) + extra)


def robot(x, y, s=1, body=WHITE, face=INK, eye=ORANGE):
    """AI helper, bottom centre at x, y. About 120 wide, 150 high at s=1."""
    return at(x, y, s, path('M0 -124v-16', body, 6) + circle(0, -145, 8, eye) + path('M-52 0v-16a26 26 0 0 1 26-26h52a26 26 0 0 1 26 26v16z', '', 0, body)
              + rect(-62, -100, 124, 28, 12, body) + rect(-52, -126, 104, 78, 26, body) + rect(-40, -112, 80, 48, 20, face)
              + circle(-17, -88, 8, eye) + circle(17, -88, 8, eye) + spark(0, -19, 14, eye))


def arrow(x1, x2, y, color=ORANGE, sw=10):
    return path(f'M{x1} {y}H{x2}M{x2 - 16} {y - 16}l16 16l-16 16', color, sw)


def star(x, y, r, fill=ORANGE):
    import math
    p = ' '.join(f'{x + (r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5):.1f},{y - (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5):.1f}' for i in range(10))
    return f'<polygon points="{p}" fill="{fill}"/>'


def awning(x, y, w, h, n, a=ORANGE, b=WHITE):
    k = w / n
    return ''.join(path(f'M{x + i * k:g} {y}h{k:g}v{h}a{k / 2:g} {k / 2:g} 0 0 1 {-k:g} 0z', '', 0, a if i % 2 == 0 else b) for i in range(n))


# ---- industries ----

def clinics(lang):
    rows = ('看診項目', '醫師專長', '門診時間') if lang == 'zh' else ('Treatments', 'Doctors', 'Clinic hours')
    lamp = path('M34 28H150a24 24 0 0 1 24 24v32', INK2, 10) + path('M128 118a46 40 0 0 1 92 0z', '', 0, INK2) + path('M134 118h80l22 62h-124z', '', 0, 'rgba(255,255,255,.6)')
    chair = (rect(128, 268, 30, 46, 6, INK2) + rect(80, 308, 126, 22, 11, INK2)
             + path('M66 142l42 96h92l38 26', WHITE, 44) + path('M66 142l42 96h92l38 26', ORANGE, 30) + path('M54 116l8 18', INK, 34))
    board = card(276, 40, 336, 280, 24) + rect(290, 54, 308, 252, 14, PALE)
    tooth = at(158, 178, 1.05, path('M-24 -26c12-10 18 0 24 0s12-10 24 0c12 14 0 30-3 42c-2 12-4 18-9 18c-7 0-5-20-12-20s-5 20-12 20c-5 0-7-6-9-18c-3-12-15-28-3-42z', INK2, 5, WHITE))
    s = lamp + chair + tooth + board
    z = same(rows, 224, 44, 34)
    for i, r in enumerate(rows):
        y = 104 + i * 76
        s += check(328, y, 23) + text(364, y + 15, r, z)
    return MINT, s


def law(lang):
    zh = lang == 'zh'
    scales = path('M530 226V120M480 134h100M506 226h48', WHITE, 8) + path('M480 134l-24 50h48zM580 134l-24 50h48z', WHITE, 4) + path('M452 184h56a28 24 0 0 1-56 0zM552 184h56a28 24 0 0 1-56 0z', '', 0, ORANGE)
    suit = path('M-14 -58L0 -34L14 -58z', '', 0, WHITE) + path('M-6 -44h12l5 34l-11 10l-11-10z', '', 0, ORANGE)
    s = person(120, 232, 1.32, '#536273', hair=GREY, extra=suit)
    s += bubble(214, 30, 398 if not zh else 330, 76) + fit(413 if not zh else 379, 83, '遺產稅找誰辦？' if zh else 'Who does estate tax?', 350 if not zh else 300, 42)
    s += scales + rect(28, 226, 584, 106, 14, '#B84C1D') + rect(28, 226, 584, 18, 9, ORANGE)
    s += rect(150, 256, 340, 62, 10, WHITE) + fit(320, 302, '專長：遺產稅' if zh else 'Estate tax firm', 300, 44)
    return INK, s


def education(lang):
    t = ('國小英文班', '週三、週六', '可以試聽') if lang == 'zh' else ('English, ages 6+', 'Wed and Sat', 'Trial class')
    s = rect(40, 28, 560, 226, 16, '#B84C1D') + rect(54, 42, 532, 198, 8, INK2)
    s += fit(320, 104, t[0], 480, 54, WHITE) + fit(196, 194, t[1], 220, 42, WHITE) + rect(330, 144, 234, 74, 37, ORANGE) + fit(447, 196, t[2], 196, 42, WHITE)
    back = lambda x, c, h: at(x, 360, 1, path('M-58 0v-12a44 44 0 0 1 44-44h28a44 44 0 0 1 44 44v12z', '', 0, c) + circle(0, -78, 33, h))
    s += back(110, WHITE, INK) + path('M232 330V262', WHITE, 22) + circle(232, 256, 14, '#F3EBDD') + back(270, WHITE, INK) + robot(420, 364, .92, WHITE) + back(560, WHITE, INK)
    return PEACH, s


def restaurants(lang):
    zh = lang == 'zh'
    s = rect(28, 326, 584, 8, 4, GREY)
    s += rect(48, 88, 344, 240, 6, WHITE) + rect(48, 40, 344, 78, 12, INK) + fit(220, 95, '您的餐廳' if zh else 'Your restaurant', 316, 48, WHITE)
    s += awning(36, 118, 368, 34, 8)
    s += rect(72, 196, 166, 96, 8, SLATE) + path('M100 292v-30a24 24 0 0 1 48 0v30zM162 292v-30a24 24 0 0 1 48 0v30z', '', 0, INK2) + circle(124, 228, 15, INK2) + circle(186, 228, 15, INK2) + rect(72, 288, 166, 12, 4, '#B84C1D')
    s += rect(266, 196, 100, 132, 8, INK2) + rect(280, 210, 72, 60, 6, SLATE) + circle(350, 286, 6, ORANGE)
    s += path('M516 336c-50-66-74-94-74-130a74 74 0 0 1 148 0c0 36-24 64-74 130z', '', 0, ORANGE) + circle(516, 206, 50, WHITE)
    s += path('M498 180v16a8 8 0 0 0 16 0v-16M506 180v54M534 234v-54c-14 8-14 26-10 32h10', INK, 6)
    s += bubble(400, 28, 212, 78, INK) + (star(434, 66, 17) + fit(456, 78, '適合聚餐', 146, 35, WHITE, 'start') if zh else star(424, 66, 14) + text(443, 76, 'Fits groups', 28, WHITE))
    return SAND, s


def b2b(lang):
    t = ('規格', '認證', '英文網站') if lang == 'zh' else ('Specs', 'ISO', 'English site')
    s = bubble(172, 28, 440, 72, INK) + text(392, 77, 'CNC supplier in Taiwan?', 33, WHITE, 'middle')
    s += path('M28 262V150l44 28v-28l44 28v-28l44 28v84z', '', 0, INK2) + rect(38, 96, 26, 80, 4, INK2) + circle(58, 78, 11, WHITE) + circle(76, 58, 16, WHITE)
    s += rect(46, 200, 26, 24, 4, PEACH) + rect(84, 200, 26, 24, 4, PEACH) + rect(122, 200, 26, 24, 4, PEACH) + rect(0, 260, 172, 100, 0, GREY)
    s += rect(172, 306, 468, 54, 0, '#536273')
    s += rect(256, 118, 134, 66, 4, WHITE) + fit(323, 166, t[0], 112, 42) + rect(396, 118, 134, 66, 4, WHITE) + fit(463, 166, t[1], 112, 42)
    s += rect(256, 190, 274, 66, 4, ORANGE) + fit(393, 238, t[2], 244, 46, WHITE)
    s += rect(546, 162, 48, 96, 6, WHITE) + rect(554, 174, 32, 18, 4, INK2) + rect(560, 136, 18, 28, 3, ORANGE)
    s += path('M204 256h408l-30 68H240z', '', 0, INK) + path('M176 330q20-14 40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0', WHITE, 6)
    return SLATE, s


def interior(lang):
    t = ('坪數', '預算', '風格') if lang == 'zh' else ('Size', 'Budget', 'Style')
    s = rect(0, 292, 640, 68, 0, '#F3EBDD')
    plan = rect(36, 30, 236, 158, 8, INK2) + path('M58 52h192v114h-70M150 166H58V52M150 52v50M150 134v32M150 102H100', WHITE, 6) + path('M180 166a30 30 0 0 0-30-30', WHITE, 3)
    s += plan
    s += path('M572 300V120M544 302h56', INK, 8) + path('M536 126l16-54h40l16 54z', '', 0, ORANGE)
    s += rect(120, 298, 14, 22, 4, INK) + rect(472, 298, 14, 22, 4, INK) + rect(106, 206, 394, 74, 26, '#B84C1D') + rect(136, 244, 166, 40, 12, ORANGE) + rect(306, 244, 166, 40, 12, ORANGE)
    s += rect(84, 232, 56, 72, 22, '#B84C1D') + rect(468, 232, 56, 72, 22, '#B84C1D') + rect(110, 276, 386, 28, 8, '#B84C1D')
    def label(x, y, w, s_, tx, ty):
        return path(f'M{x + w / 2:g} {y + 32}L{tx} {ty}', INK, 5) + circle(tx, ty, 9, INK) + rect(x, y, w, 64, 32, WHITE, INK, 5) + fit(x + w / 2, y + 47, s_, w - 34, 42)
    s += label(300, 34, 136, t[0], 236, 78) + label(340, 124, 176, t[1], 552, 112) + label(222, 204, 150, t[2], 206, 264)
    return MINT, s


def study(lang):
    s = path('M54 306C70 180 210 210 330 128S470 60 500 62', WHITE, 7).replace('/>', ' stroke-dasharray="2 20"/>')
    s += at(528, 72, 1.5, path('M-44 6L40 -10a10 10 0 0 1 4 18L-34 22z', '', 0, INK) + path('M-4 6L-34 -30h14L26 0zM-2 14L-20 46h13L28 8z', '', 0, INK2) + path('M-44 6l-12-24h12l16 20z', '', 0, ORANGE), -8)
    s += path('M420 170v-26a16 16 0 0 1 16-16h50a16 16 0 0 1 16 16v26', INK, 12) + rect(340, 164, 242, 156, 24, ORANGE) + rect(376, 164, 16, 156, 0, '#B84C1D') + rect(530, 164, 16, 156, 0, '#B84C1D')
    s += circle(388, 324, 12, INK) + circle(534, 324, 12, INK)
    s += rect(420, 188, 84, 108, 8, INK2) + circle(462, 234, 22, 'none', WHITE, 5) + path('M440 234h44M462 212c-14 14-14 30 0 44c14-14 14-30 0-44', WHITE, 4) + rect(442, 270, 40, 7, 3, WHITE)
    s += bubble(28, 34, 330, 78, INK) + text(193, 87, '推薦哪家代辦？', 41, WHITE, 'middle')
    s += bubble(28, 166, 288, 78, WHITE) + text(172, 217, 'Which agency?', 34, INK, 'middle')
    return PEACH, s


def care(lang):
    q, a, h = ('幾點可探視？', 'AI 先回覆', '專人再接手') if lang == 'zh' else ('Visiting hours?', 'AI replies', 'Then staff')
    s = path('M92 34a34 34 0 1 0 34 46a28 28 0 0 1-34-46z', '', 0, PEACH) + circle(180, 56, 4, WHITE) + circle(246, 96, 4, WHITE) + circle(272, 40, 5, WHITE) + circle(40, 130, 4, WHITE)
    s += path('M28 206L158 118L288 206z', '', 0, ORANGE) + rect(44, 200, 228, 132, 4, '#536273')
    s += circle(158, 172, 24, WHITE) + path('M158 185c-20-13-15-26-6-24q4 1 6 5q2-4 6-5c9-2 14 11-6 24z', '', 0, ORANGE)
    for x in (62, 206):
        s += rect(x, 222, 48, 44, 5, PEACH) + path(f'M{x + 24} 222v44M{x} 244h48', '#536273', 4)
    s += rect(128, 230, 60, 102, 5, PEACH) + at(158, 332, .6, path('M-34 0v-34a26 26 0 0 1 26-26h16a26 26 0 0 1 26 26v34z', '', 0, INK) + circle(0, -86, 25, INK))
    s += rect(28, 328, 262, 8, 4, WHITE)
    s += rect(316, 24, 296, 340, 34, GREY) + rect(328, 36, 272, 330, 24, INK2) + rect(328, 36, 272, 56, 24, GREEN) + rect(328, 70, 272, 22, 0, GREEN) + text(464, 77, 'LINE', 34, WHITE, 'middle')
    s += rect(344, 104, 244, 68, 22, GREEN) + fit(466, 151, q, 220, 38, WHITE, low=28)
    s += circle(366, 216, 24, INK) + spark(366, 216, 17, WHITE) + rect(400, 184, 188, 66, 20, WHITE) + fit(494, 230, a, 168, 36)
    s += circle(366, 294, 24, ORANGE) + circle(366, 287, 7, WHITE) + path('M352 307a14 12 0 0 1 28 0z', '', 0, WHITE) + rect(400, 262, 188, 66, 20, ORANGE) + fit(494, 308, h, 174, 36, WHITE)
    return INK, s


def agency(lang):
    zh = lang == 'zh'
    q, you, us = ('AI 怎麼沒推薦我？', '您的公司', '夏裕執行') if zh else ("Why won't AI pick us?", 'Your agency', 'Ship to Live')
    s = rect(424, 28, 188, 304, 20, INK) + path('M424 28v304', SAND, 6)
    s += rect(28, 30, 380, 76, 24, WHITE) + path('M64 100v34l34-34z', '', 0, WHITE) + fit(218, 82, q, 350, 40)
    s += person(82, 332, 1.08, GREY) + person(284, 268, 1.02, '#536273')
    s += rect(148, 256, 264, 76, 12, ORANGE) + fit(280, 309, you, 236, 44, WHITE)
    s += person(518, 244, 1.05, ORANGE, hair=GREY, extra=spark(0, -26, 17, WHITE)) + rect(436, 238, 164, 12, 6, WHITE)
    s += fit(518, 304, us, 170, 38, WHITE, low=28)
    return SAND, s


# ---- websites and software ----

def page_design(lang):
    t = ('一句話說清楚', '證據', '細節', '下一步') if lang == 'zh' else ('Say what you do', 'Proof', 'Details', 'Next step')
    z = same(t[1:3], 146, 42)
    s = card(72, 26, 496, 306, 22) + path('M72 66V48a22 22 0 0 1 22-22h452a22 22 0 0 1 22 22v18z', '', 0, INK) + ''.join(circle(100 + i * 22, 46, 6, c) for i, c in enumerate((ORANGE, WHITE, GREY)))
    s += rect(94, 82, 452, 78, 12, PEACH) + fit(320, 137, t[0], 420, 46)
    s += rect(94, 172, 220, 72, 12, MINT) + star(130, 208, 19, '#B84C1D') + text(222, 223, t[1], z, INK, 'middle')
    s += rect(326, 172, 220, 72, 12, SLATE) + path('M350 196h24M350 208h24M350 220h16', INK2, 5) + text(464, 223, t[2], z, INK, 'middle')
    s += rect(166, 256, 308, 62, 31, ORANGE) + fit(320, 303, t[3], 250, 44, WHITE)
    s += at(468, 278, 1.35, path('M0 0l0 46l12-11l9 20l10-5l-9-19h16z', WHITE, 5, INK))
    return SLATE, s


def web_company(lang):
    zh = lang == 'zh'
    s = card(36, 28, 320, 304, 18) + text(64, 88, '報價單' if zh else 'Quote', 46) + rect(64, 106, 264, 6, 3, INK)
    for i, r in enumerate(('頁數', '改稿次數') if zh else ('Pages', 'Revisions')):
        s += check(84, 142 + i * 50, 18, INK) + text(118, 155 + i * 50, r, 36)
    s += path('M64 302c20-34 30-34 30-10s14 6 22-6s14 12 30 2', INK, 5) + rect(64, 310, 200, 4, 2, GREY)
    s += at(168, 298, .82, path('M0 0l12-32l22 22z', '', 0, INK) + rect(-11, -124, 32, 96, 6, ORANGE) .replace('/>', ' transform="translate(20 -2) rotate(45)"/>'))
    s += rect(292, 46, 320, 92, 46, ORANGE) + fit(452, 109, '先看 7 件事' if zh else '7 checks first', 272, 50, WHITE)
    s += circle(420, 208, 40, 'none', INK, 18) + path('M460 208H592M556 208v28M586 208v24', INK, 18)
    s += path('M420 250v18', INK2, 5) + rect(376, 262, 236, 68, 14, WHITE) + fit(494, 311, '網域歸您' if zh else 'Your domain', 208, 44)
    return PEACH, s


def dev_process(lang):
    w = ('訪談', '報價', '開發', '上線', '維護')
    s = ''
    for i, t in enumerate(w):
        x, top = 28 + i * 117, 254 - i * 38
        s += rect(x, top, 112, 332 - top, 10, ORANGE if i == 3 else WHITE if i % 2 == 0 else SLATE)
        s += text(x + 56, 316, t, 42, WHITE if i == 3 else INK, 'middle')
    s += ''.join(text(28 + i * 117 + 56, 254 - i * 38 + (0 if i == 0 else 48), '' if i == 0 else str(i + 1), 40, WHITE if i == 3 else MUTED, 'middle') for i in range(1, 5))
    s += circle(84, 218, 28, ORANGE) + text(84, 232, '1', 40, WHITE, 'middle')
    s += tag(28, 30, '從提案到上線', 40, INK2, WHITE, 24)
    s += path('M436 134V36', WHITE, 8) + path('M440 38h84l-20 25l20 25h-84z', '', 0, ORANGE)
    return INK, s


# ---- LINE AI ----

def line_guide(lang):
    t = ('關鍵字回覆', '內建 AI', '第三方 AI') if lang == 'zh' else ('Keywords', 'Built-in AI', 'Third-party AI')
    s = rect(404, 24, 24, 312, 8, '#B84C1D') + path('M330 336h172', GREY, 12)
    right = lambda x, y, w, h, c: path(f'M{x} {y}h{w - 36}l36 {h / 2:g}l-36 {h / 2:g}h{-(w - 36)}z', c, 8, c)
    left = lambda x, y, w, h, c: path(f'M{x + 36} {y}h{w - 36}v{h}h{-(w - 36)}l-36 {-h / 2:g}z', c, 8, c)
    s += right(272, 44, 332, 66, WHITE) + fit(430, 93, t[0], 266, 44)
    s += left(232, 134, 332, 66, INK) + fit(412, 183, t[1], 266, 44, WHITE)
    s += right(272, 224, 332, 66, ORANGE) + fit(428, 272, t[2], 280, 44, WHITE)
    s += bubble(28, 34, 176, 96, GREEN) + text(116, 99, 'LINE', 50, WHITE, 'middle')
    s += person(112, 362, 1.32, INK2)
    return SAND, s


def small_shops(lang):
    zh = lang == 'zh'
    q, a, h = ('幾點開？', 'AI 回', '您回') if zh else ('Open today?', 'AI replies', 'You reply')
    s = ''
    for i, x in enumerate((28, 58, 88)):
        y = 22 + i * 72
        s += rect(x, y, 232, 62, 22, GREEN) + path(f'M{x + 190} {y + 58}v20l-24-20z', '', 0, GREEN) + fit(x + 116, y + 46, q, 208, 42, WHITE)
    s += bubble(434, 28, 178, 76, ORANGE, 'right') + fit(523, 81, '要報價' if zh else 'A quote?', 152, 44, WHITE)
    hat = path('M-34 -122c-26-8-20-42 6-38c8-20 48-20 56 0c26-4 32 30 6 38v12h-68z', '', 0, WHITE)
    s += person(470, 262, .98, WHITE, hair=INK, extra=hat + path('M-26 0v-34h52v34z', '', 0, ORANGE))
    s += rect(20, 250, 296, 82, 14, WHITE) + fit(168 + 40, 307, a, 190, 44) + robot(74, 330, .5, INK2, WHITE)
    s += rect(324, 250, 296, 82, 14, ORANGE) + fit(472, 307, h, 250, 44, WHITE)
    s += ''.join(path(f'M{x} 250c-4-34 56-34 52 0z', '', 0, '#F3EBDD') + path(f'M{x + 16} 236l6-10M{x + 30} 236l6-10', '#B84C1D', 4) for x in (548,))
    return INK, s


def line_restaurants(lang):
    zh = lang == 'zh'
    t = ('訂位', '菜單', '停車', '過敏') if zh else ('Booking', 'Menu', 'Parking', 'Allergy')
    s = rect(20, 34, 600, 24, 12, INK2)
    z = same(t, 126, 48)
    for i, w in enumerate(t):
        x, last = 28 + i * 149, i == 3
        c, f = (ORANGE, WHITE) if last else (WHITE, INK)
        y = 62 if last else 50
        zig = 'l-11.42 -12l-11.42 12' * 6
        s += path(f'M{x} {y}h137v190{zig}z', '', 0, c) + rect(x + 52, 28, 34, 36, 6, INK)
        s += text(x + 68, y + 74, w, z, f, 'middle')
        s += check(x + 68, y + 134, 27, GREEN) if not last else circle(x + 68, y + 121, 15, WHITE) + path(f'M{x + 40} {y + 166}v-6a22 22 0 0 1 22-22h13a22 22 0 0 1 22 22v6z', '', 0, WHITE)
    s += rect(28, 268, 435, 64, 14, GREEN) + fit(245, 316, 'AI 自動回覆' if zh else 'AI replies', 400, 44, WHITE)
    s += rect(475, 268, 137, 64, 14, INK) + fit(543, 315, '店員回' if zh else 'Staff', 122, 40, WHITE)
    return PEACH, s


def tutoring(lang):
    zh = lang == 'zh'
    q1, q2, a, b = ('還有名額嗎？', '孩子的成績？', 'AI', '老師') if zh else ('Any seats left?', "Child's grades?", 'AI', 'Teacher')
    s = rect(372, 0, 268, 180, 0, WHITE) + rect(372, 180, 268, 180, 0, ORANGE)
    z = same((q1, q2), 272, 44)
    for y, q in ((42, q1), (222, q2)):
        s += bubble(28, y, 296, 82, GREEN) + text(176, y + 41 + z * .36, q, z, WHITE, 'middle') + arrow(338, 384, y + 41, INK, 11)
    cap = path('M-50 -132L0 -154L50 -132L0 -110z', '', 0, INK) + path('M42 -130v30', INK, 5)
    s += robot(456, 180, .98, INK2, WHITE) + text(562, 112, a, 52, INK, 'middle')
    s += person(456, 360, 1.05, WHITE, extra=cap) + fit(562, 288, b, 122, 46, WHITE)
    return SLATE, s


def qa_writing(lang):
    zh = lang == 'zh'
    q, bad, good = ('週一有開嗎？', '看情況', '週一公休') if zh else ('Open on Monday?', 'It depends', 'Closed Mondays')
    s = card(36, 32, 520, 300, 22) + path('M36 136V54a22 22 0 0 1 22-22h476a22 22 0 0 1 22 22v82z', '', 0, INK)
    s += circle(90, 84, 32, GREEN) + text(90, 99, 'Q', 42, WHITE, 'middle') + fit(142, 101, q, 390, 48, WHITE, 'start')
    s += cross(90, 184, 24) + fit(142, 200, bad, 300, 44, MUTED, 'start') + path(f'M134 184H{146 + round(width(bad, 44 if zh else 40))}', '#B84C1D', 7)
    s += check(90, 276, 30) + rect(134, 236, 384, 78, 14, PEACH) + fit(152, 293, good, 340, 52, INK, 'start')
    s += at(470, 262, 1, path('M0 0l10-40l30 30z', '', 0, INK) + path('M10 -40l30 30l92 -92l-30 -30z', '', 0, ORANGE) + path('M102 -132l30 30l14 -14a10 10 0 0 0 0 -14l-16 -16a10 10 0 0 0 -14 0z', '', 0, '#B84C1D'))
    return SAND, s


def line_clinics(lang):
    zh = lang == 'zh'
    q1, a1, q2, d = ('幾點看診？', 'AI 回', '藥能停嗎？', '醫師回') if zh else ('Open today?', 'AI replies', 'Stop my pills?', 'Doctor')
    s = rect(28, 22, 344, 350, 34, INK) + rect(40, 34, 320, 340, 24, WHITE)
    s += rect(112, 54, 232, 70, 22, GREEN) + fit(228, 102, q1, 208, 40, WHITE)
    s += circle(80, 172, 24, INK) + spark(80, 172, 17, WHITE) + rect(114, 140, 150 if zh else 210, 64, 20, SLATE) + fit(189 if zh else 219, 185, a1, 196, 40)
    s += rect(76, 228, 268, 78, 22, GREEN, ORANGE, 7) + fit(210, 282, q2, 248, 44, WHITE)
    coat = path('M-15 -58L0 -26L15 -58z', '', 0, SLATE) + path('M-26 -57v22a26 26 0 0 0 52 0v-22M0 -9v3', INK, 5) + circle(0, -5, 7, ORANGE) + rect(-60, -2, 120, 40, 0, WHITE)
    s += person(508, 250, 1.38, WHITE, extra=coat.replace(rect(-60, -2, 120, 40, 0, WHITE), ''))
    s += rect(406, 246, 206, 86, 16, ORANGE) + fit(509, 305, d, 180, 48, WHITE)
    s += path('M352 267h38M378 253l14 14l-14 14', INK, 9)
    return MINT, s


# ---- English only ----

def geo_small(lang):
    s = path('M320 90L146 328h348z', '', 0, 'rgba(255,228,213,.3)') + rect(28, 328, 584, 8, 4, GREY)
    for x, c in ((30, '#536273'), (490, '#536273')):
        s += rect(x, 200, 120, 128, 6, INK2) + awning(x - 2, 188, 124, 22, 6, c, GREY) + rect(x + 12, 242, 48, 46, 5, c) + rect(x + 72, 242, 36, 86, 4, c)
    s += rect(214, 176, 212, 152, 6, WHITE) + awning(204, 204, 232, 26, 8, ORANGE, PEACH) + rect(204, 136, 232, 70, 10, ORANGE) + text(320, 184, 'Your shop', 38, WHITE, 'middle')
    s += rect(234, 256, 96, 48, 5, SLATE) + rect(350, 250, 52, 78, 4, INK) + spark(282, 280, 17)
    s += rect(68, 28, 504, 80, 26, WHITE) + path('M300 104h40l-20 24z', '', 0, WHITE) + spark(112, 68, 26) + text(350, 81, 'Who should I hire?', 38, INK, 'middle')
    return INK, s


ART = {
    'clinics': dict(draw=clinics,
        alt={'zh': '一顆牙齒坐在牙科治療椅上，旁邊的資訊板，清楚列出看診項目、醫師專長和門診時間', 'en': 'A tooth sits in a dental chair beside a clinic board that lists treatments, doctors and clinic hours'},
        sum={'zh': '項目、醫師和時間寫清楚，也不誇大療效', 'en': 'List treatments, doctors and hours clearly, and never promise results.'}),
    'law-accounting-firms': dict(draw=law,
        alt={'zh': '客戶問遺產稅找誰辦，事務所桌上的名牌寫著「專長：遺產稅」，旁邊有一座天平', 'en': 'A client asks who does estate tax, and the desk nameplate reads estate tax firm, next to a set of scales'},
        sum={'zh': 'AI 找的是剛好辦這類案件的人，不是規模最大的', 'en': 'AI looks for the firm that handles this exact case, not the biggest.'}),
    'education': dict(draw=education,
        alt={'zh': '教室黑板寫著國小英文班、上課日和可以試聽，AI 機器人坐在學生中間一起看', 'en': 'A blackboard shows the class, its days and a trial class, while an AI robot reads it among the pupils'},
        sum={'zh': '年齡、班型、時段寫清楚，AI 才對得上家長的問題', 'en': 'Publish ages, class times and trials so AI can match what parents ask.'}),
    'local-restaurants-retail': dict(draw=restaurants,
        alt={'zh': '一家餐廳的店面，旁邊有地圖標記，客人的評價寫著「適合聚餐」', 'en': 'A restaurant front with a large map pin and a customer review saying it fits groups'},
        sum={'zh': '商家檔案填完整、評價寫得具體，AI 才有依據推薦', 'en': 'A complete profile and specific reviews give AI reasons to pick you.'}),
    'b2b-manufacturing': dict(draw=b2b,
        alt={'zh': '海外買家用英文問台灣 CNC 供應商，工廠旁的貨櫃船載著規格、認證和英文網站', 'en': 'A buyer asks for a CNC supplier in Taiwan as a ship leaves a factory carrying specs, ISO and an English site'},
        sum={'zh': '買家用英文問 AI，規格和認證就要有完整的英文頁面', 'en': 'Buyers ask in English, so put specs and certifications in English.'}),
    'interior-design': dict(draw=interior,
        alt={'zh': '客廳裡有沙發、立燈和平面圖，分別標上坪數、預算和風格的文字', 'en': 'A living room with a sofa, lamp and floor plan, each labelled with size, budget or style'},
        sum={'zh': 'AI 要靠文字認識作品：寫出坪數、預算和風格', 'en': 'Photos are not enough: write each project’s size, budget and style.'}),
    'study-abroad-immigration': dict(draw=study,
        alt={'zh': '行李箱和飛機旁有兩個問題，一個用中文、一個用英文，都在問推薦哪家代辦', 'en': 'A suitcase and a plane beside the same question asked twice, in Chinese and in English: which agency?'},
        sum={'zh': '家長中英文都會問，兩種語言的資料要寫得一致', 'en': 'Families ask in two languages, so keep both versions consistent.'}),
    'long-term-care': dict(draw=care,
        alt={'zh': '夜裡的安養中心還亮著燈，家屬用 LINE 問幾點可探視，AI 先回覆，專人再接手', 'en': 'A care home at night with its lights on, while AI answers a LINE message about visiting hours, then staff step in'},
        sum={'zh': '固定問題 AI 先回，長輩狀況和費用細節交給專人', 'en': 'AI answers the fixed questions; residents’ conditions go to staff.'}),
    'agency-partners': dict(draw=agency,
        alt={'zh': '客戶問設計公司「AI 怎麼沒推薦我？」，設計公司在前台接待，夏裕科技在後面執行', 'en': 'A client asks an agency why AI won’t pick them; the agency is out front and Ship to Live works behind it'},
        sum={'zh': '客戶還是您的，檢測、內容和追蹤由夏裕在背後做', 'en': 'You keep the client. We run the checks, content and tracking.'}),
    'page-design': dict(draw=page_design,
        alt={'zh': '一張網頁由上到下排好：一句話說清楚、證據、細節，最後是「下一步」按鈕', 'en': 'A web page laid out in order: say what you do, proof, details, then a next step button'},
        sum={'zh': '每頁先決定回答哪個問題、下一步做什麼，再談美術', 'en': 'Decide each page’s question and next step before colors and style.'}),
    'web-design-company': dict(draw=web_company,
        alt={'zh': '簽名前的報價單列出頁數和改稿次數，旁邊的鑰匙掛牌寫著網域歸您', 'en': 'A quote listing pages and revisions, about to be signed, beside a key tagged your domain'},
        sum={'zh': '作品要能點開看、網域在您名下、報價逐項寫清楚', 'en': 'Open their live sites, own your domain, and get an itemized quote.'}),
    'development-process': dict(draw=dev_process,
        alt={'zh': '五階樓梯依序是訪談、報價、開發、上線和維護，上線那一階插著旗子'},
        sum={'zh': '每一步都要拿到看得見的成果，不要等到最後才看系統'}),
    'line/guide': dict(draw=line_guide,
        alt={'zh': '店主站在路牌前選 LINE 客服，三個方向是關鍵字回覆、內建 AI 和第三方 AI', 'en': 'A shop owner facing a signpost with three LINE options: keywords, built-in AI and third-party AI'},
        sum={'zh': '固定問題少用前兩種，要轉真人或即時資料選第三方', 'en': 'Few fixed questions: start simple. Need hand-off: go third-party.'}),
    'line/small-shops': dict(draw=small_shops,
        alt={'zh': '同樣的「幾點開？」一直傳來由 AI 回，客人要報價時由烘焙店老闆來回', 'en': 'AI replies to a pile of identical opening-hours messages, while the baker answers a request for a quote'},
        sum={'zh': '常被問同樣的事就值得用；每週幾則先用免費自動回應', 'en': 'Worth it for repeat questions. For a few a week, use the free tool.'}),
    'line/restaurants': dict(draw=line_restaurants,
        alt={'zh': '廚房出單架上，訂位、菜單、停車三張單由 AI 自動回覆，過敏那張交給店員', 'en': 'On a kitchen ticket rail, AI handles booking, menu and parking, and the allergy ticket goes to staff'},
        sum={'zh': '先設好營業時間、訂位、菜單、停車，客訴轉真人', 'en': 'Set up hours, bookings, menu and parking; hand complaints to staff.'}),
    'line/tutoring': dict(draw=tutoring,
        alt={'zh': '家長問還有名額嗎，由 AI 回答；問孩子的成績，就轉給老師', 'en': 'A parent’s question about open seats goes to AI, and one about a child’s grades goes to the teacher'},
        sum={'zh': '課程、學費、名額 AI 先回，成績和退費轉給真人', 'en': 'AI covers classes, fees and seats; grades and refunds go to people.'}),
    'line/qa-writing': dict(draw=qa_writing,
        alt={'zh': '問答卡上的問題是「週一有開嗎？」，「看情況」被劃掉，改寫成「週一公休」', 'en': 'A Q&A card asks about Monday; the answer it depends is crossed out and rewritten as closed Mondays'},
        sum={'zh': '先寫最常問的約 10 題，一題一件事，答案要具體', 'en': 'Start with about 10 questions, one topic each, with exact answers.'}),
    'line/clinics': dict(draw=line_clinics,
        alt={'zh': '手機裡病患問幾點看診由 AI 回，問藥能不能停則轉給醫師回答', 'en': 'On a phone, AI answers a question about opening today, while one about stopping pills goes to the doctor'},
        sum={'zh': '門診時間和掛號 AI 可以回，病情和用藥一律轉真人', 'en': 'AI answers hours and booking; symptoms and medication go to people.'}),
    'geo-for-small-business': dict(draw=geo_small,
        alt={'en': 'Someone asks AI who to hire, and a beam of light picks out your shop on a street of small businesses'},
        sum={'en': 'We check if AI names you, fix your site, then check again monthly.'}),
}
