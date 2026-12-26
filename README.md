# Zeyad — Work · Study · Code

A single static dashboard for Zeyad's three spaces, built in the dark-glass style of his apps.

- **Work** — Mindsincedits (clients, deliveries, raw footage)
- **Study** — Term 1 baccalaureate (subjects, projects, textbooks, plan)
- **Code** — apps, extensions, signing keys, builds

Each space opens a Drive browser inside the page: folders, files, breadcrumbs, and an in-page
preview (Google Drive preview iframe). Content is a snapshot pulled from his Drive; rebuild with
`build2.py` after `crawl.py` refreshes the tree.

No emails or passwords are on the page. `index.html` carries `noindex` and `robots.txt` blocks crawlers.

Rebuild:
```
python3 build2.py   # inlines fonts + data into index.html
```

## Re-crawling the Drive snapshot

`crawl.py` refreshes the tree from the connected Google accounts into state files, `build2.py`
turns them into `index.html` + `files-index.json`.

```
python3 crawl.py     # tools box: needs the `tools` CLI (google-drive list-folder); resumes if interrupted
python3 build2.py    # workspace box: reads /workspace/crawl-data by default, or $DASH_CRAWL
```

- State files: `/workspace/crawl-data/{msi,work,study,its,code}.state.json` (per source).
- Sources and their Drive roots are the `SECS` list at the top of `build2.py`. Root ids must be exact:
  a single wrong character makes that root silently crawl as 404 and its files drop off the site.
- Root folder names are not returned by `list-folder`, so they are set by id in the crawl state
  (`Work`, `Study`, `Projects`, `Software`, `Mind Sync`). Re-check them with a Drive `name = '...'` search
  after a rename.
- Publish: commit `index.html` + `files-index.json` to `main`; GitHub Pages rebuilds in ~1 minute.
