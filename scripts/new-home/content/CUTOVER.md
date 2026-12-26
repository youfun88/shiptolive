# CUTOVER.md: switching www.shiptolive.com to the new design

Updated 2026-12-25. The switch is one command: `scripts/new-home/cutover.py`. **It has not been run.** Yufan says when.
Audit behind it: AIS-OS `reports/new-audit/technical.md` (blockers B1 to B6).

## 0. Principles

1. **Keep every existing URL.** New pages take over the old paths (`/new/software/` ships at `/software/`). No path is removed, so no redirects for live pages. Only 4 pages get new URLs (×2 languages).
2. **One generator owns each path.** After the cutover `scripts/new-home/build.py` owns the home, the 12 inner pages, both `/ai-search/` hubs and every article. `scripts/v2/build.py` keeps line-demo, line-terms, line-refund, facebook-ai, instagram-ai, privacy and the `assets/v2/all.css|js` bundle. The `scripts/new-home/LIVE` marker enforces this.
3. **One commit, one push.** GitHub Pages deploys the repo root on push to main. The switch is atomic and rollback is one `git revert`.
4. Nothing goes to main without Yufan's OK.

## 1. The command

```sh
cd ~/Sites/shiptolive
git checkout main && git pull
python3 scripts/new-home/cutover.py --dry-run --out /tmp/stl-cutover   # rehearsal into a scratch copy; repo untouched
python3 scripts/new-home/cutover.py --commit                            # the real thing: changes + one commit, no push
git push origin main                                                    # this is the go-live
```

Without `--commit` it makes the changes and leaves them uncommitted for review. It never pushes.
It refuses to run if `scripts/new-home/LIVE` exists (already done) or the git tree has uncommitted tracked changes (`--allow-dirty` skips that).

### What it changes

| Step | Change |
|---|---|
| 1 | Removes a stray untracked preview copy under `case-studies/new/` and `case-studies/en/` if present (audit B4; someone once built with `case-studies` as the root). |
| 2 | `build.py --live`: all 93 redesign pages (13 pages ×2 + 67 articles) at the real paths. Links, canonical, hreflang, og:url and JSON-LD use real `https://www.shiptolive.com/...` URLs. No robots tag (same as v2). 4 new folders: `system-integration/`, `ai-solutions/`, `products/`, `case-studies/` (+ en). |
| 3 | Replaces all 93 `new/**/index.html` and `en/new/**/index.html` with redirect stubs: meta refresh + `location.replace` (keeps query and hash) to the real path, canonical to the real URL, `noindex`, a visible link. Same pattern as `zh/about/index.html`. |
| 4 | `sitemap.xml`: adds the 8 new URLs with zh-Hant / en / x-default alternates. Sets `<lastmod>` to the cutover date on the 85 rebuilt URLs already listed. Every other URL (geo-guide, facebook-ai, instagram-ai, line-ai demo/terms/refund, privacy, ideas, ai-video pages) stays as is. Never adds `/new/`. |
| 5 | `llms.txt`: title and summary sentence move to the six services; new "Services and solutions" overview (six services with zh names and URLs, products, case studies, insights); "Core services" becomes "Service details". All other facts stay. |
| 6 | `robots.txt`: AI-bot rule `Disallow: /crm/` becomes `Disallow: /crm/namyang/`, so the CRM service page is open to AI crawlers and only the client demo stays blocked (audit S7). |
| 7 | Writes `scripts/new-home/LIVE`. From then on: `build.py .` builds live by default and refuses `--preview`; `scripts/v2/build.py` skips home, software, website, crm, seo-aeo-geo, ai-visibility-engine, line-ai, about, the hubs and all articles (and `build()` exits if asked for one). |
| 8 | Checks every live page (no noindex, no `/new/` link, canonical and og:url = own URL, JSON-LD parses) and every stub, then prints a summary. Exits 1 on any problem. |

### After the cutover: editing pages

- Page copy: `scripts/new-home/pages/<slug>.py` or `home.py`, then `python3 scripts/new-home/build.py .` (live mode is automatic).
- Articles and the LINE AI body still live in `scripts/v2/bodies/`. Edit there, then run `python3 scripts/new-home/build.py .` (and `scripts/v2/build.py .` only if a v2-owned page changed). The hub reads its article list by rendering the v2 hubs into a temp dir, so a new article shows up on the next build.
- Delete the `/new/` stubs about 30 days after the cutover (one commit removing `new/` and `en/new/`).

## 2. URL map

| After cutover | Preview today | Live today | Note |
|---|---|---|---|
| `/` · `/en/` | `/new/` · `/en/new/` | old home | Project form at `/#contact`. |
| `/software/`, `/website/`, `/crm/`, `/seo-aeo-geo/`, `/ai-visibility-engine/`, `/about/`, `/line-ai/` (+en) | `/new/<slug>/` | old v2 pages | `/crm/namyang/` is hand-written and survives. `#check`, `#pricing`, `#vs-line` anchors present. |
| `/system-integration/`, `/ai-solutions/`, `/products/`, `/case-studies/` (+en) | `/new/<slug>/` | none | New URLs, added to sitemap + llms.txt. |
| `/ai-search/` hub + 67 articles (`/ai-search/*`, `/line-ai/{guide,qa-writing,restaurants,small-shops,tutoring}/`, `/website/{page-design,web-design-company}/`, +en) | `/new/...` | v2 articles | Same URLs, new layout. |
| `/geo-guide/`, `/facebook-ai/`, `/instagram-ai/`, `/line-ai/demo|terms|refund/`, `/privacy/`, `/ideas/`, `/ai-video/*`, `/start/*` | not rebuilt | unchanged | Old design for now. |
| `/new/*`, `/en/new/*` | | | Redirect stubs, noindex. Delete after ~30 days. |

## 3. Before running it (Yufan's OK on each)

- [ ] **Titles (audit B6).** These change. Yes or no per row, logged in AIS-OS `decisions/log.md`. If no, set the title back in `home.py` / `pages/*.py` first.
  - `/`: 「台北 AI SEO（GEO／AEO）、網站設計與軟體開發」 becomes 「客製化軟體開發、企業系統整合、網站建置與 AI SEO」 (loses the lead AI SEO keyword)
  - `/en/`: "AI Search Optimization & Websites, Taipei" becomes "Software Development, Digital Solutions & AI Technology"
  - `/about/` (+en), `/seo-aeo-geo/`, `/crm/` (+en, drops "Payload CMS"), `/ai-search/` (+en)
- [ ] **NT$699 promo (audit S10).** Ends 2026-12-31. If the cutover is close to or after that date, load `/new/line-ai/` with the clock past the end and check the prices revert cleanly.
- [ ] Record a 28-day Search Console baseline (clicks, impressions, top pages) and GA4 form conversions.
- [ ] Dry run passes (`checks all passed`), then serve it and look: `cd /tmp/stl-cutover && python3 -m http.server 8000`.
- [ ] GX10 pagecheck screenshots (desktop + phone) of `/`, `/en/`, the 4 new pages and one article on the dry-run copy.
- [ ] Stray folder in the main checkout: `ls case-studies/` should show nothing but what the cutover writes. The script removes `case-studies/new|en` itself; don't `git add -A` before it runs.

## 4. Steps

1. `cd ~/Sites/shiptolive && git checkout main && git pull` (clean tree).
2. `python3 scripts/new-home/cutover.py --dry-run --out /tmp/stl-cutover`. Read the summary. Serve and spot check.
3. `python3 scripts/new-home/cutover.py --commit`. Note the commit hash it prints.
4. `git show --stat HEAD | tail -5` (expect about 190 files: 93 live pages, 93 stubs, sitemap, llms, robots, LIVE).
5. `git push origin main`. Pages deploys in 1 to 2 minutes; the deploy workflow then runs IndexNow for the changed sitemap URLs.
6. Post-cutover checklist (§6).

## 5. Rollback

- Whole switch: `git revert <cutover commit>` then `git push origin main`. Pages redeploys the old files in minutes. Old paths never changed, so nothing else to clean up. The revert also removes `scripts/new-home/LIVE`, so both generators go back to their pre-cutover roles.
- Later commits on top touching the same pages: revert them too, newest first, or `git checkout <pre-cutover commit> -- <paths>` and commit.
- One page broken: `git checkout <pre-cutover commit> -- <path>/index.html`, commit, push. Don't run `scripts/v2/build.py` to fix it; the guard blocks it while `LIVE` exists.
- Keep `scripts/v2/bodies/` for the moved pages at least 30 days.

## 6. Post-cutover checklist

- [ ] `curl -sI https://www.shiptolive.com/` and each of `/en/`, `/software/`, `/system-integration/`, `/ai-solutions/`, `/products/`, `/case-studies/`, `/ai-search/geo-cost/`: 200.
- [ ] `curl -s <url> | grep -c 'name="robots"'` is 0 on those pages; `curl -s https://www.shiptolive.com/new/ | grep refresh` shows the stub.
- [ ] IndexNow: the deploy log's "Notify IndexNow" step lists the new URLs. If it failed: `python3 scripts/indexnow.py --since <cutover date>`.
- [ ] Search Console: resubmit `https://www.shiptolive.com/sitemap.xml`; URL inspection + request indexing for `/`, `/en/`, `/seo-aeo-geo/`, `/ai-visibility-engine/` and the 4 new pages.
- [ ] Bing Webmaster Tools: resubmit the sitemap.
- [ ] Rich Results Test on `/`, `/about/`, `/seo-aeo-geo/`, `/ai-visibility-engine/`, one article: no errors.
- [ ] Spot checks on phone and desktop: header menus, phone menu, `/#contact` form renders, `/ai-visibility-engine/#check` form renders, LINE button, language switch on each page.
- [ ] Forms: one tagged test submit only with Yufan's OK.
- [ ] GA4 realtime and Clarity show visits on the real paths; stl-track "AI 帶來訪客" still counts.
- [ ] `python3 scripts/v2/build.py .` then `git status`: no redesign page changed.
- [ ] 2 to 4 weeks: Search Console coverage and clicks against the baseline. After ~30 days delete `new/` and `en/new/`.

## 7. Later (not blockers)

- Done 2026-12-25: facebook-ai and instagram-ai ported; geo-guide, LINE demo/terms/refund, privacy, ideas and the ai-video pages wrapped in the new header and footer (see PAGES.md). Later: full restyles of the wrapped pages.
- Audit should-fix items not done yet: S2 (single-language articles emit a hreflang to the other hub), S3 (per-article og:image, og:type=article), S4 (twitter:card, og:locale), S6 (add crm, system-integration, ai-solutions to the home OfferCatalog).
- Optionally `Disallow: /new/` and `/en/new/` for AI crawlers until the stubs go.
