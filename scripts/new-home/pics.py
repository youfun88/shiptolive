"""Small moving pictures for the service cards (Yufan, 2026-12-31: the plain line icons should be pictures too, in the style of the
why-us cards, common.why_pics). Each shows what the service does, in large words, with invented content. The still state is the finished
picture; .js .caps li.in plays it once (pages.css). Parts: class "m d0..d5" pops in, "gx" grows sideways, "gy" upwards, "dr" draws a line.

pics(lang, items, names) puts one picture on each card dict; cap_grid() then shows it in place of the icon."""
from common import why_pics

INK, ORG, GRN, OK, LINE, MUT, BLUE, SOFT = '#192630', '#BC4A17', '#1F6B3E', '#2E8B57', '#E1E6EB', '#536273', '#2F5F8F', '#FFF1EA'


def r(x, y, w, h, fill='#fff', rx=8, stroke=LINE, sw=1, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '') + f'{extra}/>'


def t(x, y, s, size=15, fill=INK, a='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"' + (f' text-anchor="{a}"' if a != 'start' else '') + f'>{s}</text>'


def m(i, body):
    return f'<g class="m d{i}">{body}</g>'


def tick(x, y, q=10, c=OK):
    k = q / 12
    return (f'<circle cx="{x}" cy="{y}" r="{q}" fill="{c}"/><path d="M{x - 5 * k:g} {y}l{4 * k:g} {4 * k:g} {7 * k:g}-{8 * k:g}" fill="none" stroke="#fff" stroke-width="{3 * k:g}" stroke-linecap="round" stroke-linejoin="round"/>')


def cross(x, y, q=10):
    return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{ORG}"/><path d="M{x - 3.5} {y - 3.5}l7 7m0-7l-7 7" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>'


def arrow(x1, x2, y, c=ORG):
    return f'<path class="dr" pathLength="1" d="M{x1} {y}H{x2}" stroke="{c}" stroke-width="3.5" stroke-linecap="round" fill="none"/><path d="M{x2 - 6} {y - 6}l6 6-6 6" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'


def win(x, y, w, h, top='#EEF1F4'):
    return (r(x, y, w, h, rx=9) + f'<path d="M{x + .5} {y + 18}V{y + 9}a8.5 8.5 0 0 1 8.5-8.5H{x + w - 9}a8.5 8.5 0 0 1 8.5 8.5v9z" fill="{top}"/>'
            + ''.join(f'<circle cx="{x + 11 + 9 * i}" cy="{y + 9.5}" r="2.6" fill="#B4C0CB"/>' for i in range(3)))


def bar(x, y, w, c='#D5DDE4', h=6):
    return r(x, y, w, h, c, h / 2, None)


def pill(x, y, w, s, fill=ORG, color='#fff', size=15, h=28):
    return r(x, y, w, h, fill, h / 2, None) + t(x + w / 2, y + h / 2 + size * .36, s, size, color, 'middle')


def chip(x, y, w, s, size=15, h=30, stroke=LINE):
    return r(x, y, w, h, stroke=stroke) + t(x + w / 2, y + h / 2 + size * .36, s, size, INK, 'middle')


def spark(x, y, k=1, c='#FF8A4C'):
    return f'<path d="M{x} {y - 11 * k:g}l{3 * k:g} {8 * k:g} {8 * k:g} {3 * k:g}-{8 * k:g} {3 * k:g}-{3 * k:g} {8 * k:g}-{3 * k:g}-{8 * k:g}-{8 * k:g}-{3 * k:g} {8 * k:g}-{3 * k:g}z" fill="{c}"/>'


def ai(x, y, q=22):
    return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{INK}"/>' + spark(x, y, q / 19)


def bub(x, y, w, s, mine=False, size=15, h=34):
    """chat bubble; mine = the reply, on the right"""
    fill, c = (ORG, '#fff') if mine else ('#fff', INK)
    tail = f'M{x + w - 14} {y + h - 1}h12l2 9z' if mine else f'M{x + 14} {y + h - 1}h-12l-2 9z'
    return r(x, y, w, h, fill, 11, None if mine else LINE) + f'<path d="{tail}" fill="{fill}"/>' + t(x + w / 2, y + h / 2 + size * .36, s, size, c, 'middle')


def draw(zh):
    """name: (alt, body)"""
    z = lambda a, b: a if zh else b
    P = {}
    # ---- AI SEO
    P['engine'] = (z('AI 曝光引擎同時詢問 ChatGPT、Gemini、Claude、Perplexity', 'The AI Visibility Engine asks ChatGPT, Gemini, Claude and Perplexity'),
        '<g stroke="#C6D0DA" stroke-width="2.5" fill="none"><path class="dr" pathLength="1" d="M140 62L88 33"/><path class="dr" pathLength="1" d="M140 62L88 91"/><path class="dr" pathLength="1" d="M140 62L192 33"/><path class="dr" pathLength="1" d="M140 62L192 91"/></g>'
        + ai(140, 62, 25) + m(1, chip(10, 18, 84, 'ChatGPT')) + m(2, chip(186, 18, 84, 'Gemini')) + m(3, chip(10, 76, 84, 'Claude')) + m(4, chip(186, 76, 84, 'Perplexity', 14)))
    P['check'] = (z('檢測結果：ChatGPT 有提到您，Gemini 還沒提到', 'Check result: ChatGPT mentions you, Gemini does not yet'),
        ''.join(m(i * 2, r(18, y, 244, 42, rx=10) + t(34, y + 27, n, 17)) + m(i * 2 + 1, (tick if ok else cross)(168, y + 21) + t(184, y + 26.5, s, 15, GRN if ok else ORG))
                for i, (y, n, ok, s) in enumerate(((14, 'ChatGPT', 1, z('有提到您', 'Named')), (66, 'Gemini', 0, z('還沒提到', 'Not yet'))))))
    P['geo'] = (z('網站內容寫清楚後，AI 回答時可以引用您的網站', 'Clear website content gives AI something to cite in its answer'),
        win(14, 14, 96, 96) + t(62, 53, z('您的網站', 'Your site'), 15, INK, 'middle') + bar(28, 66, 68) + bar(28, 79, 54) + bar(28, 92, 62)
        + arrow(120, 144, 62) + m(3, r(154, 20, 112, 84, INK, 12, None) + spark(170, 40, .7) + t(183, 46, z('AI 回答', 'AI answer'), z(15, 14), '#fff') + r(164, 60, 92, 32, SOFT, 8, None) + t(210, 81, z('引用您', 'Cites you'), 15, ORG, 'middle')))
    P['rival'] = (z('和同業比較：同業 A、同業 B、您', 'Side by side: rival A, rival B and you'),
        ''.join(t(18, y + 18, n, 16, ORG if you else INK) + f'<g class="gx d{i}">{r(z(82, 82), y + 2, w, 22, ORG if you else "#AEBBC7", 6, None)}</g>'
                for i, (y, n, w, you) in enumerate(((14, z('同業 A', 'Rival A'), 176, 0), (49, z('同業 B', 'Rival B'), 132, 0), (84, z('您', 'You'), 88, 1)))))
    P['content'] = (z('網頁補上服務價格和常見問題', 'Service prices and customer questions are added to a page'),
        win(18, 12, 244, 100) + ''.join(m(1 + 2 * i, r(32, y, 216, 31, '#F4F6F8', 7, None) + t(44, y + 21, n, 15)) + m(2 + 2 * i, pill(z(174, 184), y + 3.5, z(68, 58), z('＋ 補上', '+ Add'), size=14, h=24))
                                      for i, (y, n) in enumerate(((38, z('服務價格', 'Service prices')), (74, z('常見問題', 'Customer FAQ'))))))
    pts = [(38, 86), (80, 80), (122, 84), (164, 62), (206, 66), (246, 44)]
    P['track'] = (z('折線圖：每個月 AI 提到您幾次', 'Line chart: how often AI names you each month'),
        r(14, 10, 252, 104, rx=10) + t(28, 33, z('AI 每月提到您幾次', 'AI mentions per month'), 15) + '<path d="M28 98H252" stroke="#E1E6EB" stroke-width="2"/>'
        + f'<path class="dr" pathLength="1" d="M{" L".join(f"{a} {b}" for a, b in pts)}" fill="none" stroke="{ORG}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>'
        + ''.join(m(i, f'<circle cx="{a}" cy="{b}" r="5" fill="#fff" stroke="{ORG}" stroke-width="3"/>') for i, (a, b) in enumerate(pts)))
    P['code'] = (z('自己寫的程式', 'Code we write ourselves'),
        r(18, 12, 244, 100, INK, 10, None) + ''.join(f'<circle cx="{34 + 11 * i}" cy="27" r="3.4" fill="#4A5868"/>' for i in range(3))
        + ''.join(f'<g class="gx d{i}">{bar(x, y, w, c, 8)}</g>' for i, (x, y, w, c) in enumerate(((34, 44, 58, '#FF8A4C'), (48, 60, 84, '#7FA8D6'), (48, 76, 60, '#7FD1A0'), (34, 92, 40, '#FF8A4C'))))
        + m(4, pill(z(150, 142), 62, z(96, 106), z('自己開發', 'Built by us'), size=16, h=34)))
    P['month'] = (z('每個月檢測一次', 'One check every month'),
        ''.join(m(i, r(x, 16, 76, 92, rx=10) + f'<path d="M{x + .5} 38V26a9.5 9.5 0 0 1 9.5-9.5h56a9.5 9.5 0 0 1 9.5 9.5v12z" fill="{ORG}"/>' + t(x + 38, 33, n, 14, '#fff', 'middle')) + m(i + 2, tick(x + 38, 72, 17))
                for i, (x, n) in enumerate(((14, z('1 月', 'Jan')), (102, z('2 月', 'Feb')), (190, z('3 月', 'Mar'))))))
    P['approve'] = (z('新內容先給您看，按下同意才上線', 'You see new content first; it goes live when you approve'),
        r(18, 14, 244, 96, rx=10) + t(34, 40, z('新內容草稿', 'New draft'), 16) + bar(34, 52, 150) + bar(34, 66, 110)
        + m(2, r(z(132, 142), 72, z(116, 106), 30, OK, 8, None) + t(z(190, 195), 92.5, z('✓ 同意上線', '✓ Approve'), 15, '#fff', 'middle')))
    P['ask2'] = (z('中文和英文的客戶問題都檢測：台北推薦哪家？Who is best in Taipei?', 'Questions checked in Chinese and English'),
        m(0, bub(18, 14, 148, '台北推薦哪家？', size=16)) + m(2, bub(80, 66, 182, 'Who is best in Taipei?', True)))
    # ---- SEO
    P['fix'] = (z('逐項檢查：Google 收錄、手機版、載入速度', 'Checklist: Google indexing, mobile layout, loading speed'),
        ''.join(m(i * 2, r(18, y, 244, 30) + t(32, y + 20.5, s, 15)) + m(i * 2 + 1, tick(242, y + 15, 9)) for i, (y, s) in enumerate(((10, z('Google 有收錄', 'Indexed by Google')), (47, z('手機版好讀', 'Easy to read on phones')), (84, z('載入速度', 'Loading speed'))))))
    P['kw'] = (z('一組關鍵字對應一個頁面：裝潢費用對應費用頁，裝潢推薦對應作品頁', 'One keyword group, one page: renovation cost leads to the pricing page, renovation ideas to the projects page'),
        ''.join(m(i, pill(14, y, z(108, 126), k, SOFT, ORG, 15, 34)) + arrow(z(134, 148), z(158, 168), y + 17) + m(i + 2, chip(z(170, 178), y, z(96, 88), p, 15, 34)) for i, (y, k, p) in enumerate(((18, z('裝潢費用', 'renovation cost'), z('費用頁', 'Pricing')), (72, z('裝潢推薦', 'renovation ideas'), z('作品頁', 'Projects'))))))
    P['title'] = (z('把籠統的標題改清楚：從「首頁」改成「台北裝潢｜費用與作品」', 'A vague title becomes clear: from “Home” to “Taipei renovation: cost and projects”'),
        r(18, 10, 244, 34, '#EEF1F4', 8, None) + t(32, 32.5, z('首頁', 'Home'), 15, MUT) + f'<path d="M30 27.5h{z(34, 46)}" stroke="{MUT}" stroke-width="2"/>'
        + f'<path d="M140 49v9m-5-5l5 5 5-5" stroke="{ORG}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        + m(2, r(18, 64, 244, 48, '#fff', 8, ORG, 2) + t(32, 86, z('台北裝潢｜費用與作品', 'Taipei renovation costs'), 16, BLUE) + bar(32, 96, 170)))
    P['gsc'] = (z('Google 搜尋的曝光、點擊、排名', 'Google Search impressions, clicks and rankings'),
        ''.join(m(i, r(x, 16, 78, 92, rx=10) + t(x + 39, 41, n, z(16, 14), INK, 'middle')) + f'<path class="dr" pathLength="1" d="{d}" transform="translate({x + 14} 56)" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                for i, (x, n, c, d) in enumerate(((12, z('曝光', 'Views'), BLUE, 'M0 34L16 24L32 28L50 10'), (101, z('點擊', 'Clicks'), ORG, 'M0 36L16 32L32 20L50 14'), (190, z('排名', 'Rankings'), OK, 'M0 30L16 32L32 18L50 12')))))
    # ---- websites
    P['site'] = (z('企業網站：清楚的介紹和立即詢問按鈕', 'A company website with a clear introduction and a contact button'),
        win(18, 10, 244, 104) + m(1, t(34, 54, z('我們的服務', 'Our services'), 18) + bar(34, 64, 92) + bar(34, 77, 74)) + m(2, r(156, 38, 92, 62, '#DCE8F3', 8, None) + f'<circle cx="230" cy="54" r="7" fill="#FFB454"/><path d="M160 100l28-34 20 22 12-12 24 24z" fill="{BLUE}"/>') + m(3, pill(34, 88, 88, z('立即詢問', 'Contact'), size=13, h=20)))
    P['redesign'] = (z('舊網站改成新網站', 'An old website becomes a new one'),
        win(12, 16, 104, 92, '#D5DDE4') + ''.join(bar(24, y, w, '#C6D0DA', 4) for y, w in ((42, 80), (50, 72), (58, 78), (66, 66), (74, 80))) + t(64, 99, z('舊', 'Old'), 16, MUT, 'middle')
        + arrow(126, 150, 62) + m(3, win(162, 12, 106, 100, '#FFE1D2') + r(172, 38, 86, 28, ORG, 6, None) + r(172, 71, 40, 12, '#DCE8F3', 4, None) + r(218, 71, 40, 12, '#DCE8F3', 4, None) + t(215, 103, z('新', 'New'), 16, ORG, 'middle')))
    P['multi'] = (z('同一個網站的中文版和英文版', 'The same website in Chinese and English'),
        m(0, win(16, 8, 160, 72) + t(91, 48, '關於我們', 19, INK, 'middle')) + m(2, win(104, 56, 160, 60, '#FFE1D2') + t(184, 102, 'About us', 19, ORG, 'middle')))
    P['cms'] = (z('在後台輸入標題，按發布，網站就更新', 'Type a title in the admin, press publish, and the website updates'),
        r(16, 12, 164, 40, stroke='#C6D0DA', sw=2) + m(0, t(28, 37.5, z('週年慶開跑', 'Summer sale'), 17)) + m(2, r(190, 12, 74, 40, ORG, 8, None) + t(227, 38, z('發布', 'Publish'), z(17, 15), '#fff', 'middle'))
        + m(4, r(16, 66, 248, 46, '#E3F3E8', 10, None) + tick(42, 89, 11) + t(62, 95, z('網站已更新', 'Website updated'), 17, GRN)))
    P['serp'] = (z('客人搜尋「台北裝潢」，找到您的網站', 'A customer searches “renovation Taipei” and finds your website'),
        r(16, 10, 248, 32, rx=16, stroke='#C6D0DA', sw=2) + f'<circle cx="36" cy="25" r="6" fill="none" stroke="{ORG}" stroke-width="3"/><path d="M40.500 29.500l5 5" stroke="{ORG}" stroke-width="3" stroke-linecap="round"/>' + t(56, 31.5, z('台北裝潢', 'renovation Taipei'), 16)
        + bar(20, 54, 150, '#C6D0DA', 7) + bar(20, 66, 110) + m(3, r(12, 80, 256, 36, '#fff', 8, ORG, 2) + t(26, 103.500, z('您的網站', 'Your website'), 16, BLUE) + bar(z(100, 134), 95, z(150, 116))))
    # ---- systems
    P['flow'] = (z('內部系統：採購單已核准，請假單待審核', 'Internal system: purchase order approved, leave request waiting'),
        ''.join(m(i * 2, r(16, y, 248, 42, rx=10) + t(30, y + 27, n, 16)) + m(i * 2 + 1, pill(z(172, 178), y + 8, z(82, 78), s, b, f, 14, 26)) for i, (y, n, s, b, f) in enumerate(((14, z('採購單', 'Purchase order'), z('已核准', 'Approved'), '#E3F3E8', GRN), (66, z('請假單', 'Leave request'), z('待審核', 'Waiting'), SOFT, ORG)))))
    P['app'] = (z('手機 App 跳出通知：預約成功', 'A phone app shows a notification: booking confirmed'),
        f'<path d="M26 124V26a14 14 0 0 1 14-14h64a14 14 0 0 1 14 14v98z" fill="{INK}"/><path d="M32 124V28a10 10 0 0 1 10-10h60a10 10 0 0 1 10 10v96z" fill="#fff"/>' + r(42, 32, 60, 30, '#FFE1D2', 7, None) + r(42, 70, 27, 27, '#DCE8F3', 7, None) + r(75, 70, 27, 27, '#DCE8F3', 7, None) + r(42, 104, 60, 14, ORG, 7, None)
        + m(3, r(90, 34, z(166, 178), 48, '#fff', 12, '#C6D0DA') + tick(114, 58, 12) + t(134, 64, z('預約成功', 'You are booked'), z(18, 16))))
    grid = ''.join(r(18 + 26 * a, 34 + 26 * b, 21, 21, '#EEF1F4', 5, None) for b in range(3) for a in range(5) if (a, b) != (3, 1))
    P['book'] = (z('線上預約：週六 14:00 已預約', 'Online booking: Saturday 2 pm is booked'),
        t(18, 25, z('線上預約', 'Book online'), 15) + grid + m(1, r(96, 60, 21, 21, ORG, 5, None)) + arrow(134, 152, 70) + m(3, r(162, 40, 106, 60, '#fff', 10, OK, 2) + t(215, 65, z('週六 14:00', 'Sat 2:00 pm'), z(16, 15), INK, 'middle') + t(215, 87, z('✓ 已預約', '✓ Booked'), 15, GRN, 'middle')))
    P['link'] = (z('官網、訂單、會計三個系統互相連接', 'Website, orders and accounting systems connected'),
        '<path d="M52 62H228" stroke="#C6D0DA" stroke-width="3"/>' + ''.join(m(i * 2, r(x, 34, 74, 56, f, 10, None) + t(x + 37, 68, s, z(17, 14.5), '#fff', 'middle')) for i, (x, s, f) in enumerate(((10, z('官網', 'Website'), INK), (103, z('訂單', 'Orders'), ORG), (196, z('會計', 'Finance'), BLUE))))
        + ''.join(m(i, f'<circle cx="{x}" cy="62" r="5" fill="#FF8A4C"/>') for i, x in ((1, 93.5), (3, 186.5))))
    P['sort'] = (z('AI 讀文件，整理成分類好的資料', 'AI reads a document and turns it into sorted data'),
        r(14, 18, 72, 88, rx=8) + t(50, 45, z('文件', 'File'), 16, INK, 'middle') + bar(26, 58, 48) + bar(26, 71, 40) + bar(26, 84, 46) + ai(122, 62, 20)
        + ''.join(m(i + 2, r(160, y, 106, 30) + tick(177, y + 15, 8) + t(192, y + 20.5, s, 15)) for i, (y, s) in enumerate(((10, z('日期', 'Date')), (47, z('金額', 'Amount')), (84, z('客戶', 'Client'))))))
    P['move'] = (z('文章、圖片、商品從舊系統搬到新系統', 'Posts, images and products move from the old system to the new one'),
        r(12, 14, 74, 96, '#E4E9EE', 10, None) + t(49, 68, z('舊系統', 'Old'), 17, MUT, 'middle') + r(194, 14, 74, 96, ORG, 10, None) + t(231, 68, z('新系統', 'New'), 17, '#fff', 'middle')
        + ''.join(f'<g class="go d{i}">{chip(104, y, 72, s, z(15, 14), 28)}</g>' for i, (y, s) in enumerate(((14, z('文章', 'Posts')), (48, z('圖片', 'Images')), (82, z('商品', 'Products'))))))
    P['sync'] = (z('內容改一次，網站、LINE、CRM 都同步', 'Change it once: website, LINE and CRM all update'),
        m(0, r(z(74, 70), 10, z(132, 140), 34, INK, 17, None) + t(140, 32.5, z('內容改一次', 'Change it once'), 16, '#fff', 'middle')) + '<path class="dr" pathLength="1" d="M140 44v12M140 56H52v10M140 56H228v10M140 56v10" stroke="#C6D0DA" stroke-width="3" fill="none"/>'
        + ''.join(m(i + 1, r(x, 68, 78, 44, rx=10) + t(x + 30, 95.5, s, z(15, 14), INK, 'middle') + tick(x + 64, 90, 8)) for i, (x, s) in enumerate(((12, z('網站', 'Site')), (101, 'LINE'), (190, 'CRM')))))
    P['stock'] = (z('客人問：這款還有貨嗎？AI 查系統後回答：還有 3 件', 'A customer asks if it is in stock; AI checks the system and answers: yes, 3 left'),
        m(0, bub(18, 14, z(146, 132), z('這款還有貨嗎？', 'Is it in stock?'), size=16)) + ai(z(92, 100), 84, 16) + m(3, bub(z(120, 128), 66, z(142, 134), z('有，還有 3 件', 'Yes, 3 left'), True, 16)))
    P['perm'] = (z('員工權限：小美可以發布，阿明只能存草稿', 'Staff permissions: Amy can publish, Ben can only save drafts'),
        ''.join(m(i * 2, r(16, y, 248, 42, rx=10) + f'<circle cx="40" cy="{y + 21}" r="13" fill="{c}"/><circle cx="40" cy="{y + 17}" r="4.600" fill="#fff"/><path d="M31.500 {y + 29}a8.500 7 0 0 1 17 0" fill="#fff"/>' + t(62, y + 27, n, 17)) + m(i * 2 + 1, pill(z(142, 148), y + 8, z(112, 106), s, b, f, 14, 26))
                for i, (y, n, c, s, b, f) in enumerate(((14, z('小美', 'Amy'), BLUE, z('可以發布', 'Can publish'), '#E3F3E8', GRN), (66, z('阿明', 'Ben'), ORG, z('只能存草稿', 'Drafts only'), SOFT, ORG)))))
    P['crm'] = (z('LINE、Email、門市的客戶資料集中到 CRM', 'Customers from LINE, email and stores collected in one CRM'),
        ''.join(m(i, chip(14, y, 84, s, 15, 30)) for i, (y, s) in enumerate(((10, 'LINE'), (47, 'Email'), (84, z('門市', 'Stores'))))) + '<path class="dr" pathLength="1" d="M98 25C140 25 130 62 164 62M98 62H164M98 99C140 99 130 62 164 62" fill="none" stroke="#C6D0DA" stroke-width="3"/>'
        + m(3, r(164, 26, 102, 72, ORG, 12, None) + t(215, 58, 'CRM', 22, '#fff', 'middle') + t(215, 82, z('客戶資料', 'Customers'), 15, '#fff', 'middle')))
    P['train'] = (z('教員工三個步驟：登入、修改、發布', 'Staff training in three steps: sign in, edit, publish'),
        '<path d="M52 48H228" stroke="#C6D0DA" stroke-width="3"/>' + ''.join(m(i * 2, f'<circle cx="{x}" cy="48" r="22" fill="{ORG}"/>' + t(x, 55.5, i + 1, 21, '#fff', 'middle') + t(x, 96, s, 17, INK, 'middle')) for i, (x, s) in enumerate(((52, z('登入', 'Sign in')), (140, z('修改', 'Edit')), (228, z('發布', 'Publish'))))))
    return P


def pic(lang, name):
    if name == 'live':  # the why-us picture for upkeep: online, with a new feature dropping in
        return why_pics(lang)[1].replace('class="drop"', 'class="m d3"').replace('class="pulse"', 'class="pu"')
    alt, body = draw(lang == 'zh')[name]
    return f'<svg class="wp" viewBox="0 0 280 124" role="img" aria-label="{alt}" font-family="inherit" font-weight="700">{body}</svg>'


NOTE = {'zh': '圖片為示意', 'en': 'Pictures are illustrations'}


def pics(lang, items, names):
    assert len(items) == len(names), (len(items), names)
    return [dict(it, pic=pic(lang, n), pic_note=NOTE[lang]) for it, n in zip(items, names)]
