# Redesign preview: how pages are built

Preview of the new shiptolive.com layout under `/new/` (zh) and `/en/new/` (en). Everything is noindex, nofollow, not in sitemap.xml or llms.txt, and not linked from live pages.

Going live is one command, `python3 scripts/new-home/cutover.py` (not run yet; Yufan decides when). See `content/CUTOVER.md`. It builds the same pages with `build.py --live` (real paths, no noindex), turns `/new/` into redirect stubs, updates sitemap.xml, llms.txt and robots.txt, and writes the `LIVE` marker. Once `scripts/new-home/LIVE` exists, `build.py .` builds live by default and `scripts/v2/build.py` no longer writes the routes or articles this generator owns.

```
scripts/new-home/
  build.py      finds home.py + pages/*.py and writes <path>/index.html for zh and en
  common.py     routes, icons, site-wide labels, header, footer, <head>, components, inner_page()
  home.py       the home (/new/, /en/new/)
  pages/<slug>.py   one module per inner page (zh + en copy inside)
  articles.py   every article (AI SEO, LINE AI and website guides) in the new layout, at its live path under /new/
  keyword_method.py   「先用關鍵字選優化目標」 section, shared by the home and pages/website.py (needs its CSS and motion.js)
  pics.py       small moving pictures on the service cards, in place of icons (`cap_grid(pics(lang, items, ['site', ...]))`)
  home.css      tokens, buttons, header, footer, home sections, service/product/case cards (shared by every page)
  pages.css     inner-page components (hero, breadcrumb, capability cards, FAQ, form, tables, hub...)
  home.js       header menus, phone menu, reveal-on-scroll (every page)
  motion.css, motion.js   home page only: hero entrance, card reveals, process line, hero cards and sample report (copy: hx_*, rp in home.py)
  forms.js      project / free-check form submit, same endpoint and messages as assets/v2/site.js (inlined only when a page has a form)
  forms.css     form styles (inlined with forms.js when the body has data-form=, home included)
  content/      copy decks from the content team (read them, don't edit them here)
```

## Build and check

```sh
python3 scripts/new-home/build.py .               # all pages
python3 scripts/new-home/build.py . crm about     # only these slugs
python3 scripts/new-home/build.py . articles      # only the articles (or name article slugs, e.g. geo-cost)
python3 -m http.server 8000                       # then open http://localhost:8000/new/
```

Commit the module and the generated `new/<slug>/index.html` + `en/new/<slug>/index.html` together. Never edit the generated HTML.

## The article list (技術觀點), /insights/

Since 2026-12-30 the list lives at `/insights/` and `/en/insights/` (route key and module are still `ai-search`). The articles did not move: they stay under `/ai-search/<slug>/`, `/line-ai/<slug>/` and so on. `ai-search/index.html` and `en/ai-search/index.html` are redirect pages written by `build.py`; the real 301 is a Cloudflare redirect rule for exactly those two addresses, never for the articles under them. Every article card shows a picture and one-line summary from `art/` (`set_a.py`, `set_b.py`; build.py writes the SVG files to `assets/v2/img/insights/`). For each new article add an entry with drawing, zh and en alt text and summary; without one the card shows its category's cover picture.

## Add a page

1. Pick the slug from `NEW` in `common.py` (all page-map routes are already there: software, website, crm, system-integration, ai-solutions, seo-aeo-geo, ai-visibility-engine, products, case-studies, about, ai-search, line-ai). The slug decides the path: `/new/<slug>/` and `/en/new/<slug>/`.
2. Create `pages/<slug>.py`. Copy `pages/software.py` as a starting point. Shape:

```python
from common import *

SLUG = 'system-integration'          # must be a key of common.NEW

C = {                                # all copy lives here, plain strings / lists / dicts, one dict per language
 'zh': dict(title='...', desc='...', crumbs=['服務與解決方案', '系統整合與流程自動化'], h1='...', en='System Integration & Automation',
            sub='...', lede='...', items=[dict(icon='link', h='...', p='...', link=('...', '@crm'))], faq=[('Q', 'A')], ...),
 'en': dict(...),
}

def render(lang):                    # returns the full HTML document
    c = C[lang]
    u = lambda v: url(lang, v)       # '@crm' -> /new/crm/ or /en/new/crm/
    faq_html, faq_ld = faq_section(lang, c['faq'])
    return inner_page(lang, SLUG, title=c['title'], desc=c['desc'],
        crumbs=[(c['crumbs'][0], None), (c['crumbs'][1], None)],
        h1=c['h1'], en=c['en'], sub=c['sub'], lede=c['lede'],
        buttons=[('討論您的專案', '#contact', 'primary'), ('預約免費諮詢', CAL, 'ghost')],
        visual=frame(shot('con', 'alt text', big=True)), caption='示意資料',
        sections=[section('items', '服務項目', cap_grid(c['items']), muted=True), faq_html,
                  project_form(lang, '...', '...', 'system-integration', 'placeholder')],
        ld=[faq_ld])
```

3. Run the build. `build.py` imports every `pages/*.py` (files starting with `_` are skipped), checks `SLUG` is in `NEW`, and writes both languages.
4. Check it (see "Verify" below).

Nothing else needs editing: header, footer, the home and every other page already link to `/new/<slug>/` through `href()`.

## Pages ported from the old layouts (2026-12-25)

- `/facebook-ai/`, `/instagram-ai/` (+en): full new-design pages, `pages/facebook_ai.py` and `pages/instagram_ai.py` through `pages/_meta_ai.py`. Like `line_ai.py`, every word, price, the NT$699 offer markup (`data-promo`, `<template data-norm>`, `data-promo-end`) and the `data-fb-reserve` buttons are read from `scripts/v2/bodies/<lang>/{facebook,instagram}-ai.html` at build time; the page loads `x-line-sub.js`, `x-fb.js` and `x-fb.css`. The /instagram-ai/ mascot motion layer (x-ig-b) is not carried over.
- `/line-ai/demo|terms|refund/`, `/privacy/`, `/geo-guide/` (+en), `/ideas/`, `/ai-video/how-to-pick-video-topics/`, `/ai-video/tadapop-video-research/`: the old body word for word inside the new header and footer, `pages/wrapped.py` + `legacy.py`. Old CSS is scoped to `.lgc`, new CSS skips `.lgc`. Sources: v2 bodies (edit in `scripts/v2/bodies/`) or the hand-written copies in `scripts/new-home/legacy/*.html` (edit there). `ideas` and the ai-video pages are English-only at root paths (`NEW_LANGS`, `ROOT_PATH_EN`).
- Left alone on purpose: `/start/*` (ad landers), `/ig/`, `/ai-video/` and tadapop-promo pages (noindex, standalone), client demos.
- `/ai-check/` (instant AI check, zh only) is standalone and hand-written, but public since 2026-12-30: indexed, in sitemap.xml, linked from the zh home and /seo-aeo-geo/ heroes through `common.QUICK_CHECK`. The check, its caps (10 per rolling 24 hours in total, 1 per email, 3 per IP) and the email to Yufan are in shiptolive-admin `app/api/instant-check`.
- `build.py` now always writes into this repo: run it with no arguments or with route keys (`build.py facebook-ai privacy`). `scripts/v2/build.py` builds only the all.css/all.js bundle.

## Links

- Always link through the route map: `href(lang, key, anchor='')`, or `url(lang, '@key#anchor')` for links stored in content dicts.
- `contact` is special: `href(lang, 'contact')` = the project form on the preview home, `/new/#contact` (`/en/new/#contact`). Use `'@contact'` for every 聯絡我們 / 討論您的專案 / 預約專案諮詢 link that should land on the home form; a page with its own form can use `'#contact'`.
- `line-ai` is a NEW page (pages/line_ai.py): its copy, prices and pricing markup are read from the live body `scripts/v2/bodies/<lang>/line-ai.html` at build time, so edit the live body and rebuild both. `/line-ai/<article>/` paths stay article copies; `/line-ai/demo/`, `/terms/`, `/refund/` stay live.
- `NEW` = preview pages. `LIVE` = live paths (privacy, `/line-ai/`, `/facebook-ai/`, `/instagram-ai/`, `/geo-guide/`, article URLs); a LIVE key whose page has a preview copy (articles) resolves to the copy through `preview()`. Need another live target? Add a key to `LIVE`.
- Live paths written straight into content (e.g. `/ai-search/geo-cost/`) must go through `preview()` (or `url()`), never into `href=` raw.
- External links (`https://...`) open in a new tab automatically (`ext()`).

## Articles (articles.py)

- Source: the live article files `scripts/v2/bodies/<zh|en>/articles/*.html` (front-matter + body), loaded once into `common.ARTICLE_SRC`. Edit an article there, then run both builds (`scripts/v2/build.py` for live, this one for the preview). Never edit the article text here.
- Output: `preview(live path)`, e.g. `/ai-search/geo-cost/` -> `/new/ai-search/geo-cost/`, `/en/line-ai/guide/` -> `/en/new/line-ai/guide/`.
- Page: dark hero (首頁 / 技術觀點 / title, category, H1, dek, dates, reading time), TOC rail (sticky on desktop, collapsed on phones), body unchanged except internal links, related articles (same picks as live), `dual_cta`. JSON-LD: BreadcrumbList + Article at the preview URL + the article's own `ld` (FAQPage, HowTo) with site URLs moved to the preview.
- `preview(u)` in common.py maps a live internal URL to its preview copy when one exists (home, the NEW pages, the article hubs, every article); anything else (/line-ai/, /privacy/, /geo-guide/...) stays live. `href()` for LIVE keys and `url()` for plain paths go through it, so a link to an article from any page lands on the preview copy. In live mode (`common.LIVE_MODE`: `build.py --live` or the `LIVE` marker) `preview()` returns `u` and `href()` drops the `/new` prefix, so the same code writes the real site.

## Helpers (common.py)

| Helper | What it renders |
|---|---|
| `inner_page(lang, slug, ...)` | Whole document: `<head>` (noindex, canonical, hreflang, OG, GA, stl-track.js, Clarity, same tags as live), `/assets/booking.js` (first-touch, booking clicks, Calendly completion, as live via all.js), header, dark hero with breadcrumb, your sections, footer, JS. Adds BreadcrumbList JSON-LD; pass more in `ld=[...]`. `css=` adds page-only CSS. |
| `section(sid, h2, inner, lede='', muted=False, center=False, foot='')` | Standard section, one H2 (`id="<sid>-h"`). `muted` = grey band. Alternate muted / white. |
| `cap_grid(items, cols=3)` | Capability cards. items: `dict(icon=, h=, p=, link=(label, url))`; icon is a key of `ICONS` (`code web link ai rd full team globe app cal tool db lock user move search lang refresh edit train eye coin codebase`). |
| `check_list(items, cols=2)` | Short check-mark points. |
| `split(left, right, flip=False)` | Two columns (text + visual). |
| `svc_card(lang, key, vis)` + `svc_grid(cards)` | Service card exactly like the home. |
| `prod_card(...)` | Product card like the home. |
| `case_card(cat, name, desc, vis, url=None, go='', demo='')` + `case_grid(cards, cols=3, feature_first=False)` | Work / case cards. No url = plain card (internal systems). `demo=NAV[lang]['demo']` adds the 示意資料 tag. |
| `steps(items)` | Numbered process (title, en subtitle or '', text). |
| `faq(items)` / `faq_section(lang, items, ...)` | Accordion + FAQPage JSON-LD. |
| `table(head, rows)` | Comparison table; stacks into cards on phones. |
| `hub(core, core_sub, left, right, label)` | "One system, tools around it" diagram. |
| `note(html)` | Small aside box under a section. |
| `cta_band(h, p, primary, secondary=None, ai=False)` | Closing CTA box (dark, or orange for the AI check). |
| `related(lang, keys)` | "Other services" link strip. |
| `line_link(lang, topic='', label='')` / `line_band(lang)` | LINE button / closing LINE block (copy in `LINE_COPY`). No topic = the free AI check, the same offer as the engine page `#check` form: change both together. A topic = a question about that service. On phones `home.js` opens the chat with the message typed in; on computers the link shows LINE's QR code. Hero LINE buttons are zh only (few English visitors use LINE); the closing block is in both languages. Keep `line.me/` in the href so `assets/booking.js` records the click. |
| `project_form(lang, h2, intro, selected, placeholder, extra='', muted=True, note='')` | Project form, `id="contact"`. Same endpoint, field names, honeypot and messages as the live forms; the six services + 其他需求 as the topic (admin stores the topic as free text, so new labels are fine). `selected=None` preselects nothing. |
| `dual_cta(lang)` | The home S09 pair (有新的科技專案構想？ → home form, 想知道 AI 會不會推薦您？ → free check). Copy comes from `home.T`. |
| `inner_page(..., eyebrow='', lede=...)` | `eyebrow` = small line above the H1; `lede` may be a list (one paragraph each). |
| Shared classes in pages.css | `.tag-f` (flag pill), `.cs-filter` (filter chips), `.il` (inline text link, also on dark), `.page-hero .eyebrow`. Don't copy these into page CSS. |
| `ORG_REF` | Use as `Service.provider` in page JSON-LD: points at the Organization node (`/#org`) the home carries (`org_ld()`, ported from v2). |
| `shot(key, alt, big=False)` / `img(...)` / `frame(inner, bar, cls)` / `phone(src, w, h)` | Real screenshots from `/assets/v2/img/work/` (`<key>-card.webp` 640x400, `<key>-desktop.webp` 1200x750), browser frame, phone overlay. |
| `NAV[lang]`, `SERVICES[lang]`, `service(lang, key)` | Site-wide labels and the six services (names, en subtitle, card text). |

Free AI check form (engine page): copy the live `#check` markup from `scripts/v2/bodies/<lang>/engine.html` into the page; `forms.js` already handles `form[data-form="check"]` exactly like `assets/v2/site.js`.

## Rules (from the brief, spec and FACTS.md)

- Copy comes from the live pages, `content/<slug>.md` decks and `content/FACTS.md`. No new prices, counts, results, reviews, cases or features.
- Say 「AI SEO」, never 「AI 搜尋優化」 in visible copy. No em dashes. Never gohike / 山行接駁. WU LAW / Queenie: only the plain website card on case-studies (Yufan 2026-12-25); no logo, results or AI screenshots anywhere. Travis Bradberry: shown as a website case (website hero, first case card) since 2026-12-25 on Yufan's OK; no traffic or results numbers, nobody else credited. Founded 2022.
- Demo screens carry 示意資料 / Sample data. Real screenshots only.
- Consult button: 「預約免費諮詢」 / "Book a free consultation" (length not stated until FACTS C1 is decided). Free check button: 「免費 AI 曝光檢測」 / "Free AI Visibility Check". Project button: 「討論您的專案」 (or 「預約專案諮詢」) / "Discuss Your Project".
- AI SEO price outside /seo-aeo-geo/ (articles too): only 「每月 NT$3,900 起（未稅）」; plan contents and contract length are discussed on the call.
- Time-limited offers (the NT$699 LINE AI limited-time offer, until 2027-01-31): never in meta or JSON-LD. In visible copy, put the attribute `PROMO_ATTR` (common.py, `data-promo-until="<the /line-ai/ data-promo-end>"`) on the element; `PROMO_JS` (added automatically by `inner_page()` and `articles.py`) removes it after the offer ends, or swaps in a `<template data-norm>` placed right after it. In article sources write the same attribute literally; the build stops if the date differs from /line-ai/.
- zh and en change together.

## Verify

- Build, serve, open the page zh + en at 1440 and 390 wide; check 360 / 768 / 1024 for horizontal overflow.
- Every internal link on `/new/*` must resolve (no 404 inside `/new/`); anchors must exist.
- `grep -iE 'wu ?law|queenie|gohike|山行|AI 搜尋優化|—'` over the generated HTML returns nothing.
- Home stays as it is unless you mean to change it: diff `new/index.html` before and after.
