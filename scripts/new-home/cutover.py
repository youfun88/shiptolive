#!/usr/bin/env python3
"""Make the redesign (/new/, /en/new/) the real shiptolive.com, in one command. Steps and rollback: content/CUTOVER.md.

    python3 scripts/new-home/cutover.py --dry-run          # everything, into a scratch copy; the repo is not touched
    python3 scripts/new-home/cutover.py --dry-run --out D  # same, into directory D (must be empty or missing)
    python3 scripts/new-home/cutover.py                    # the real cutover, in this repo (no commit, no push)
    python3 scripts/new-home/cutover.py --commit           # the real cutover + one git commit (still no push)

What it does (in the repo, or in the scratch copy for --dry-run):
  1. removes a stray preview copy under case-studies/new/ or case-studies/en/ (untracked build output, audit B4)
  2. builds every redesign page and article in live mode (build.py --live): real paths, no noindex, no /new/ links
  3. replaces each /new/... and /en/new/... page with a meta-refresh + canonical stub to its real path
  4. sitemap.xml: adds the real URLs that are missing (system-integration, ai-solutions, products, case-studies, zh + en),
     sets <lastmod> to today on every rebuilt URL, keeps every other URL as it is
  5. llms.txt: title, summary and a six-service overview with products and case studies
  6. robots.txt: the AI-bot rule Disallow: /crm/ becomes Disallow: /crm/namyang/ (only the client demo stays blocked)
  7. writes scripts/new-home/LIVE: build.py defaults to live mode from then on, and scripts/v2/build.py stops writing
     the routes and articles the redesign owns (so a later v2 run can't bring the old layout back)
  8. checks the result and prints a summary

Exits non-zero, before changing anything, if the cutover already ran (LIVE exists) or, for a real run, if the git tree
has uncommitted changes (pass --allow-dirty to skip that check).
"""
import argparse, datetime, json, os, pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
BASE = 'https://www.shiptolive.com'


def sh(*cmd, cwd=REPO, check=True):
    return subprocess.run(cmd, cwd=cwd, check=check, capture_output=True, text=True).stdout


# ---------------------------------------------------------------- paths
def preview_pages(root):
    """Site paths of every committed preview page: ['/new/', '/new/crm/', '/en/new/', ...]."""
    out = []
    for top in ('new', 'en/new'):
        for f in sorted((root / top).rglob('index.html')):
            out.append('/' + str(f.parent.relative_to(root)).replace(os.sep, '/') + '/')
    return out


def real_path(p):
    """/new/crm/ -> /crm/ ; /en/new/ -> /en/ ; /new/ -> /"""
    return re.sub(r'^(/en)?/new/', lambda m: (m.group(1) or '') + '/', p)


def page_file(root, p):
    return root / p.strip('/') / 'index.html' if p.strip('/') else root / 'index.html'


# ---------------------------------------------------------------- stubs
def stub(p, target):
    zh = not p.startswith('/en/')
    url = BASE + target
    if zh:
        lang, title, body = 'zh-Hant', f'已搬到 {url}', f'這一頁搬到 <a href="{target}">{url}</a>。'
    else:
        lang, title, body = 'en', f'Moved to {url}', f'This page has moved to <a href="{target}">{url}</a>.'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}" + location.search + location.hash);</script>
</head>
<body><p>{body}</p></body>
</html>
'''


# ---------------------------------------------------------------- sitemap.xml
def alternates(html):
    return re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', html)


def update_sitemap(root, owned, today):
    """owned: real paths rebuilt by the redesign. Returns (added paths, lastmod bumps)."""
    f = root / 'sitemap.xml'
    s = f.read_text()
    present = set(re.findall(r'<loc>\s*' + re.escape(BASE) + r'([^<\s]*)\s*</loc>', s))
    bumped = 0

    def bump(m):
        nonlocal bumped
        block = m.group(0)
        loc = re.search(r'<loc>\s*' + re.escape(BASE) + r'([^<\s]*)\s*</loc>', block)
        if loc and loc.group(1) in owned:
            new = re.sub(r'<lastmod>[^<]*</lastmod>', f'<lastmod>{today}</lastmod>', block)
            if new != block:
                bumped += 1
            return new
        return block
    s = re.sub(r'<url>.*?</url>', bump, s, flags=re.S)

    added = [p for p in sorted(owned, key=lambda p: (p.startswith('/en/'), p)) if p not in present]
    # zh before en, same as the rest of the file pairs them; only paths the live build really wrote
    blocks = []
    for p in added:
        html = page_file(root, p).read_text()
        alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{u}" />' for h, u in alternates(html))
        article = p.count('/') > (3 if p.startswith('/en/') else 2)
        blocks.append(f'''  <url>
    <loc>{BASE + p}</loc>{alts}
    <lastmod>{today}</lastmod>
    <priority>{'0.7' if article else '0.8'}</priority>
  </url>''')
    if blocks:
        s = s.replace('</urlset>', '\n  <!-- redesign cutover ' + today + ': new service, product and case pages -->\n' + '\n'.join(blocks) + '\n</urlset>', 1)
    f.write_text(s)
    return added, bumped


# ---------------------------------------------------------------- llms.txt
LLMS_MARK = '## Services and solutions'


def update_llms(root, common):
    """Six-service structure. Keeps every fact and section already there; returns a list of what changed."""
    f = root / 'llms.txt'
    s = f.read_text()
    if LLMS_MARK in s:
        return ['already up to date']
    done = []
    zh = {k: n for k, _, n, _, _, _ in common.SERVICES['zh']}
    en = common.SERVICES['en']
    names_en = [n for _, _, n, _, _, _ in en]

    lines = s.split('\n')
    if lines[0].startswith('# '):
        lines[0] = ('# 夏裕科技 Ship to Live (夏裕科技股份有限公司): custom software, web platforms, business systems and CRM, '
                    'system integration, AI solutions and AI SEO, Taipei')
        done.append('title line')
    s = '\n'.join(lines)

    six = ', '.join(f'({i + 1}) {n}' for i, n in enumerate(names_en))
    new_sentence = (f'Services: {six}. AI SEO (AEO/GEO) checks whether ChatGPT, Gemini, Claude and Perplexity mention a business '
                    'and helps them do so; the AI solutions include LINE Official Account AI customer service.')
    s2 = re.sub(r'Services: \(1\).*?LINE Official Account AI customer service\.', new_sentence, s, count=1, flags=re.S)
    if s2 != s:
        done.append('summary services sentence')
    s = s2

    def u(lang, key):
        return BASE + common.href(lang, key)
    rows = []
    for i, (k, _, n, _, desc, pts) in enumerate(en):
        rows.append(f'{i + 1}. {n} ({zh[k]}): {desc} ({pts}) {u("en", k)} · 中文: {u("zh", k)}')
    section = '\n'.join([
        LLMS_MARK,
        '',
        'Six services, same order as the website navigation:',
        *rows,
        '',
        f'Products overview (自主研發產品): {u("en", "products")} · 中文: {u("zh", "products")}: the 夏裕 AI 曝光引擎 '
        f'(AI Visibility Engine, {u("en", "ai-visibility-engine")}), Tally ({common.TALLY_URL}) and Tadapop ({common.TADAPOP_URL}).',
        f'Case studies (客戶案例): {u("en", "case-studies")} · 中文: {u("zh", "case-studies")}',
        f'Insights (技術觀點, articles): {u("en", "ai-search")} · 中文: {u("zh", "ai-search")}',
        '',
    ])
    m = re.search(r'^Website \(中文\):.*\n\n', s, re.M)
    if m:
        s = s[:m.end()] + section + '\n' + s[m.end():]
        done.append('six-service overview with products, case studies and insights')
    else:
        s = s.replace('\n## ', '\n' + section + '\n## ', 1)
        done.append('six-service overview (inserted before the first section)')
    if '\n## Core services\n' in s:
        s = s.replace('\n## Core services\n', '\n## Service details\n', 1)
        done.append('"Core services" heading renamed "Service details"')
    f.write_text(s)
    return done


# ---------------------------------------------------------------- robots.txt
def update_robots(root):
    f = root / 'robots.txt'
    s = f.read_text()
    if re.search(r'^Disallow: /crm/$', s, re.M):
        f.write_text(re.sub(r'^Disallow: /crm/$', 'Disallow: /crm/namyang/', s, flags=re.M))
        return 'Disallow: /crm/ -> Disallow: /crm/namyang/'
    return 'no Disallow: /crm/ line (unchanged)'


# ---------------------------------------------------------------- checks
def check(root, pages):
    """Problems in the live pages and the stubs (empty list = all good)."""
    bad = []
    for p in pages:
        r = real_path(p)
        html = page_file(root, r).read_text()
        if re.search(r'<meta name="robots"[^>]*noindex', html):
            bad.append(f'{r}: still noindex')
        if re.search(r'(href|src|content)="(https://www\.shiptolive\.com)?(/en)?/new/', html):
            bad.append(f'{r}: still links to /new/')
        if f'<link rel="canonical" href="{BASE + r}">' not in html:
            bad.append(f'{r}: canonical is not {BASE + r}')
        if f'<meta property="og:url" content="{BASE + r}">' not in html:
            bad.append(f'{r}: og:url is not {BASE + r}')
        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                json.loads(blob)
            except ValueError as e:
                bad.append(f'{r}: JSON-LD does not parse ({e})')
        s = page_file(root, p).read_text()
        if f'url={r}"' not in s or 'noindex' not in s:
            bad.append(f'{p}: stub is wrong')
    return bad


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dry-run', action='store_true', help='work on a scratch copy of the repo; change nothing here')
    ap.add_argument('--out', help='scratch directory for --dry-run (default: a new temp dir)')
    ap.add_argument('--commit', action='store_true', help='real run only: git add + commit the cutover (never pushes)')
    ap.add_argument('--allow-dirty', action='store_true', help='real run only: skip the clean-git-tree check')
    a = ap.parse_args()
    if a.out and not a.dry_run:
        sys.exit('--out only goes with --dry-run')
    if a.commit and a.dry_run:
        sys.exit('--commit does not go with --dry-run')
    if (HERE / 'LIVE').exists():
        sys.exit('cutover already done: scripts/new-home/LIVE exists. Rebuild with python3 scripts/new-home/build.py .')

    today = datetime.date.today().isoformat()
    if a.dry_run:
        root = pathlib.Path(a.out).resolve() if a.out else pathlib.Path(tempfile.mkdtemp(prefix='stl-cutover-'))
        if root.exists() and any(root.iterdir()):
            sys.exit(f'--out {root} is not empty')
        if root == REPO or REPO in root.parents:
            sys.exit('scratch dir must be outside the repo')
        # tracked + untracked (not ignored) files of the working tree, as they are now
        files = sh('git', 'ls-files', '-co', '--exclude-standard', '-z').split('\0')
        for rel in filter(None, files):
            src = REPO / rel
            if src.is_file():
                dst = root / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
        print(f'DRY RUN: working on a copy of the repo in {root} (the repo is not touched)')
    else:
        root = REPO
        dirty = sh('git', 'status', '--porcelain', '--untracked-files=no').strip()
        if dirty and not a.allow_dirty:
            sys.exit('git tree has uncommitted changes; commit or stash them first (or pass --allow-dirty):\n' + dirty)
        print(f'CUTOVER in {root}')

    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    env.pop('STL_BUILD_MODE', None)

    # 1. stray preview copy (someone ran build.py with case-studies as the root)
    stray = [root / 'case-studies' / d for d in ('new', 'en') if (root / 'case-studies' / d).is_dir()]
    for d in stray:
        if not a.dry_run and sh('git', 'ls-files', str(d.relative_to(root))).strip():
            sys.exit(f'{d} is tracked by git; look at it before the cutover')
        shutil.rmtree(d)

    # 2. live build (with this root's own generator, so a dry run uses only the copy)
    pages = preview_pages(root)
    if not pages:
        sys.exit('no preview pages under new/ or en/new/')
    gen = root / 'scripts' / 'new-home' / 'build.py'
    r = subprocess.run([sys.executable, str(gen), str(root), '--live'], cwd=root, env=env, capture_output=True, text=True)
    if r.returncode:
        sys.exit('live build failed:\n' + r.stdout + r.stderr)
    built = len([l for l in r.stdout.splitlines() if l.startswith('wrote ') and not l.endswith('article pages')]) + sum(
        int(m) for m in re.findall(r'wrote (\d+) article pages', r.stdout))
    missing = [real_path(p) for p in pages if not page_file(root, real_path(p)).exists()]
    if missing:
        sys.exit('live build did not write: ' + ', '.join(missing))

    # 3. stubs at every preview path
    for p in pages:
        page_file(root, p).write_text(stub(p, real_path(p)))

    # 4-6. sitemap, llms.txt, robots.txt
    owned = {real_path(p) for p in pages}
    added, bumped = update_sitemap(root, owned, today)
    sys.path.insert(0, str(root / 'scripts' / 'new-home'))
    os.environ['STL_BUILD_MODE'] = 'live'
    sys.dont_write_bytecode = True
    import common  # the copy's common.py in live mode: real paths
    llms = update_llms(root, common)
    robots = update_robots(root)

    # 7. LIVE marker
    (root / 'scripts' / 'new-home' / 'LIVE').write_text(
        f'Redesign cutover ran {today} (scripts/new-home/cutover.py).\n'
        'While this file exists: scripts/new-home/build.py builds the real paths (live mode) by default and refuses --preview;\n'
        'scripts/v2/build.py skips home, software, website, crm, seo-aeo-geo, ai-visibility-engine, line-ai, about,\n'
        'the /ai-search/ hubs and every article. Rollback: git revert the cutover commit (content/CUTOVER.md).\n')

    # 8. checks + summary
    bad = check(root, pages)
    print(f'''
Summary
  live build        {built} pages written at real paths (13 pages x zh/en + articles); 0 noindex expected
  redirect stubs    {len(pages)} (/new/... and /en/new/... -> real path, noindex, canonical)
  stray copy        {"removed " + ", ".join(str(d.relative_to(root)) for d in stray) if stray else "none"}
  sitemap.xml       {len(added)} URLs added: {" ".join(added) or "-"}
                    lastmod -> {today} on {bumped} rebuilt URLs
  llms.txt          {"; ".join(llms)}
  robots.txt        {robots}
  v2 guard          scripts/new-home/LIVE written: v2 no longer writes the redesign routes or articles
  checks            {"all passed" if not bad else str(len(bad)) + " PROBLEMS"}''')
    for b in bad[:40]:
        print('    ', b)
    if bad:
        sys.exit(1)

    if a.dry_run:
        print(f'\nDry run done. Serve it:  cd {root} && python3 -m http.server 8000   (then open http://localhost:8000/)')
        return
    if a.commit:
        # only what the cutover wrote (other untracked files in the checkout stay out of the commit)
        written = ['new', 'en/new', 'sitemap.xml', 'llms.txt', 'robots.txt', 'scripts/new-home/LIVE'] + sorted(
            str(page_file(root, real_path(p)).relative_to(root)) for p in pages)
        sh('git', 'add', '-A', '--', *written)
        sh('git', 'commit', '-q', '-m', f'Redesign cutover {today}: new design at the real paths, /new/ redirect stubs, '
           'sitemap + llms.txt + robots.txt, v2 retired for redesign routes')
        print('\nCommitted: ' + sh('git', 'log', '-1', '--format=%h %s').strip())
        print('Next: review, then git push origin main (that is the go-live). Rollback: git revert <that commit> && git push.')
    else:
        print('\nNot committed. Review with git status / git diff, then commit and push (content/CUTOVER.md).')


if __name__ == '__main__':
    main()
