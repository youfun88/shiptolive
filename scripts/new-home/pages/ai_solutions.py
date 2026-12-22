"""/new/ai-solutions/ and /en/new/ai-solutions/: AI 應用與智慧客服 / AI Solutions & Intelligent Support (service 5, overview).
Copy deck: content/ai-solutions.md. Prices and status exactly as the live LINE / Facebook / Instagram pages show them
(scripts/v2/bodies/{zh,en}/{line-ai,facebook-ai,instagram-ai}.html); every plan detail links out to those live pages.
No year-end NT$699 line here (the live pages carry it with their own countdown). LINE AI: 「免費示範」, never 「免費試用」.
"""
from common import *
from pages.ai_visibility_engine import AI_CSS, il, live, faq_items

SLUG = 'ai-solutions'

CSS = AI_CSS + """
/* LINE chat illustration (sample chat) */
.lc{margin:0 auto;max-width:360px;background:#fff;color:var(--color-text);border-radius:26px;border:6px solid #0B1118;box-shadow:0 30px 70px rgba(0,0,0,.35);overflow:hidden}
.lc-top{display:flex;align-items:center;gap:10px;padding:12px 14px;background:#fff;border-bottom:1px solid var(--color-border);font-size:15px}
.lc-av{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:#FFE3D4;color:var(--color-action);font-weight:800;font-size:14px}
.lc-oa{margin-left:auto;font-size:11.5px;font-weight:700;color:#06A245;background:#E6F8EE;border-radius:999px;padding:1px 8px}
.lc-body{background:#8CABD9;padding:14px 12px;display:grid;gap:10px;font-size:14px;line-height:1.55}
.lc-day{justify-self:center;font-size:11.5px;color:#fff;background:rgba(0,0,0,.18);border-radius:999px;padding:1px 10px}
.lc-r{display:flex;align-items:flex-end;gap:6px}
.lc-r.c{justify-content:flex-end}
.lc-r small{font-size:10.5px;color:#EEF3FA}
.lc-m{max-width:78%;padding:8px 11px;border-radius:16px}
.lc-r.c .lc-m{background:#06C755;color:#fff;border-bottom-right-radius:4px}
.lc-r.a .lc-m{background:#fff;border-bottom-left-radius:4px}
.lc-note{justify-self:center;font-size:12px;font-weight:650;color:#1E7A45;background:#E3F3E8;border-radius:999px;padding:3px 10px}
.lc-in{padding:10px 14px;font-size:13px;color:#9AA7B4;border-top:1px solid var(--color-border)}
/* channel cards */
.chs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:var(--gap)}
.ch{display:flex;flex-direction:column;height:100%;padding:26px 24px 22px;border-radius:var(--r);background:var(--color-surface);border:1px solid var(--color-border)}
.ch .dot{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;color:#fff;margin-bottom:16px}
.ch .dot svg{width:24px;height:24px}
.ch h3{font-size:clamp(18px,1.5vw,20px);font-weight:750;line-height:1.4}
.ch p{font-size:16px;color:var(--color-muted-text);margin-top:8px;line-height:1.65}
.ch .pr{margin-top:14px;padding:10px 12px;border-radius:10px;background:var(--color-muted-surface);font-size:15px;font-weight:650;color:var(--color-text);line-height:1.6}
.ch .sm{margin-top:10px;font-size:14.5px}
.ch .go{margin-top:auto;padding-top:10px}
.shared{margin-top:24px;font-weight:650}
/* AI does / does not */
.wd{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
.wd > div{padding:24px;border-radius:var(--r);background:var(--color-surface);border:1px solid var(--color-border)}
.wd h3{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:750}
.wd h3 i{font-style:normal;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font-size:15px}
.wd .yes h3 i{background:#E3F3E8;color:#1E7A45}
.wd .no h3 i{background:#FDE8E7;color:#B3261E}
.wd ul{margin:14px 0 0;padding-left:20px;display:grid;gap:8px;font-size:16px;line-height:1.65}
/* hand-off email illustration */
.em{margin:0}
.em .box{background:#fff;color:var(--color-text);border-radius:16px;border:1px solid var(--color-border);box-shadow:var(--shadow-hover);overflow:hidden;font-size:14.5px}
.em-top{padding:14px 18px;border-bottom:1px solid var(--color-border);background:var(--color-muted-surface)}
.em-top small{display:block;color:var(--color-muted-text);font-size:12.5px}
.em-body{padding:16px 18px;display:grid;gap:10px}
.em-meta{display:flex;gap:10px;font-size:12.5px;color:var(--color-muted-text)}
.em-meta .hot{color:var(--color-action);background:#FFF1EA;border-radius:999px;padding:0 8px;font-weight:700}
.em-log{border-left:3px solid var(--color-border);padding-left:12px;display:grid;gap:6px}
.em-log b{display:inline-block;min-width:3em;margin-right:6px}
.em-btn{justify-self:start;background:#06C755;color:#fff;border-radius:999px;padding:6px 14px;font-weight:700;font-size:13px}
.em figcaption{margin-top:12px}
.wf-vis{margin:0;border-radius:var(--r);overflow:hidden;border:1px solid var(--color-border)}
.wf-vis svg{display:block;width:100%;height:auto}
@media (max-width:1023px){.chs{grid-template-columns:1fr;max-width:640px}}
@media (max-width:767px){.wd{grid-template-columns:1fr}}
"""

LINE_DOT = f'<span class="dot" style="background:#06C755">{LINE_ICON}</span>'
FB_DOT = '<span class="dot" style="background:#0866FF"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H7.9v3h2.6V21z"/></svg></span>'
IG_DOT = '<span class="dot" style="background:#C13584"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.8"/><circle cx="17.2" cy="6.8" r=".9" fill="currentColor"/></svg></span>'

C = {
 'zh': dict(
  title='AI 應用與智慧客服：LINE、Facebook、Instagram AI 客服｜夏裕科技',
  desc='夏裕科技把 AI 導入客戶服務與日常工作流程：LINE 官方帳號、Facebook 粉專與 Instagram 的 AI 24 小時客服，依您提供的 Q&amp;A 回答客人，報價、客訴與沒把握的問題轉給真人。也能把 AI 接進文件整理與資料比對。',
  crumbs=['服務與解決方案', 'AI 應用與智慧客服'],
  h1='AI 應用與智慧客服', en='AI Solutions &amp; Intelligent Support',
  sub='將 AI 技術導入企業日常營運、客戶服務及資料處理。',
  lede='客人在 LINE、Facebook、Instagram 問的，多半是同幾件事。AI 依您提供的 Q&amp;A 幾秒內回答；報價、客訴和它沒把握的問題，交回您手上。',
  b1='加我們的 LINE，親自問問看', b2='看三種 AI 客服',
  lc=dict(label='示意畫面：客人晚上 11 點多在 LINE 問範例烘焙坊營業時間與訂蛋糕，AI 馬上回答；問到大量訂購報價時，AI 回覆已通知負責人',
          av='烘', name='範例烘焙坊', oa='官方帳號', day='今天 23:42',
          msgs=[('c', '23:42', '請問週六有開嗎？生日蛋糕要提前幾天訂？'), ('a', '23:42', '週六有營業，10:00–19:00。整模蛋糕請至少提前 3 天預訂，可以直接在這裡告訴我們日期、尺寸和口味。'),
                ('c', '23:44', '公司要訂 80 份點心盒，可以報價嗎？'), ('a', '23:44', '大量訂購由負責人為您報價。我已經通知負責人，會在 LINE 回覆您。')],
          note='✓ 已通知負責人・對話已寄到 Email', input='輸入訊息'),
  hero_cap='示意畫面：範例烘焙坊的 LINE 官方帳號（範例對話）',
  ch_h2='三種 AI 客服', ch_lede='同一套做法，用在客人最常傳訊息的地方。',
  channels=[
   dict(dot=LINE_DOT, h='LINE 官方帳號＋AI 24 小時客服', p='給店家、診所、補習班、事務所和 B2B 業者。我們幫您開好 LINE 官方帳號，AI 照您自己的問答回答客人。',
        pr='月費 NT$1,190 起（未稅）・按月計費・隨時可以取消・線上就能訂閱', sm=None, go=('了解 LINE AI 客服', '/line-ai/')),
   dict(dot=FB_DOT, h='Facebook 粉專＋AI 24 小時客服', p='客人半夜私訊粉專，AI 照您給的答案先回覆。',
        pr='月費 NT$790（未稅），首次設定 NT$3,000（只收一次）・目前開放預約，預約不收費', sm=('看價格與條件', '/facebook-ai/#pricing'), go=('了解 Facebook AI 客服', '/facebook-ai/')),
   dict(dot=IG_DOT, h='Instagram＋AI 24 小時客服', p='客人半夜傳 IG 私訊，AI 照您給的答案先回覆。Instagram 和 Facebook 粉專是同一個方案，Instagram 不另外收費。',
        pr='目前開放預約，預約不收費', sm=None, go=('了解 Instagram AI 客服', '/instagram-ai/')),
  ],
  shared='同一份 Q&amp;A，LINE、Facebook 和 Instagram 的回答一起更新。',
  wf_h2='AI 也能接進您的工作流程',
  wf_p='將 AI 技術導入文件處理、資料整理及日常工作流程，例如文件整理、客服回覆、資料比對。',
  wf_sub='AI 客服可以查您的資料回答客人：Google 試算表即時資料（庫存、價格、名額）已含在輕量以上方案；串接網店、POS 或預約系統是加購，只做唯讀查詢，不碰客人資料，也不自己下單或收款。',
  wf_cta='討論 AI 流程自動化', wf_cap='示意圖：LINE、Facebook、Instagram 的訊息由同一套 AI 依您的資料回答',
  sf_h2='AI 會做什麼？不會做什麼？', sf_lede='AI 負責把常見問題答好，需要判斷的事交給您。您隨時可以接手。',
  yes_h='AI 會做的事', no_h='AI 不會做的事',
  yes=['幾秒內回答常見問題，半夜和假日也一樣。', '用客人使用的語言回答。', '只根據您提供、可以公開的資訊回答。', '遇到報價、客訴，或客人說要找真人，通知負責人並寄 Email（附對話內容）給您。'],
  no=['不會向客人索取密碼、信用卡號或身分證字號。', '不會承諾您資料裡沒有的事，例如價格、折扣或交期。', '沒把握的問題不自己猜，交給您處理。'],
  fit_h2='適合哪些企業？',
  fit=[dict(icon='user', h='店家、餐廳與工作室', p='營業時間、價格、怎麼預約，每天重複的問題。'),
       dict(icon='lock', h='診所與事務所', p='LINE 內建 AI 聊天機器人可能無法使用的業別，我們的方案可以用；需要專業判斷的問題轉給您。'),
       dict(icon='train', h='補習班與長照機構', p='家長、家屬晚上傳來的固定問題先由 AI 回覆，敏感問題交給專人。'),
       dict(icon='team', h='B2B 業者', p='問題多、要持續補強 Q&amp;A。')],
  demo_h2='我們自己的 LINE，就是這樣運作',
  demo_p='夏裕科技的 LINE 官方帳號用的就是這套設定。傳一則訊息過來，AI 幾秒內回覆；問到報價、合約或付款，或直接說想找真人，負責人會收到通知並親自回覆。',
  demo_b=('加我們的 LINE，親自問問看', '用您自己的 Q&amp;A 試試看：免費示範'),
  em=dict(label='示意畫面：客人要求報價時，負責人收到的 Email，附上客人與 AI 的對話內容', frm='寄件者：LINE AI 客服', subj='客人需要您回覆：大量訂購報價',
          p='範例烘焙坊的 LINE 有一位客人需要您親自回覆。', why='轉真人原因：報價', time='23:44',
          log=[('客人', '公司要訂 80 份點心盒，可以報價嗎？'), ('AI', '大量訂購由負責人為您報價。我已經通知負責人，會在 LINE 回覆您。')], btn='到 LINE 官方帳號回覆',
          cap='示意畫面：轉真人時，負責人收到的 Email（範例對話）'),
  pr_h2='怎麼導入：四個步驟上線',
  steps=[('開好帳號', '', '幫您申請並設定帳號；已經有帳號，就直接接上。'),
         ('您提供 Q&amp;A，我們整理 AI 知識庫', '', '客人最常問的約 10 題就夠。'),
         ('一起用真實問題測試', '', '答案您確認了才上線。'),
         ('上線，每月補強', '', '看真實對話，把答不好的問題補進 Q&amp;A。')],
  pr_note='Facebook 和 Instagram 需要 Meta 審核，通過後依預約順序開通。',
  faq=[
   ('需要自己有 LINE 官方帳號嗎？', '不需要。還沒有的話，我們幫您申請並設定好；已經有 LINE 官方帳號，就直接接上，不用重新開一個。', None),
   ('AI 會不會亂回答？', 'AI 只根據您提供、可以公開的資料回答；資料之間說法不同時，以您確認過的 Q&amp;A 為準。資料裡沒有的事不承諾，沒把握的問題轉給您。上線後我們看真實對話，把答不好的問題補進 Q&amp;A。', None),
   ('LINE AI 客服多少錢？', '月費 NT$1,190 起（未稅），按月計費、隨時可以取消。入門 NT$1,190／月，免設定費；輕量 NT$2,490／月，首次設定 NT$9,900；標準 NT$4,900／月，首次設定 NT$19,900；企業 NT$9,900／月起。', ('看方案與價格', '/line-ai/#pricing')),
   ('Facebook 和 Instagram 怎麼收費？什麼時候能用？', 'Facebook 和 Instagram 是同一個方案，Instagram 不另外收費：月費 NT$790（未稅），含每月 300 位不同的客人；首次設定 NT$3,000（只收一次）。目前開放預約，預約不收費；Meta 審核通過後依預約順序開通，開通後的下個月 1 日才開始計費。', ('看價格與條件', '/facebook-ai/#pricing')),
   ('客人想找真人怎麼辦？我還能自己回覆嗎？', '客人說想找真人，或問到報價、合約、付款、客訴，AI 會告訴客人負責人已收到通知，同時寄一封附上對話內容的 Email 給您。您隨時都可以自己回覆。', None),
  ],
  form_h2='想讓客人半夜傳訊息，也有正確回答？',
  form_intro='告訴我們您的客人最常問什麼，1–2 個工作天內回覆。',
  form_more=('看 LINE AI 方案', '/line-ai/#pricing'),
  form_ph='您的行業、客人最常問的問題、目前用 LINE、Facebook 還是 Instagram 接客人',
  ld_type='AI customer service and AI workflow automation',
 ),
 'en': dict(
  title='AI Solutions &amp; Intelligent Support: LINE, Facebook and Instagram AI | Ship to Live',
  desc='AI for customer service and everyday workflows. AI assistants for your LINE Official Account, Facebook Page and Instagram answer customers from your own Q&amp;A and hand quotes, complaints and anything unsure to a person.',
  crumbs=['Services & Solutions', 'AI Solutions & Intelligent Support'],
  h1='AI Solutions &amp; Intelligent Support', en='',
  sub='Bring AI into daily operations, customer support and data processing.',
  lede='Customers on LINE, Facebook and Instagram mostly ask the same few things. The AI answers in seconds from the Q&amp;A you give it. Quotes, complaints and anything it is unsure about come back to you.',
  b1='Add us on LINE and try it', b2='See the three channels',
  lc=dict(label='Sample screen: late at night a customer asks a sample bakery on LINE about opening hours and cake orders and the AI answers right away; when they ask for a bulk-order quote, the AI says the owner has been notified',
          av='B', name='Sample Bakery', oa='Official', day='Today 23:42',
          msgs=[('c', '23:42', 'Are you open Saturday? How early do I need to order a birthday cake?'), ('a', '23:42', 'Yes, Saturday 10:00 to 19:00. Please order whole cakes at least 3 days ahead. You can send us the date, size and flavor right here.'),
                ('c', '23:44', 'Can I get a quote for 80 snack boxes for our office?'), ('a', '23:44', "The owner quotes bulk orders personally. I've let them know, and they'll reply to you here on LINE.")],
          note='✓ Owner notified · chat sent by email', input='Type a message'),
  hero_cap="Sample screen: a sample bakery's LINE Official Account (sample chat)",
  ch_h2='Three channels', ch_lede='The same approach, where your customers already message you.',
  channels=[
   dict(dot=LINE_DOT, h='LINE Official Account + 24/7 AI customer service', p='For shops, clinics, tutoring centers, professional firms and B2B companies. We set up your LINE Official Account, and the AI answers customers from your own Q&amp;A.',
        pr='From US$39 a month · billed monthly · cancel any time. In Taiwan dollars, plans start at NT$1,190 a month before tax.', sm=None, go=('About LINE AI customer service', '/line-ai/')),
   dict(dot=FB_DOT, h='Facebook Page + 24/7 AI customer service', p='A customer messages your Page at midnight. The AI answers from the answers you gave it.',
        pr='NT$790 per month before tax (about US$25), setup NT$3,000, once · We are taking reservations now, and reserving costs nothing.', sm=('See price and terms', '/facebook-ai/#pricing'), go=('About Facebook AI customer service', '/facebook-ai/')),
   dict(dot=IG_DOT, h='Instagram + 24/7 AI customer service', p='A customer sends you a DM late at night. The AI answers from the answers you gave it. Instagram and your Facebook Page are one plan, and Instagram costs nothing extra.',
        pr='We are taking reservations now, and reserving costs nothing.', sm=None, go=('About Instagram AI customer service', '/instagram-ai/')),
  ],
  shared='One Q&amp;A updates the answers on LINE, Facebook and Instagram.',
  wf_h2='AI inside your workflow, too',
  wf_p='We bring AI into document handling, data cleanup and everyday workflows: document handling, customer replies, data matching.',
  wf_sub='The LINE AI can read live data from a Google Sheet (stock, prices, open spots) on Light plans and up. Read-only lookups in an online shop, POS or booking system are an add-on; the AI never touches customer records, places orders or takes payment.',
  wf_cta='Talk about AI automation', wf_cap='Illustration: messages from LINE, Facebook and Instagram answered by one AI from your information',
  sf_h2="What the AI does, and what it won't do", sf_lede='The AI handles the common questions well and passes anything that needs judgment to you. You can step in at any time.',
  yes_h='What the AI does', no_h="What the AI won't do",
  yes=['Answers common questions in seconds, at night and on holidays too.', 'Replies in the language the customer uses.', 'Answers only from the public information you provide.', 'For quotes, complaints, or a customer asking for a person, it notifies the owner and emails you the conversation.'],
  no=['Ask customers for passwords, card numbers or ID numbers.', "Promise anything that isn't in your information, such as prices, discounts or delivery dates.", "Guess when it isn't sure. It passes the question to you."],
  fit_h2='Who it fits',
  fit=[dict(icon='user', h='Shops, restaurants and studios', p='Hours, prices and how to book: the same questions every day.'),
       dict(icon='lock', h='Clinics and professional firms', p='LINE says its built-in AI chatbot may not be available for some industries, such as medical, legal or finance, and our plans work for them. Questions that need professional judgment go to you.'),
       dict(icon='train', h='Tutoring centers and care homes', p='The AI answers the routine questions parents and families send at night; sensitive questions go to a person.'),
       dict(icon='team', h='B2B companies', p='Many questions, and a Q&amp;A that keeps growing.')],
  demo_h2='Our own LINE account works this way',
  demo_p='Our LINE Official Account runs this setup. Send it a message and the AI replies within seconds. Ask about a quote, a contract or payment, or say you want a person, and the owner is notified and replies to you personally.',
  demo_b=('Add us on LINE and try it', 'Or try it with your own Q&amp;A in the free demo'),
  em=dict(label='Sample screen: the email the owner gets when a customer asks for a quote, with the conversation between the customer and the AI', frm='From: LINE AI assistant', subj='A customer needs your reply: bulk order quote',
          p="A customer on Sample Bakery's LINE needs a reply from you.", why='Reason: quote', time='23:44',
          log=[('Customer', 'Can I get a quote for 80 snack boxes for our office?'), ('AI', "The owner quotes bulk orders personally. I've let them know, and they'll reply to you here on LINE.")], btn='Reply in LINE Official Account',
          cap='Sample screen: the email the owner gets on a hand-off (sample chat)'),
  pr_h2='How we set it up: four steps to launch',
  steps=[('Set up the account', '', 'We apply for and set up the account. Already have one? We connect to it.'),
         ('You send your Q&amp;A, we build the knowledge base', '', 'About 10 of the questions customers ask most is enough.'),
         ('Test it with you on real questions', '', 'It goes live once you approve the answers.'),
         ('Launch, then improve monthly', '', 'We read real conversations and add the questions it answered poorly.')],
  pr_note='Facebook and Instagram need Meta approval first; accounts go live in the order reserved.',
  faq=[
   ('Do I need a LINE Official Account already?', "No. If you don't have one, we apply for it and set it up. If you already have one, we connect to it. You don't need to open a new account.", None),
   ('Will the AI make things up?', "The AI answers only from information you give it and are happy to make public, and when sources disagree, the Q&amp;A you approved wins. It doesn't promise anything that isn't in that information, and when it isn't sure, it passes the question to you. After launch we read real conversations and add the questions it handled poorly to your Q&amp;A.", None),
   ('How much does LINE AI customer service cost?', 'Starter is US$39 a month with no setup fee; Light (US$79 a month) and Standard (US$159 a month) add a one-time setup fee of US$299 and US$599; Enterprise starts at US$319 a month. Paid in Taiwan dollars, plans start at NT$1,190 a month before tax.', ('See the plans', '/line-ai/#pricing')),
   ('How are Facebook and Instagram priced, and when can I start?', 'Facebook and Instagram are one plan, and Instagram costs nothing extra: NT$790 per month before tax (about US$25), including 300 different customers a month, plus a one-time setup of NT$3,000. We are taking reservations now, and reserving costs nothing. When Meta approves the app, accounts go live in the order reserved, and billing starts on the 1st of the month after you go live.', ('See price and terms', '/facebook-ai/#pricing')),
   ('What happens when a customer wants a person? Can I still reply myself?', 'When a customer asks for a person, or asks about a quote, contract, payment or complaint, the AI tells them the owner has been notified and sends you an email with the conversation. You can reply yourself at any time.', None),
  ],
  form_h2='Want customers who message at midnight to get the right answer?',
  form_intro='Tell us what your customers ask most. We reply within 1–2 business days.',
  form_more=('See LINE AI plans', '/line-ai/#pricing'),
  form_ph='Your business, the questions customers ask most, and whether they reach you on LINE, Facebook or Instagram',
  ld_type='AI customer service and AI workflow automation',
 ),
}


def render(lang):
    c, t = C[lang], NAV[lang]
    L = lambda p: live(lang, p)
    x = c['lc']
    msgs = ''.join(f'<div class="lc-r c"><small>{tm}</small><p class="lc-m">{m}</p></div>' if w == 'c' else f'<div class="lc-r a"><p class="lc-m">{m}</p><small>{tm}</small></div>' for w, tm, m in x['msgs'])
    hero_vis = (f'<div class="lc" role="img" aria-label="{x["label"]}"><div aria-hidden="true"><div class="lc-top"><span class="lc-av">{x["av"]}</span><b>{x["name"]}</b><span class="lc-oa">{x["oa"]}</span></div>'
                f'<div class="lc-body"><span class="lc-day">{x["day"]}</span>{msgs}<span class="lc-note">{x["note"]}</span></div><div class="lc-in">{x["input"]}</div></div></div>')
    chs = ''.join(f'<li><article class="ch">{ch["dot"]}<h3>{ch["h"]}</h3><p>{ch["p"]}</p><p class="pr">{ch["pr"]}</p>'
                  + (f'<p class="sm">{il(ch["sm"][0], L(ch["sm"][1]))}</p>' if ch['sm'] else '')
                  + f'<p class="go">{tlink(ch["go"][0], L(ch["go"][1]))}</p></article></li>' for ch in c['channels'])
    channels = f'<ul class="chs rv">{chs}</ul><p class="shared rv">{c["shared"]}</p>'
    wf = split(f'<p class="lead-b">{c["wf_p"]}</p><p class="lede">{c["wf_sub"]}</p><div class="btns" style="margin-top:24px">{btn(c["wf_cta"], href(lang, "system-integration"))}</div>',
               f'<figure class="wf-vis" role="img" aria-label="{c["wf_cap"]}">{V_AI}</figure><p class="fine">{c["wf_cap"]}</p>')
    wd = (f'<div class="wd rv"><div class="yes"><h3><i aria-hidden="true">✓</i>{c["yes_h"]}</h3><ul>{"".join(f"<li>{y}</li>" for y in c["yes"])}</ul></div>'
          f'<div class="no"><h3><i aria-hidden="true">✕</i>{c["no_h"]}</h3><ul>{"".join(f"<li>{n}</li>" for n in c["no"])}</ul></div></div>')
    e = c['em']
    log = ''.join(f'<p><b>{a}</b>{b}</p>' for a, b in e['log'])
    em = (f'<figure class="em"><div class="box" role="img" aria-label="{e["label"]}"><div aria-hidden="true"><div class="em-top"><small>{e["frm"]}</small><b>{e["subj"]}</b></div>'
          f'<div class="em-body"><p>{e["p"]}</p><div class="em-meta"><span class="hot">{e["why"]}</span><span>{e["time"]}</span></div><div class="em-log">{log}</div><span class="em-btn">{e["btn"]}</span></div></div></div>'
          f'<figcaption class="demo-tag">{e["cap"]}</figcaption></figure>')
    demo = split(f'<p class="lead-b">{c["demo_p"]}</p><div class="btns" style="margin-top:24px">{btn(c["demo_b"][0], LINE_URL)}</div>'
                 f'<p style="margin-top:8px">{tlink(c["demo_b"][1], L("/line-ai/demo/"))}</p>', em)
    process = steps(c['steps']).replace('<ol class="steps rv">', '<ol class="steps s4 rv">', 1) + note(f'<p>{c["pr_note"]}</p>')
    faq_html, ents = faq_items([(q, a, (m[0], L(m[1])) if m else None) for q, a, m in c['faq']])
    sections = [
        section('channels', c['ch_h2'], channels, lede=c['ch_lede'], muted=True),
        section('workflows', c['wf_h2'], wf),
        section('safety', c['sf_h2'], wd, lede=c['sf_lede'], muted=True),
        section('fit', c['fit_h2'], cap_grid(c['fit'], cols=2)),
        section('demo', c['demo_h2'], demo, muted=True),
        section('process', c['pr_h2'], process),
        section('faq', '常見問題' if lang == 'zh' else 'FAQ', faq_html, muted=True),
        project_form(lang, c['form_h2'], c['form_intro'] + f' {il(c["form_more"][0], L(c["form_more"][1]))}', 'ai-solutions', c['form_ph'],
                     extra=related(lang, ['system-integration', 'software', 'seo-aeo-geo']), muted=False),
    ]
    svc_ld = {'@type': 'Service', 'name': strip_tags(c['h1']).replace('&amp;', '&'), 'serviceType': c['ld_type'], 'url': BASE + href(lang, SLUG),
              'provider': ORG_REF}
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'], crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
                      h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
                      buttons=[(c['b1'], LINE_URL, 'primary'), (c['b2'], '#channels', 'ghost')],
                      visual=hero_vis, caption=c['hero_cap'], sections=sections,
                      ld=[svc_ld, {'@type': 'FAQPage', 'mainEntity': ents}], css=CSS)
