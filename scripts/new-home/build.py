#!/usr/bin/env python3
"""Build the redesign preview (/new/ and /en/new/). See PAGES.md.

Writes the home (home.py) and every page module in pages/*.py to <slug>/index.html under /new/ (zh) and /en/new/ (en),
then every article (articles.py) at its live path under /new/ and /en/new/.
A page module needs SLUG (a key of common.NEW) and render(lang) -> full HTML string.
Preview mode: every page is noindex, nofollow; not in sitemap.xml or llms.txt; not linked from live pages.

Run from the repo root:  python3 scripts/new-home/build.py .            (all pages)
                         python3 scripts/new-home/build.py . crm about  (only these slugs, plus nothing else)
                         python3 scripts/new-home/build.py . articles   (only the articles; or name article slugs)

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

ROOT = pathlib.Path(ARGS[0] if ARGS else '.')
ONLY = set(ARGS[1:])


def modules():
    yield importlib.import_module('home')
    for f in sorted((HERE / 'pages').glob('*.py')):
        if f.name.startswith('_'):
            continue
        yield importlib.import_module(f'pages.{f.stem}')


def main():
    print(f'mode: {"live (real paths, indexable)" if common.LIVE_MODE else "preview (/new/, noindex)"}  root: {ROOT}')
    for m in modules():
        slug = m.SLUG
        if slug not in common.NEW:
            sys.exit(f'{m.__name__}: SLUG {slug!r} is not a route in common.NEW')
        if ONLY and slug not in ONLY:
            continue
        for lang in common.LANGS:
            out = ROOT / common.href(lang, slug).strip('/') / 'index.html'
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(m.render(lang).replace(common.BAR_TOKEN, common.ENGINE_BAR[lang]))
            print('wrote', out)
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
