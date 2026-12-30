#!/usr/bin/env python3
"""Build the redesign preview (/new/ and /en/new/). See PAGES.md.

Writes the home (home.py) and every page module in pages/*.py to <slug>/index.html under /new/ (zh) and /en/new/ (en),
then every article (articles.py) at its live path under /new/ and /en/new/.
A page module needs SLUG (a key of common.NEW) and render(lang) -> full HTML string.
Preview mode: every page is noindex, nofollow; not in sitemap.xml or llms.txt; not linked from live pages.

Run (from anywhere):     python3 scripts/new-home/build.py              (all pages)
                         python3 scripts/new-home/build.py crm about    (only these route keys)
                         python3 scripts/new-home/build.py articles     (only the articles; or name article slugs)
The output root is always this repo. The old form `build.py . crm` still works (a leading repo path is dropped).

Mode: preview (pages under /new/ and /en/new/, noindex) or live (the same pages at the real paths, indexable).
  --live      force live mode     (scripts/new-home/cutover.py uses this)
  --preview   force preview mode  (refused once the LIVE marker exists: it would overwrite the /new/ redirect stubs)
  neither     live if scripts/new-home/LIVE exists (cutover.py writes it), else preview
"""
import importlib, os, pathlib, sys

HERE = pathlib.Path(__file__).parent
ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
FLAGS = {a for a in sys.argv[1:] if a.startswith('--')}
if FLAGS - {'--live', '--preview'} or FLAGS >= {'--live', '--preview'}:
    sys.exit(f'usage: build.py <root> [slug ...] [--live | --preview]   (got {" ".join(sorted(FLAGS))})')
if '--preview' in FLAGS and (HERE / 'LIVE').exists():
    sys.exit('build.py: the redesign is live (scripts/new-home/LIVE exists); a preview build would overwrite the /new/ redirect stubs. '
             'Run without --preview to rebuild the live pages.')
if FLAGS:
    os.environ['STL_BUILD_MODE'] = 'live' if '--live' in FLAGS else 'preview'
sys.path.insert(0, str(HERE))
import common  # noqa: E402

# The site root is the repo this script lives in. A first argument that is that directory (the old `build.py .` form) is
# accepted and dropped; any other argument is a route key or article slug. (Audit B4: `build.py case-studies` once made
# case-studies/ the output root and wrote a stray copy of the whole site into it.)
REPO = HERE.parent.parent.resolve()
if ARGS and pathlib.Path(ARGS[0]).is_dir() and pathlib.Path(ARGS[0]).resolve() == REPO:
    ARGS = ARGS[1:]
ROOT = REPO
ONLY = set(ARGS)


MOVED = '''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{text} {url}</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={new}">
<script>location.replace("{new}" + location.search + location.hash);</script>
</head>
<body><p>{text} <a href="{new}">{url}</a></p></body>
</html>
'''


def modules():
    yield importlib.import_module('home')
    for f in sorted((HERE / 'pages').glob('*.py')):
        if f.name.startswith('_'):
            continue
        yield importlib.import_module(f'pages.{f.stem}')


def main():
    print(f'mode: {"live (real paths, indexable)" if common.LIVE_MODE else "preview (/new/, noindex)"}  root: {ROOT}')
    known = set(common.NEW) | ART_SLUGS | {'articles'}
    if ONLY - known:
        sys.exit(f'build.py: unknown route key(s) {", ".join(sorted(ONLY - known))}. Run with no arguments, or with keys of common.NEW / article slugs.')
    for m in modules():
        # A module renders one route (SLUG + render(lang)) or several (SLUGS + render(lang, slug)), e.g. pages/wrapped.py.
        slugs = list(getattr(m, 'SLUGS', [m.SLUG] if hasattr(m, 'SLUG') else []))
        for slug in slugs:
            if slug not in common.NEW:
                sys.exit(f'{m.__name__}: SLUG {slug!r} is not a route in common.NEW')
            if ONLY and slug not in ONLY:
                continue
            for lang in common.NEW_LANGS.get(slug, common.LANGS):
                out = ROOT / common.href(lang, slug).strip('/') / 'index.html'
                out.parent.mkdir(parents=True, exist_ok=True)
                doc = m.render(lang, slug) if hasattr(m, 'SLUGS') else m.render(lang)
                out.write_text(doc.replace(common.BAR_TOKEN, common.ENGINE_BAR[lang]))
                print('wrote', out)
    # The article list moved from /ai-search/ to /insights/ (2026-12-30). GitHub Pages can't send a 301, so the old address keeps a
    # redirect page (for the case that the Cloudflare 301 rule is missing). No noindex: Google should pass the old page's signals on.
    if common.LIVE_MODE and (not ONLY or 'ai-search' in ONLY):
        for lang, old in (('zh', 'ai-search'), ('en', 'en/ai-search')):
            new = common.href(lang, 'ai-search')
            (ROOT / old / 'index.html').write_text(MOVED.format(lang='zh-Hant' if lang == 'zh' else 'en', new=new, url=common.BASE + new,
                                                               text='這一頁已搬到' if lang == 'zh' else 'This page has moved to'))
            print('wrote redirect', ROOT / old / 'index.html')
    # articles (articles.py): all of them, or only the slugs named; 'articles' = all articles, no pages
    if not ONLY or 'articles' in ONLY or ONLY & ART_SLUGS:
        import articles
        n = 0
        for path, doc in articles.pages(() if (not ONLY or 'articles' in ONLY) else ONLY):
            out = ROOT / path.strip('/') / 'index.html'
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(doc)
            n += 1
        print(f'wrote {n} article pages')


ART_SLUGS = {a['slug'] for arts in common.ARTICLE_SRC.values() for a in arts}


if __name__ == '__main__':
    main()
