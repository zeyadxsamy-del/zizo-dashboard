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
