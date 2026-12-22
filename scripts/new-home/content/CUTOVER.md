# CUTOVER.md: switching www.shiptolive.com from the old layout to the new one

Content manager, 2026-12-22. Plan only; nothing here has been done. Facts behind it: `scripts/v2/build.py` (PAGES), `scripts/new-home/build.py`, `.github/workflows/deploy.yml`, `robots.txt`, `sitemap.xml`, `llms.txt`.

## 0. Principles

1. **Keep every existing URL.** New pages take over the old paths (`/new/software/` content ships at `/software/`). No path is removed, so no redirects are needed for existing pages. Only brand-new pages get new URLs.
2. **One generator owns each path.** Today `scripts/v2/build.py` writes `/`, `/software/`, `/website/`, `/crm/`, `/seo-aeo-geo/`, `/ai-visibility-engine/`, `/about/`, `/ai-search/` (and en). After cutover those slugs must be removed from v2 `PAGES` (or v2 must be told to skip them), or the next `python3 scripts/v2/build.py .` silently puts the old layout back.
3. **Cut over in one commit on a branch, merged to main in one push.** GitHub Pages deploys the whole repo root on push to main, so the switch is atomic and rollback is one `git revert`.
4. Nothing goes to main without Yufan's OK (client-facing site, not admin).

## 1. URL map (old → new)

| Live URL today (zh / en) | Preview built at | After cutover served at | Generator after cutover | Notes |
|---|---|---|---|---|
| `/` · `/en/` | `/new/` · `/en/new/` | `/` · `/en/` | new-home | Old home FAQ + contact form disappear: see §4 and §6. |
| `/software/` | `/new/software/` | `/software/` | new-home | Keep `#items`, `#work`, `#contact` anchors (linked from /new/ and articles). |
| `/website/` | `/new/website/` | `/website/` | new-home | `/website/web-design-company/` and `/website/page-design/` are articles: keep on articles.py. Keep `#work`. |
| `/crm/` | `/new/crm/` | `/crm/` | new-home | `/crm/namyang/` redirect file must survive (it is hand-written, not generated). |
| (none) | `/new/system-integration/` | `/system-integration/` | new-home | NEW URL. Add to sitemap + llms.txt. |
| (none) | `/new/ai-solutions/` | `/ai-solutions/` | new-home | NEW URL. Overview only; `/line-ai/`, `/facebook-ai/`, `/instagram-ai/` stay as is. |
| `/seo-aeo-geo/` | `/new/seo-aeo-geo/` | `/seo-aeo-geo/` | new-home | Highest-value SEO page: keep H1 topic, FAQ text (FAQPage JSON-LD), pricing block, plan anchors (`#pricing` or whatever the live anchors are; check before switching). |
| `/ai-visibility-engine/` | `/new/ai-visibility-engine/` | `/ai-visibility-engine/` | new-home | `#check` form must be byte-compatible with `assets/v2/site.js` (`form[data-form="check"]`). All ads/QR codes/outreach emails point here. |
| (none) | `/new/products/` | `/products/` | new-home | NEW URL. |
| (none) | `/new/case-studies/` | `/case-studies/` | new-home | NEW URL. |
| `/about/` | `/new/about/` | `/about/` | new-home | Keep FAQ (統編, founded 2022) and Organization/Person JSON-LD. |
| `/ai-search/` (hub) | `/new/ai-search/` | `/ai-search/` | new-home hub, articles.py for articles | articles.py currently writes the hub too: disable only the hub write. 29 article URLs under `/ai-search/<slug>/` unchanged. |
| `/line-ai/*`, `/facebook-ai/`, `/instagram-ai/`, `/line-ai/terms|refund|demo|guide/`, `/privacy/`, `/en/privacy/` | not rebuilt | unchanged | v2 build.py | Old header/footer for now (restyle later, see §7). |
| `/zh/`, `/zh/about/`, `/zh/seo-aeo-geo/` | | unchanged | hand-written | Already meta-refresh to `/`, `/about/` etc. Still valid. |
| `/new/*`, `/en/new/*` | | **delete or redirect** | | After cutover, replace each `/new/...` with a meta-refresh stub to the real URL (Yufan may have shared /new/ links), noindex, canonical to the real page. Delete stubs a month later. |

No old path changes, so **no 301s are required**. If any path does change later: GitHub Pages cannot send server 301s. The repo's pattern is a stub `index.html` with `<meta http-equiv="refresh" content="0; url=NEW">` + `<link rel="canonical" href="NEW">` + a visible link (see `crm/namyang/index.html`). Google treats an instant meta refresh like a permanent redirect; keep the stub until Search Console shows the new URL indexed. A real 301 would need Cloudflare (or similar) in front of Pages; not set up today.

## 2. What replaces scripts/v2 generated pages

- Move the eight page slugs (home, website, software, crm, seo-aeo-geo, engine, about, articles hub) out of `scripts/v2/build.py` `PAGES`. Keep line-ai, line-demo, line-terms, line-refund, facebook-ai, instagram-ai, privacy there. Keep `bundle()` (assets/v2/all.css/all.js are still used by those pages and by the engine form JS).
- `scripts/new-home/build.py` (+ `pages/<slug>.py`) gets a `--live` mode (or a path table) that writes the real paths instead of `/new/...`, sets canonical to the real URL, removes `noindex`, and turns internal `/new/...` links into real paths. Build the preview and the live output from the same source so they can't drift.
- articles.py: keep writing articles; stop writing the hub, or have it call the new hub template. Articles keep the v2 header/footer until a later restyle, but their header links (服務項目 menu, 知識庫, 聯絡我們 → `/#contact`) must still resolve after cutover (see §6, `/#contact`).
- Update `README.md` / `CLAUDE.md` "generated pages" table in the same commit so future agents edit the right source. Add a guard: v2 build.py should refuse to write a path that new-home owns.
- `DESIGN.md` describes the old visual rules (signature tag, no-kicker). Update or mark which rules apply to which generator.

## 3. Head tags per page at cutover

For every page moved to live paths:
- Remove `<meta name="robots" content="noindex, nofollow">`.
- `<link rel="canonical">` = its own live URL with `https://www.shiptolive.com/` and trailing slash.
- hreflang pairs both ways: `zh-Hant` ↔ `en`, plus `x-default` → zh (check what v2 emits today and match it; don't change locales mid-cutover).
- `og:url` = live URL; `og:image` keep `/assets/img/og-zh.png` / en equivalent.
- Unique `<title>` / description per page. Home uses the spec §7 定稿 strings (already in /new/).
- **JSON-LD: /new/ has none today. Must port** from v2 build.py `head()`: Organization (legalName 夏裕科技股份有限公司, foundingDate 2022, taxID, parentOrganization QY LLC 2016, contactPoint, sameAs list), WebSite, WebPage, BreadcrumbList on inner pages, FAQPage wherever a visible FAQ exists, Service on service pages, SoftwareApplication for the engine. Only types that match visible content; no ratings, no invented prices.
- Keep the Clarity tag, GA4 `G-5W92T6J80C`, and `https://admin.shiptolive.com/stl-track.js data-site="shiptolive"` on every page (new-home build.py already emits all three; verify each new page).

## 4. sitemap.xml, llms.txt, robots.txt, IndexNow

- **sitemap.xml**: keep all existing `<loc>`s (no path removed). Bump `<lastmod>` for every rebuilt page to the cutover date. Add `/system-integration/`, `/ai-solutions/`, `/products/`, `/case-studies/` and en twins with `xhtml:link` alternates if the file uses them. Never add `/new/...`.
- **llms.txt**: rewrite the summary and "Core services" to the six-service structure (names from FACTS.md §3), add products section (engine, Tally, Tadapop), case studies, and the new URLs. Keep: legal name, founded 2022, contact, "phone is not published". Decide on the "former CTO of TalentSmartEQ" line (FACTS C3). Replace "AI search optimization (AEO/GEO)" wording only if Yufan wants; English is not covered by the 「AI 搜尋優化」 rule.
- **robots.txt**: no change needed (it already allows `/`). If `/new/` stubs remain for a while, they carry noindex; optionally `Disallow: /new/` and `/en/new/` for AI crawlers after the stubs go.
- **IndexNow**: deploy workflow already runs `scripts/indexnow.py --changed`; it only sends sitemap URLs, so the new URLs must be in sitemap.xml in the same commit. After deploy, submit the sitemap in Google Search Console and request indexing for `/`, `/seo-aeo-geo/`, `/ai-visibility-engine/` and the 4 new pages.
- Log the switch in `/log` (log.html) if that is still the change-log habit.

## 5. Forms and tracking (must work on day one)

| Thing | Today | After cutover check |
|---|---|---|
| Free AI check | `/ai-visibility-engine/#check`, `form[data-form="check"]` → `https://admin.shiptolive.com/api/contact` (assets/v2/site.js) | Same field names, same endpoint, same success/error messages, privacy note. Verify with a request to a non-production test or by reading the network call with submit disabled; do NOT send test data to production unless Yufan agrees and tags it. |
| Project form | `/#contact` on old home, and `#contact` on /software/, /website/, /crm/ (`form[data-form="project"]`, `?need=` preselect) | **/new/ has no form.** The new home's "討論您的專案 / 預約專案諮詢" go to `/#contact`, which will not exist once the home is replaced. Need a contact section on the new home (id="contact") or a `/contact/` page, before switching. Articles and LINE/FB/IG pages also link `/#contact`. |
| Booking | `https://calendly.com/yufansapp/20min` | Same link everywhere. |
| `assets/booking.js` | bundled into `assets/v2/all.js` on every old page: first-touch referrer/UTM (`localStorage.stl_first_touch`, read by the lead forms), booking-click logging to `/api/track`, Calendly popup + finished-booking recording | **Missing on all /new/ pages today.** Must be loaded on every new page or lead attribution and booking tracking stop at cutover. |
| LINE AI subscribe buttons | `assets/v2/x-line-sub.js` flips 「即將開放」 → 「立即訂閱」 via `/api/subscribe/status` | Only on /line-ai/ (stays v2). If any new page shows plan buttons, include it. |
| LINE float button | `@shiptolive` | Present on every new page; must not cover CTAs at 360px. |
| GA4 / Clarity / stl-track.js | every v2 page | every new page (grep the built HTML for all three). |
| AI-referral tracking | stl-track.js feeds admin "AI 帶來訪客" | Same `data-site="shiptolive"`. |
| Events | site.js sends whatever it sends today | Spec §8 events (project_form_submit, ai_check_form_submit, …) are nice-to-have; don't break existing GA conversions first. |

## 6. Pre-switch checklist (all must be true)

Content
- [ ] All 11 inner pages zh + en reviewed in REVIEW.md with zero open must-fix items.
- [ ] Every price / time / claim on new pages matches FACTS.md; FACTS conflicts C1–C5 answered by Yufan.
- [ ] No Travis / TalentSmart / LEADx / WU LAW / Queenie / gohike / 山行接駁 strings in any built page (`grep -ri` over the output).
- [ ] No 「AI 搜尋優化」 in visible zh copy; no 「免費試用」 near LINE AI; no 「前 N 名」, client counts, or mention rates; no "2026" next to founded/成立; no `——` / `—` in visible copy.
- [ ] Every demo number / screenshot labeled 示意資料 / sample data.
- [ ] NT$699 offer text: either removed from new pages or the cutover happens before 2026-12-31 with an end date shown.

SEO
- [ ] Each moved page keeps its H1 topic and main keyword (e.g. /seo-aeo-geo/ still says AI SEO / AEO / GEO in H1 area; /website/ still says 網站建置; /crm/ still says Payload CMS).
- [ ] Old FAQ answers that AI engines quote (home FAQ, about FAQ, seo-aeo-geo FAQ, engine FAQ) still exist somewhere on the site with FAQPage JSON-LD. Home FAQ items ("夏裕科技提供哪些服務？", free-check requirements, payment flow, website/software FAQs) should move to /about/ or the matching service page, not vanish.
- [ ] JSON-LD present and valid (Rich Results Test) on home, about, seo-aeo-geo, engine, services.
- [ ] canonical + hreflang correct on all pages (script: every page's canonical == its URL; every hreflang target returns 200 and points back).
- [ ] No noindex left on live paths; noindex present on any `/new/` stubs.
- [ ] Internal link crawl from `/` and `/en/`: zero 404s, zero links to `/new/`.
- [ ] Baseline recorded before switch: Search Console clicks/impressions for top pages (last 28 days), GA4 sessions + form conversions, latest AI曝光引擎 check for shiptolive itself.

Function
- [ ] `booking.js` loaded on every new page; a lead submitted from a new page arrives in admin with referrer/landing filled.
- [ ] `<title>` of every moved page equals the live title unless Yufan approved a change (REVIEW cross-cutting 2).
- [ ] Engine `#check` and project form submit correctly (one tagged test with Yufan's OK, or network inspection).
- [ ] `/line-ai/`, `/facebook-ai/`, `/instagram-ai/`, article pages: header nav and `/#contact` links still land somewhere valid.
- [ ] Desktop + phone screenshots of every page (GX10 pagecheck per Yufan's rule), no horizontal overflow at 360/390/768/1024/1440, LINE button not covering buttons.
- [ ] `python3 scripts/v2/build.py .` run after the switch does NOT rewrite any new page (guard works).

## 7. Switch steps

1. Branch `cutover-new-layout` from main.
2. new-home build in live mode → writes real paths; remove those slugs from v2 PAGES; disable articles hub write; add JSON-LD; add contact section/page.
3. Replace `/new/*` and `/en/new/*` with refresh stubs (noindex, canonical to live).
4. Update sitemap.xml (lastmod + 4 new URLs ×2), llms.txt, README/CLAUDE.md tables.
5. Run local checks (§6), GX10 pagecheck on a local server.
6. Show Yufan the branch preview; merge to main only after his OK. Push → GitHub Pages deploy (~1–2 min) → IndexNow runs.
7. Post-deploy: curl each live URL for 200 + no noindex; submit forms test (with OK); Search Console sitemap resubmit + URL inspection for key pages; watch Clarity for JS errors for 24 h.
8. Watch Search Console coverage and AI-referral visits for 2–4 weeks against the baseline.

## 8. Rollback

- Whole switch is one merge commit: `git revert -m 1 <merge>` on main and push. GitHub Pages redeploys the old generated files within minutes. Because old paths never changed, no redirect cleanup is needed.
- If only one page is broken: rebuild that slug with v2 (`git checkout <pre-cutover> -- <path>/index.html`) and push; the rest stays new.
- Keep the pre-cutover commit hash in the log.
- Don't delete `scripts/v2/bodies/` for the eight moved pages until 30 days after cutover.

## 8b. Later (not blockers)

- Restyle article pages, LINE/FB/IG pages, privacy and terms into the new design (they keep the old header meanwhile; header must at least list the six services with links that resolve).
- Contact page with six-service routing (spec §8) if the home section is the stopgap.
- Spec §7 insight categories beyond AI SEO: don't create empty category pages.
