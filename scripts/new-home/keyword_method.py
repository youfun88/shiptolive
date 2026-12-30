"""「先用關鍵字選優化目標」section, shared by the home and /website/ (2026-12-30, Yufan: stress that websites start from a system).
Topic -> keywords -> monthly searches -> targets -> pages, the same order as 優化計畫 in the admin. The board is a sample
(invented business and numbers) and always carries the demo label. How we score keywords stays off the site.
The markup is the finished state; motion.js play('.kw') replays [data-k] in order. Without JS or with reduced motion it stays complete.
"""
from common import *

C = {
 'zh': dict(
  h2='<span class="nb">先看客人搜尋什麼，</span><span class="nb">再決定網站放什麼。</span>',
  lede='建置網站前，我們先用每個主題下的關鍵字，選出「優化目標」，也就是網站最該回答的客戶問題。每一頁為什麼要做，您都看得到依據。',
  steps=[('列出主題和關鍵字', '從您的服務出發，找出客人會搜尋的字。'),
         ('看有多少人搜尋', '比較每個關鍵字的每月搜尋量。'),
         ('選出優化目標', '看搜尋量，也看和您的生意有沒有關係，再請您確認。'),
         ('照目標規劃頁面', '每個目標都有一頁負責回答。')],
  topic=('主題', '老屋翻新'), per='每月 {} 次搜尋', yes='選為目標', no='先不選',
  rows=[('老屋翻新費用', 1200, True), ('老屋翻新 DIY', 1000, False), ('老屋翻新推薦', 800, True)],
  goal='優化目標', page='規劃頁面', goals=[('老屋翻新要多少錢？', '費用說明'), ('老屋翻新找哪家？', '作品案例')],
  note='示意資料，以裝潢公司為例', btn=('暫停', '繼續', '重播'),
  sr='示意：以裝潢公司的「老屋翻新」主題為例。先列出三個關鍵字並比較每月搜尋量，選出「老屋翻新費用」和「老屋翻新推薦」；「老屋翻新 DIY」搜尋的人想自己動手，所以先不選。接著訂出兩個優化目標，分別規劃費用說明頁和作品案例頁。',
 ),
 'en': dict(
  h2='First, What Customers Search For. Then, What Goes on Your Website.',
  lede='Before we build, we look at the keywords under each topic and choose your targets: the customer questions your website most needs to answer. You can see the reason behind every page.',
  steps=[('List topics and keywords', 'We start from your services and find the words customers search for.'),
         ('Check how many people search', 'We compare monthly searches for each keyword.'),
         ('Choose the targets', 'We weigh search volume and fit with your business, then you confirm.'),
         ('Plan pages around them', 'Every target gets a page that answers it.')],
  topic=('Topic', 'Home renovation'), per='{} searches a month', yes='Target', no='Not now',
  rows=[('renovation cost', 1200, True), ('DIY renovation', 1000, False), ('best renovation company', 800, True)],
  goal='Target', page='Page', goals=[('How much does it cost?', 'Pricing guide'), ('Which company to hire?', 'Our projects')],
  note='Sample data for a renovation company', btn=('Pause', 'Resume', 'Replay'),
  sr='Sample: the topic “home renovation” for a renovation company. We list three keywords, compare monthly searches, and choose “renovation cost” and “best renovation company”. “DIY renovation” is left out because those people want to do the work themselves. The two targets then get a pricing guide page and a projects page.',
 ),
}

CSS = '''
.kw-sec{background:var(--color-ink);color:var(--on-dark)}
.kw{display:grid;grid-template-columns:5fr 6fr;gap:clamp(32px,5vw,72px);align-items:center}
.kw>*{min-width:0}
.kw-steps{list-style:none;margin:32px 0;padding:0;display:grid;gap:20px;counter-reset:k}
.kw-steps li{counter-increment:k;display:grid;grid-template-columns:44px 1fr;column-gap:16px}
.kw-steps li::before{content:counter(k);grid-row:1/span 2;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;border:2px solid var(--color-action);background:var(--color-action);color:#fff;font-size:18px;font-weight:750;transition:background-color .3s}
.kw.live .kw-steps li:not(.on)::before{background:transparent}
.kw-steps h3{font-size:20px;font-weight:750;line-height:1.4}
.kw-steps p{margin-top:2px;font-size:16px;line-height:1.6;color:var(--on-dark-muted)}
.kw figure{margin:0}
.kw-b{padding:clamp(18px,2.2vw,28px);border-radius:20px;background:#fff;color:var(--color-text)}
.kw-t{font-size:clamp(21px,1.9vw,26px);font-weight:800;line-height:1.35}
.kw-t small{margin-right:10px;font-size:15px;font-weight:600;color:var(--color-muted-text)}
.kw-b ul{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:10px}
.kw-r{display:grid;grid-template-columns:1fr auto;align-items:center;gap:6px 12px;padding:12px 14px;border-radius:12px;background:var(--color-muted-surface)}
.kw-r b{font-size:18px;line-height:1.4}
.kw-p{padding:3px 12px;border-radius:99px;background:#E4E9ED;color:var(--color-muted-text);font-size:15px;font-weight:700;white-space:nowrap}
.kw-p.y{background:var(--color-action);color:#fff}
.kw-v{grid-column:1/-1;display:grid;grid-template-columns:1fr auto;align-items:center;gap:12px;font-size:15px;font-weight:600;color:var(--color-muted-text);font-variant-numeric:tabular-nums}
.kw-v i{height:10px;border-radius:5px;background:#9FB0BF;transform-origin:0 50%}
.kw-v.y i{background:var(--color-brand)}
.kw-g{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px}
.kw-g div{padding:14px;border-radius:12px;border:2px solid var(--color-action);background:#FFF1EA}
.kw-g small{display:block;font-size:14px;font-weight:600;line-height:1.5;color:var(--color-muted-text)}
.kw-g b{display:block;font-size:17px;line-height:1.45}
.kw-g b+small{margin-top:8px;padding-top:8px;border-top:1px solid #F0CDBB}
.kw figcaption{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:44px;margin-top:10px}
.kw .demo-tag{background:rgba(255,255,255,.08);color:var(--on-dark-muted);border-color:var(--on-dark-border)}
.kw-btn{min-height:44px;padding:0 14px;border:0;border-radius:10px;background:none;color:var(--on-dark-muted);font:inherit;font-size:14px;font-weight:600;cursor:pointer}
.kw-btn:hover{background:rgba(255,255,255,.08);color:#fff}
.kw-btn[hidden]{display:none}
.kw-b [data-k]{transition:opacity .4s var(--ease),transform .5s var(--ease)}
.kw-v i{transition:transform .8s var(--ease)}
.kw.live .kw-b [data-k]:not(.on){opacity:0;transform:translateY(10px);transition:none}
.kw.live .kw-v:not(.on) i{transform:scaleX(0);transition:none}
@media (max-width:1023px){.kw{grid-template-columns:1fr}}
@media (max-width:479px){.kw-g{grid-template-columns:1fr}}
@media print{.kw.live .kw-b [data-k]{opacity:1!important;transform:none!important}.kw.live .kw-v i{transform:none!important}}
'''


def keyword_section(lang, button):
    """The whole dark section. button: html of the one link under the steps. The page must add CSS above and load motion.js."""
    c = C[lang]
    pause, play, replay = c['btn']
    top = max(n for _, n, _ in c['rows'])
    st = ''.join(f'<li data-k="{i}"><h3>{h}</h3><p>{p}</p></li>' for i, (h, p) in enumerate(c['steps'], 1))
    rows = ''.join(f'<li class="kw-r" data-k="1"><b>{w}</b><span class="kw-p{" y" if y else ""}" data-k="3">{"✓ " + c["yes"] if y else c["no"]}</span>'
                   f'<span class="kw-v{" y" if y else ""}" data-k="2"><i style="width:{n * 100 / top:.0f}%"></i>{c["per"].format(f"{n:,}")}</span></li>' for w, n, y in c['rows'])
    goals = ''.join(f'<div data-k="4"><small>{c["goal"]}</small><b>{q}</b><small>{c["page"]}</small><b>{p}</b></div>' for q, p in c['goals'])
    return f'''<section class="sec dark kw-sec" id="keywords-first" aria-labelledby="kw-h">
  <div class="wrap kw">
    <div>
      <h2 class="h2" id="kw-h">{c['h2']}</h2>
      <p class="lede">{c['lede']}</p>
      <ol class="kw-steps">{st}</ol>
      <div class="btns">{button}</div>
    </div>
    <figure data-watch>
      <p class="sr-only">{c['sr']}</p>
      <div class="kw-b" aria-hidden="true"><p class="kw-t"><small>{c['topic'][0]}</small>{c['topic'][1]}</p><ul>{rows}</ul><div class="kw-g">{goals}</div></div>
      <figcaption><span class="demo-tag">{c['note']}</span><button class="kw-btn" type="button" hidden data-pause="{pause}" data-play="{play}" data-replay="{replay}">{pause}</button></figcaption>
    </figure>
  </div>
</section>'''
