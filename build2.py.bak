#!/usr/bin/env python3
"""Build Zeyad's dashboard v3: sidebar shell + dashboard overview + in-site Drive browser."""
import base64, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "src", "fonts")
OUT = os.path.join(HERE, "index.html")
CRAWL = "/tmp/crawl"

MONTHS = {m: i + 1 for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"])}


def iso(date_str):
    if not date_str:
        return None
    m = re.search(r"(\w+) (\d+), (\d{4})", date_str)
    if not m:
        return None
    return "%s-%02d-%02d" % (m.group(3), MONTHS.get(m.group(1), 1), int(m.group(2)))


SECS = [
    {"id": "work", "no": "01", "title": "Work", "brand": "Mindsincedits",
     "kicker": "Clients · edits · raw footage",
     "blurb": "Every client, delivery and raw shot — browse it right here.",
     "accent": "#FFB47A", "account": "minssyncedits", "srcnote": "+ Zeyadxsamy (temp until mid-Jan)",
     "sources": [{"state": "msi", "roots": None, "tag": None},
                 {"state": "work", "roots": ["12NtJ9hlxF4Dl_xy7xWgpaR9FRv40XbQU", "1bN53f3p-89W_j7c_Pz9CzH0wcomx2euM"], "tag": "temp \u00b7 Zeyadxsamy"}]},
    {"id": "study", "no": "02", "title": "Study", "brand": "Term 1 · Baccalaureate",
     "kicker": "Books · projects · plan",
     "blurb": "Second baccalaureate, term one — every subject, session and PDF.",
     "accent": "#7FB0FF", "account": "Zeyadxsamy", "srcnote": "",
     "sources": [{"state": "study", "roots": ["18lPb_Wn_xnZT_EhuMK9QzAGivJcrBCCp"], "tag": None}]},
    {"id": "code", "no": "03", "title": "Code", "brand": "Apps & tools",
     "kicker": "Apps · extensions · builds",
     "blurb": "Everything built, signed and shipped — APKs, extensions, keys.",
     "accent": "#C4A6FF", "account": "itszeyadsamy + zeyadsamyx", "srcnote": "+ Zeyadxsamy (temp)",
     "sources": [{"state": "its", "roots": None, "tag": "itszeyadsamy"},
                 {"state": "code", "roots": ["1OBGwn2N6mWvvdAaLR_D60Dq5uL6-oNgS", "1R0Q_JEH0LqFAei7_ETCriwogogw3oHc9"], "tag": "temp \u00b7 Zeyadxsamy"}]},
]


def load(sec):
    data, roots, tags = {}, [], {}
    for src in sec["sources"]:
        st = json.load(open(os.path.join(CRAWL, "%s.state.json" % src["state"])))
        data.update(st["data"])
        rs = [k for k, v in st["data"].items() if v["depth"] == 0] if src["roots"] is None else list(src["roots"])
        roots += rs
        if src.get("tag"):
            for r in rs:
                tags[r] = src["tag"]
    folders, kids = {}, {}
    for fid, node in data.items():
        folders[fid] = {"n": node["name"]}
        kids[fid] = [{"i": c["id"], "n": c["name"], "m": c["mime"],
                      "s": int(c["size"]) if c.get("size") else None,
                      "d": iso(c.get("mod")), "f": c["folder"]} for c in node["children"]]
    for fid in data:
        parent = None
        for other_id, other in data.items():
            if other_id != fid and any(c["id"] == fid for c in other["children"]):
                parent = other_id
                break
        folders[fid]["p"] = parent
    for r in roots:
        if r in folders:
            folders[r]["p"] = None
    return folders, kids, roots, tags


DATA = {"sections": []}
for sec in SECS:
    folders, kids, roots, tags = load(sec)
    nf = sum(1 for e in sum(kids.values(), []) if e["f"])
    nfiles = sum(1 for e in sum(kids.values(), []) if not e["f"])
    DATA["sections"].append({
        "id": sec["id"], "no": sec["no"], "title": sec["title"], "brand": sec["brand"],
        "kicker": sec["kicker"], "blurb": sec["blurb"], "accent": sec["accent"],
        "account": sec["account"], "srcnote": sec["srcnote"],
        "roots": roots, "folders": folders, "kids": kids, "tags": tags,
        "counts": {"folders": nf, "files": nfiles},
    })

D = "https://drive.google.com/drive/folders/"
LINKS = [
    {"sec": "work", "name": "URFit", "meta": "Raw footage · 7 shots, 4K", "url": D + "1BSNSv_EYTViLTG4LGT3Ns2BFgbfOLJU1"},
    {"sec": "study", "name": "Term 1 — subjects", "meta": "Arabic · English · History · Physics", "url": D + "1-BOPQRb4D-I5j_qVBTvngpm9vNo8w4Xm"},
    {"sec": "code", "name": "Apps", "meta": "Plan · Gallery · Shelf · Keyboard", "url": D + "1y7mZSWxAkq73S3okbxKjPAoOu3JYTB2H"},
]


def b64(name):
    with open(os.path.join(FONTS, name), "rb") as f:
        return base64.b64encode(f.read()).decode()


FONT_CSS = ""
for fam, weight, f in [("Geist", 400, "Geist-Regular.woff2"), ("Geist", 500, "Geist-Medium.woff2"),
                       ("Geist", 600, "Geist-SemiBold.woff2"), ("Geist Mono", 400, "GeistMono-Regular.woff2")]:
    FONT_CSS += ("@font-face{font-family:'%s';font-style:normal;font-weight:%d;font-display:swap;"
                 "src:url(data:font/woff2;base64,%s) format('woff2')}\n" % (fam, weight, b64(f)))

CSS = """
:root{--bg:#07070C;--panel:rgba(255,255,255,.045);--panel2:rgba(255,255,255,.016);
  --line:rgba(255,255,255,.085);--ink:#F2F1F7;--muted:#8C8A9C;--accent:#A78BFA;
  --accent-dim:rgba(167,139,250,.14);--side:250px}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:Geist,-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",system-ui,sans-serif;
  font-size:15px;line-height:1.5;letter-spacing:-.005em;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.aura{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
.aura i{position:absolute;border-radius:50%;filter:blur(110px);opacity:.5;display:block}
.aura .a1{width:46vw;height:46vw;left:-10vw;top:-14vw;background:radial-gradient(circle,rgba(140,110,255,.26),transparent 62%)}
.aura .a2{width:40vw;height:40vw;right:-8vw;top:-6vw;background:radial-gradient(circle,rgba(90,120,255,.18),transparent 62%)}
.aura .a3{width:50vw;height:36vw;right:6vw;bottom:-20vw;background:radial-gradient(circle,rgba(200,120,255,.12),transparent 65%)}
/* ---------- shell ---------- */
.app{position:relative;z-index:2;display:grid;grid-template-columns:var(--side) minmax(0,1fr);min-height:100vh}
.side{position:sticky;top:0;height:100vh;padding:22px 16px;display:flex;flex-direction:column;gap:6px;
  border-right:1px solid var(--line);background:rgba(10,9,16,.55);backdrop-filter:blur(18px)}
.brand{display:flex;align-items:center;gap:11px;padding:4px 8px 18px}
.mark{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;flex:0 0 auto;
  background:linear-gradient(160deg,rgba(167,139,250,.35),rgba(167,139,250,.08));
  border:1px solid rgba(167,139,250,.35);box-shadow:inset 0 1px 0 rgba(255,255,255,.16)}
.mark svg{width:17px;height:17px}
.brand b{display:block;font-size:14.5px;font-weight:600;letter-spacing:-.01em}
.brand span{display:block;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);
  font-family:'Geist Mono',monospace}
.side nav{display:flex;flex-direction:column;gap:3px}
.side nav a{display:flex;align-items:center;gap:11px;padding:9px 11px;border-radius:11px;font-size:13.5px;
  color:#A9A6B8;border:1px solid transparent;transition:.18s;cursor:pointer}
.side nav a svg{width:16px;height:16px;opacity:.75}
.side nav a:hover{background:rgba(255,255,255,.05);color:var(--ink)}
.side nav a.on{background:var(--accent-dim);border-color:rgba(167,139,250,.28);color:#EDE7FF}
.side nav a.on svg{opacity:1;color:var(--accent)}
.side .spacer{flex:1}
.side .sfoot{font-size:11px;color:#6F6D7C;line-height:1.6;padding:12px 10px 0;border-top:1px solid var(--line)}
.side .sfoot b{display:block;color:#9C99AC;font-weight:500;font-size:11.5px;margin-bottom:2px}
/* ---------- main ---------- */
.main{min-width:0;padding:0 34px 80px}
.top{display:flex;align-items:center;gap:18px;padding:22px 0 8px;position:sticky;top:0;z-index:30;
  background:linear-gradient(180deg,rgba(7,7,12,.96),rgba(7,7,12,.7) 70%,rgba(7,7,12,0));
  backdrop-filter:blur(14px)}
.greet b{display:block;font-size:15.5px;font-weight:600;letter-spacing:-.015em}
.greet span{display:block;font-size:11.5px;color:var(--muted);font-family:'Geist Mono',monospace;letter-spacing:.03em}
.searchwrap{margin-left:auto;position:relative;flex:0 1 320px}
.searchwrap svg{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:15px;height:15px;color:var(--muted)}
input#q{width:100%;background:rgba(255,255,255,.05);border:1px solid var(--line);color:var(--ink);
  border-radius:12px;padding:10px 12px 10px 34px;font:inherit;font-size:13.5px;outline:none;transition:.2s}
input#q::placeholder{color:#6F6D7C}
input#q:focus{border-color:rgba(167,139,250,.55);background:rgba(167,139,250,.08);box-shadow:0 0 0 3px rgba(167,139,250,.10)}
kbd{position:absolute;right:9px;top:50%;transform:translateY(-50%);font-family:'Geist Mono',monospace;font-size:10.5px;
  color:#6F6D7C;border:1px solid var(--line);border-radius:6px;padding:2px 5px;pointer-events:none}
input#q:focus+kbd{display:none}
/* ---------- dashboard ---------- */
.pagehead{margin:18px 0 22px}
.pagehead h1{margin:0;font-size:clamp(24px,3vw,30px);font-weight:600;letter-spacing:-.03em}
.pagehead p{margin:6px 0 0;color:var(--muted);font-size:13.5px}
.cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.card{position:relative;padding:16px 17px;border-radius:18px;overflow:hidden;
  background:linear-gradient(180deg,var(--panel),var(--panel2));border:1px solid var(--line);
  backdrop-filter:blur(16px);transition:transform .24s,border-color .24s}
.card:hover{transform:translateY(-2px);border-color:rgba(255,255,255,.18)}
.card .lbl{display:flex;align-items:center;gap:7px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;
  color:var(--muted);font-family:'Geist Mono',monospace}
.card .lbl .dot{width:6px;height:6px;border-radius:50%;background:var(--c,var(--accent))}
.card .big{margin:10px 0 2px;font-size:30px;font-weight:600;letter-spacing:-.035em;font-family:'Geist Mono',monospace}
.card .sub{font-size:11.5px;color:#7E7C8C}
.panel{margin-top:14px;padding:18px;border-radius:20px;
  background:linear-gradient(180deg,var(--panel),var(--panel2));border:1px solid var(--line);backdrop-filter:blur(16px)}
.panel h2{margin:0 0 14px;font-size:12px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);
  font-family:'Geist Mono',monospace;font-weight:400;display:flex;align-items:center;gap:10px}
.panel h2 .hint{margin-left:auto;text-transform:none;letter-spacing:0;font-size:11px;color:#6F6D7C}
.chart{display:flex;align-items:flex-end;gap:8px;height:150px;padding-top:6px}
.bar{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px;height:100%;position:relative}
.bar::before{content:"";position:absolute;left:0;right:0;bottom:22px;height:1px;background:rgba(255,255,255,.07)}
.bar .fill{width:100%;border-radius:6px 6px 3px 3px;background:linear-gradient(180deg,rgba(167,139,250,.95),rgba(167,139,250,.28));
  min-height:3px;transition:height .5s cubic-bezier(.2,.7,.3,1)}
.bar .cap{font-size:9.5px;color:#6F6D7C;font-family:'Geist Mono',monospace;letter-spacing:.02em}
.bar:hover .fill{background:linear-gradient(180deg,#C4A6FF,rgba(167,139,250,.45))}
.bar .val{font-size:9.5px;color:#8B89A0;font-family:'Geist Mono',monospace;opacity:.75;transition:.2s}
.bar:hover .val{opacity:1;color:#C4A6FF}
.filters{display:flex;gap:7px;margin-bottom:12px;flex-wrap:wrap}
.filters button{font:inherit;font-size:12px;color:#A9A6B8;background:rgba(255,255,255,.035);border:1px solid var(--line);
  border-radius:999px;padding:5px 12px;cursor:pointer;transition:.18s}
.filters button:hover{color:var(--ink);background:rgba(255,255,255,.07)}
.filters button.on{background:var(--accent-dim);border-color:rgba(167,139,250,.4);color:#EDE7FF}
/* ---------- rows / files ---------- */
.row{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:12px;cursor:pointer;
  border:1px solid transparent;transition:.16s;min-width:0}
.row:hover{background:rgba(255,255,255,.045);border-color:var(--line)}
.row .ico{flex:0 0 30px;height:30px;border-radius:9px;display:grid;place-items:center;
  background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.07);color:var(--c,#9C99AC)}
.row .ico svg{width:15px;height:15px}
.row .nm{font-size:13.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;flex:1}
.row .tag{font-size:10.5px;font-family:'Geist Mono',monospace;color:#8B89A0;border:1px solid var(--line);
  border-radius:6px;padding:1px 6px;flex:0 0 auto}
.row .mt{font-size:11px;color:#6F6D7C;font-family:'Geist Mono',monospace;white-space:nowrap}
.row .sz{font-size:11px;color:#8B89A0;font-family:'Geist Mono',monospace;width:66px;text-align:right;flex:0 0 auto}
/* ---------- section / folder ---------- */
.viewhead{margin:20px 0 6px}
.crumbs{display:flex;align-items:center;flex-wrap:wrap;gap:7px;font-size:12px;color:#6F6D7C;
  font-family:'Geist Mono',monospace;margin-bottom:14px}
.crumbs a{color:#9C99AC;cursor:pointer}
.crumbs a:hover{color:#fff}
.vtitle{display:flex;align-items:flex-end;gap:14px;flex-wrap:wrap}
.vtitle h2{margin:0;font-size:clamp(24px,3.2vw,32px);font-weight:600;letter-spacing:-.03em;line-height:1}
.vtitle .meta{font-size:12px;color:#7E7C8C;font-family:'Geist Mono',monospace;padding-bottom:4px}
.vtitle .acts{margin-left:auto;display:flex;gap:8px}
.btn{display:inline-flex;align-items:center;gap:7px;font-size:12.5px;color:#CFCBDE;
  padding:8px 13px;border-radius:10px;border:1px solid var(--line);background:rgba(255,255,255,.04);
  transition:.2s;cursor:pointer;font-family:inherit}
.btn:hover{background:rgba(167,139,250,.14);border-color:rgba(167,139,250,.4);color:#fff}
.btn svg{width:13px;height:13px;opacity:.8}
.acct{display:flex;align-items:center;flex-wrap:wrap;gap:7px;margin:12px 0 0;font-size:12px;color:#8B89A0}
.acct .g{width:13px;height:13px;border-radius:50%;background:conic-gradient(#4285F4,#34A853,#FBBC05,#EA4335,#4285F4);opacity:.85}
.acct b{color:#D9D6E6;font-weight:500}
.acct .src{color:#6F6D7C;font-family:'Geist Mono',monospace;font-size:10.5px}
.lhead{display:flex;align-items:center;gap:10px;margin:22px 0 10px;
  font-family:'Geist Mono',monospace;font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:#6F6D7C}
.lhead .rule{flex:1;height:1px;background:rgba(255,255,255,.07)}
.fgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.fcard{display:flex;align-items:center;gap:12px;padding:13px;border-radius:15px;cursor:pointer;min-width:0;
  background:linear-gradient(180deg,var(--panel),var(--panel2));border:1px solid var(--line);transition:.2s}
.fcard:hover{transform:translateY(-2px);border-color:rgba(167,139,250,.4);background:rgba(167,139,250,.06)}
.fcard .ico{flex:0 0 32px;height:32px;border-radius:10px;display:grid;place-items:center;
  background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);color:var(--c,var(--accent))}
.fcard .ico svg{width:16px;height:16px}
.fcard .tx{display:flex;flex-direction:column;min-width:0;line-height:1.35}
.fcard .nm{font-size:13.5px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fcard .mt{font-size:11px;color:#7E7C8C;font-family:'Geist Mono',monospace;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fcard .hint{font-size:11px;color:#6F6D7C;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:2px}
.empty{padding:50px 0;text-align:center;color:#6F6D7C;font-size:13.5px}
/* ---------- viewer ---------- */
.ov{position:fixed;inset:0;z-index:90;display:none;align-items:center;justify-content:center;padding:24px;
  background:rgba(4,4,8,.74);backdrop-filter:blur(16px)}
.ov.open{display:flex}
.panelv{width:min(1060px,100%);height:min(86vh,880px);display:flex;flex-direction:column;border-radius:20px;overflow:hidden;
  background:linear-gradient(180deg,rgba(23,21,32,.97),rgba(12,11,18,.98));border:1px solid rgba(255,255,255,.12);
  box-shadow:0 50px 120px -40px #000}
.phead{display:flex;align-items:center;gap:12px;padding:13px 15px;border-bottom:1px solid rgba(255,255,255,.08);min-width:0}
.phead .nm{font-size:13.5px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.phead .mt{font-size:10.5px;color:#7E7C8C;font-family:'Geist Mono',monospace}
.phead .acts{margin-left:auto;display:flex;gap:8px;flex:0 0 auto}
.pbody{flex:1;background:#0A0A10;min-height:0}
.pbody iframe{width:100%;height:100%;border:0;display:block}
.pbody img{width:100%;height:100%;object-fit:contain;display:block}
.x{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;border:1px solid var(--line);
  background:rgba(255,255,255,.04);cursor:pointer;color:#CFCBDE}
.x:hover{background:rgba(255,255,255,.1)}
/* ---------- responsive ---------- */
@media (max-width:1100px){.cards{grid-template-columns:repeat(2,minmax(0,1fr))}.fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:860px){
  .app{grid-template-columns:1fr}
  .side{position:sticky;top:0;height:auto;flex-direction:row;align-items:center;gap:10px;padding:10px 14px;
    border-right:0;border-bottom:1px solid var(--line);z-index:50;overflow-x:auto}
  .brand{padding:0}
  .brand span{display:none}
  .side nav{flex-direction:row;gap:4px}
  .side nav a{padding:7px 11px;font-size:12.5px}
  .side nav a span{display:none}
  .side .sfoot{display:none}
  .main{padding:0 16px 60px}
  .top{flex-wrap:wrap;padding:12px 0 6px}
  .searchwrap{flex:1 1 100%;margin-left:0}
  kbd{display:none}
  .cards{grid-template-columns:repeat(2,minmax(0,1fr))}
  .fgrid{grid-template-columns:1fr}
  .ov{padding:0}
  .panelv{height:100%;border-radius:0;border:0}
}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

JS = r"""
const DATA = __DATA__;
const ICON = {
  folder:'<path d="M3 7.5A2.5 2.5 0 0 1 5.5 5h3.2c.6 0 1.2.2 1.6.7l.9 1c.4.4 1 .7 1.6.7h5.7A2.5 2.5 0 0 1 21 9.9v6.6a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 16.5v-9Z"/>',
  pdf:'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/><path d="M14 3v5h5M8.5 13h7M8.5 16.5h4.5"/>',
  image:'<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><circle cx="8.5" cy="10" r="1.6"/><path d="m4 17 5-4.5 4 3.5 3-2.5 4 3.5"/>',
  video:'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m10.5 9.2 4.5 2.8-4.5 2.8V9.2Z"/>',
  audio:'<path d="M9 17V6l10-2v11"/><circle cx="6.5" cy="17.5" r="2.5"/><circle cx="16.5" cy="15.5" r="2.5"/>',
  doc:'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/><path d="M14 3v5h5M8.5 12.5h7M8.5 16h7"/>',
  sheet:'<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="M3.5 9.5h17M3.5 14.5h17M9.5 9.5v10M15 9.5v10"/>',
  slide:'<rect x="3.5" y="4.5" width="17" height="11" rx="2"/><path d="M12 15.5V20M8.5 20h7"/>',
  zip:'<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5v11a2.5 2.5 0 0 1-2.5 2.5h-11A2.5 2.5 0 0 1 4 17.5v-11Z"/><path d="M10 4v4m0 2v2m0 2v2"/>',
  apk:'<path d="M7 10h10v8a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2v-8Z"/><path d="M9 10 7.5 6.5M15 10l1.5-3.5M4 12v4M20 12v4"/>',
  code:'<path d="m9 8.5-4 3.5 4 3.5M15 8.5l4 3.5-4 3.5"/>',
  file:'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/><path d="M14 3v5h5"/>',
  dash:'<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
  work:'<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8.5 7V5.5A1.5 1.5 0 0 1 10 4h4a1.5 1.5 0 0 1 1.5 1.5V7M3 12h18"/>',
  study:'<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5v-13Z"/><path d="M20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5v-13Z"/>',
  codeicon:'<path d="m9 8.5-4 3.5 4 3.5M15 8.5l4 3.5-4 3.5"/>'
};
const TINT = {pdf:'#FF8A80',image:'#7FB0FF',video:'#B39DFF',audio:'#6EE7A8',doc:'#8FB8FF',
  sheet:'#7FE0A8',slide:'#FFC46B',zip:'#A0A6B2',apk:'#6ED8C8',code:'#C6A8FF',file:'#9AA0AA',folder:'#A78BFA'};

function kind(mime){
  if(!mime) return 'file';
  if(mime==='application/vnd.google-apps.folder') return 'folder';
  if(mime==='application/pdf') return 'pdf';
  if(mime.indexOf('image/')===0) return 'image';
  if(mime.indexOf('video/')===0) return 'video';
  if(mime.indexOf('audio/')===0) return 'audio';
  if(mime==='application/vnd.google-apps.document') return 'doc';
  if(mime==='application/vnd.google-apps.spreadsheet') return 'sheet';
  if(mime==='application/vnd.google-apps.presentation') return 'slide';
  if(mime==='application/zip'||mime.indexOf('compressed')>-1) return 'zip';
  if(mime==='application/vnd.android.package-archive') return 'apk';
  if(mime.indexOf('text/')===0||mime.indexOf('json')>-1) return 'code';
  return 'file';
}
function svg(k){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+(ICON[k]||ICON.file)+'</svg>';}
function bytes(n){ if(!n) return ''; const u=['B','KB','MB','GB']; let i=0,v=n; while(v>=1024&&i<u.length-1){v/=1024;i++;} return (v<10&&i>0?v.toFixed(1):Math.round(v))+' '+u[i]; }
function day(iso){ if(!iso) return ''; const d=new Date(iso+'T00:00:00'); return d.toLocaleDateString('en-GB',{day:'numeric',month:'short'}); }
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}

const byId={}; DATA.sections.forEach(s=>byId[s.id]=s);
const view=document.getElementById('view');
const q=document.getElementById('q');

function rootEntries(sec){
  if(sec.roots.length===1) return sec.kids[sec.roots[0]]||[];
  return sec.roots.map(r=>({i:r,n:(sec.folders[r]||{}).n,m:'application/vnd.google-apps.folder',f:true,d:null,s:null}));
}
function crumbs(sec,folderId){
  const parts=[]; let id=folderId;
  while(id){ const f=sec.folders[id]; if(!f) break; parts.unshift({id:id,name:f.n}); id=f.p; }
  return parts.filter(p=>sec.roots.indexOf(p.id)===-1);
}
function allFiles(){
  const out=[];
  DATA.sections.forEach(s=>{ Object.keys(s.kids).forEach(fid=>{ s.kids[fid].forEach(e=>{ if(!e.f) out.push({e:e,s:s}); }); }); });
  return out;
}

/* ---------- dashboard ---------- */
function renderDash(){
  const totalF=DATA.sections.reduce((a,s)=>a+s.counts.folders,0);
  const totalN=DATA.sections.reduce((a,s)=>a+s.counts.files,0);
  const files=allFiles();

  const cards='<div class="cards">'
    +'<div class="card" style="--c:#A78BFA"><div class="lbl"><span class="dot"></span>All files</div>'
    +'<div class="big">'+totalN+'</div><div class="sub">'+totalF+' folders · 4 accounts</div></div>'
    +DATA.sections.map(s=>'<div class="card" style="--c:'+s.accent+'"><div class="lbl"><span class="dot"></span>'+s.title+'</div>'
      +'<div class="big">'+s.counts.files+'</div><div class="sub">'+s.counts.folders+' folders · '+esc(s.account)+'</div></div>').join('')
    +'</div>';

  // 12-month chart
  const now=new Date(); const buckets=[]; const idx={};
  for(let i=11;i>=0;i--){ const d=new Date(now.getFullYear(),now.getMonth()-i,1);
    const k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0');
    idx[k]=buckets.length; buckets.push({k:k,label:d.toLocaleDateString('en-GB',{month:'short'}),n:0}); }
  files.forEach(f=>{ if(f.e.d){ const k=f.e.d.slice(0,7); if(k in idx) buckets[idx[k]].n++; } });
  const max=Math.max(1,...buckets.map(b=>b.n));
  const chart='<div class="chart">'+buckets.map(b=>
    '<div class="bar" title="'+b.label+' · '+b.n+'"><span class="val">'+b.n+'</span>'
    +'<div class="fill" style="height:'+Math.max(3,Math.round(b.n/max*100))+'%"></div>'
    +'<span class="cap">'+b.label+'</span></div>').join('')+'</div>';

  const recent=files.filter(f=>f.e.d).sort((a,b)=>(b.e.d||'').localeCompare(a.e.d||'')).slice(0,8);
  const rows=recent.map(f=>{
    const k=kind(f.e.m);
    return '<div class="row" data-open="'+f.e.i+'" data-sec="'+f.s.id+'" data-name="'+esc(f.e.n)+'" data-mime="'+esc(f.e.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(f.e.n)+'</span>'
      +'<span class="tag">'+f.s.title+'</span>'
      +'<span class="mt">'+day(f.e.d)+'</span>'
      +'<span class="sz">'+bytes(f.e.s)+'</span></div>';
  }).join('');

  view.innerHTML='<div class="pagehead"><h1>Overview</h1><p>Everything across your four drives, in one place.</p></div>'
    +cards
    +'<div class="panel"><h2>Files by month<span class="hint">last 12 months · by last modified</span></h2>'+chart+'</div>'
    +'<div class="panel"><h2>Recent files<span class="hint">'+recent.length+' shown</span></h2>'
    +'<div class="filters" id="rf"><button class="on" data-f="all">All</button>'
    +DATA.sections.map(s=>'<button data-f="'+s.id+'">'+s.title+'</button>').join('')+'</div>'
    +'<div id="rlist">'+rows+'</div></div>';
  bindRows();
  const rf=document.getElementById('rf');
  rf.addEventListener('click',ev=>{
    const b=ev.target.closest('button'); if(!b) return;
    rf.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));
    const f=b.dataset.f;
    document.querySelectorAll('#rlist .row').forEach(r=>{ r.style.display=(f==='all'||r.dataset.sec===f)?'':'none'; });
  });
}

/* ---------- section ---------- */
function renderSection(secId,folderId){
  const sec=byId[secId]; if(!sec){ location.hash='#/'; return; }
  const entries=folderId?(sec.kids[folderId]||[]):rootEntries(sec);
  const folders=entries.filter(e=>e.f), files=entries.filter(e=>!e.f);
  const cr=crumbs(sec,folderId);
  const title=folderId?((sec.folders[folderId]||{}).n):sec.title;
  const crumbHtml='<a href="#/">Dashboard</a><span class="sepc">/</span><a href="#/'+sec.id+'">'+sec.title+'</a>'
    +cr.map(c=>'<span class="sepc">/</span><a href="#/'+sec.id+'/'+c.id+'">'+esc(c.name)+'</a>').join('');
  const driveUrl=folderId?'https://drive.google.com/drive/folders/'+folderId
                         :'https://drive.google.com/drive/folders/'+sec.roots[0];

  const fcards=folders.map(e=>{
    const kids=sec.kids[e.i]||[];
    const hint=kids.filter(x=>x.f).slice(0,3).map(x=>x.n).join(' · ');
    return '<div class="fcard" data-folder="'+e.i+'" data-sec="'+sec.id+'" style="--c:'+sec.accent+'">'
      +'<span class="ico">'+svg('folder')+'</span><span class="tx">'
      +'<span class="nm">'+esc(e.n)+'</span>'
      +'<span class="mt">'+(kids.length?(kids.length===1?'1 item':kids.length+' items'):'empty')
      +(e.d?' · '+day(e.d):'')+(sec.tags[e.i]?' · '+sec.tags[e.i]:'')+'</span>'
      +(hint?'<span class="hint">'+esc(hint)+'</span>':'')+'</span></div>';
  }).join('');

  const rows=files.map(e=>{
    const k=kind(e.m);
    return '<div class="row" data-open="'+e.i+'" data-sec="'+sec.id+'" data-name="'+esc(e.n)+'" data-mime="'+esc(e.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(e.n)+'</span>'
      +'<span class="mt">'+day(e.d)+'</span>'
      +'<span class="sz">'+bytes(e.s)+'</span></div>';
  }).join('');

  const counts=folderId?((sec.kids[folderId]||[]).length+' items')
                       :(sec.counts.folders+' folders · '+sec.counts.files+' files');

  view.innerHTML='<div class="viewhead" style="--accent:'+sec.accent+'">'
    +'<div class="crumbs">'+crumbHtml+'</div>'
    +'<div class="vtitle"><h2>'+esc(title)+'</h2><span class="meta">'+counts+'</span>'
    +'<span class="acts"><a class="btn" href="'+driveUrl+'" target="_blank" rel="noopener">Open in Drive'
    +'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg></a></span></div>'
    +'<p class="acct"><span class="g"></span>Account <b>'+esc(sec.account)+'</b>'
    +(sec.srcnote?'<span class="src">· '+esc(sec.srcnote)+'</span>':'')+'</p></div>'
    +(folders.length?'<div class="lhead">Folders <span class="rule"></span><span>'+folders.length+'</span></div><div class="fgrid">'+fcards+'</div>':'')
    +(files.length?'<div class="lhead">Files <span class="rule"></span><span>'+files.length+'</span></div>'+rows:'')
    +(!folders.length&&!files.length?'<div class="empty">This folder is empty.</div>':'');
  bindRows();
  document.querySelectorAll('.side nav a').forEach(a=>a.classList.toggle('on',a.dataset.nav===sec.id));
}

function bindRows(){
  view.querySelectorAll('.fcard').forEach(el=>{ el.onclick=()=>{ location.hash='#/'+el.dataset.sec+'/'+el.dataset.folder; }; });
  view.querySelectorAll('.row[data-open]').forEach(el=>{ el.onclick=()=>openViewer(el.dataset.open,el.dataset.name,el.dataset.mime); });
}

/* ---------- viewer ---------- */
function openViewer(id,name,mime){
  const k=kind(mime);
  const src=(k==='image')?'<img src="https://drive.google.com/thumbnail?id='+id+'&sz=w2000" alt="">'
    :'<iframe src="https://drive.google.com/file/d/'+id+'/preview" allow="autoplay" allowfullscreen></iframe>';
  document.getElementById('pname').textContent=name;
  document.getElementById('pmeta').textContent=k.toUpperCase();
  document.getElementById('pbody').innerHTML=src;
  document.getElementById('popen').href='https://drive.google.com/file/d/'+id+'/view';
  document.getElementById('ov').classList.add('open');
  document.body.style.overflow='hidden';
}
function closeViewer(){
  document.getElementById('ov').classList.remove('open');
  document.getElementById('pbody').innerHTML='';
  document.body.style.overflow='';
}

/* ---------- search ---------- */
function search(term){
  const t=term.trim().toLowerCase();
  if(!t){ route(); return; }
  const hits=[];
  DATA.sections.forEach(s=>{ Object.keys(s.kids).forEach(fid=>{ s.kids[fid].forEach(e=>{
    if(e.n.toLowerCase().indexOf(t)>-1) hits.push({e:e,s:s}); }); }); });
  const rows=hits.slice(0,80).map(h=>{
    const k=kind(h.e.m);
    return '<div class="row" '+(h.e.f?'data-folder="'+h.e.i+'"':'data-open="'+h.e.i+'"')+' data-sec="'+h.s.id+'" data-name="'+esc(h.e.n)+'" data-mime="'+esc(h.e.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(h.e.n)+'</span><span class="tag">'+h.s.title+'</span>'
      +'<span class="sz">'+(h.e.f?'folder':bytes(h.e.s))+'</span></div>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Dashboard</a><span class="sepc">/</span>Search</div>'
    +'<div class="vtitle"><h2>'+esc(term)+'</h2><span class="meta">'+hits.length+' results</span></div></div>'
    +(rows||'<div class="empty">Nothing found.</div>');
  view.querySelectorAll('.row[data-open]').forEach(el=>el.onclick=()=>openViewer(el.dataset.open,el.dataset.name,el.dataset.mime));
  view.querySelectorAll('.row[data-folder]').forEach(el=>el.onclick=()=>{ location.hash='#/'+el.dataset.sec+'/'+el.dataset.folder; });
}

/* ---------- router ---------- */
function route(){
  const h=location.hash.replace(/^#\/?/,'');
  const parts=h.split('/').filter(Boolean);
  document.querySelectorAll('.side nav a').forEach(a=>a.classList.remove('on'));
  if(!parts.length){ renderDash(); document.querySelector('.side nav a[data-nav=dash]').classList.add('on'); return; }
  renderSection(parts[0],parts[1]||null);
}
window.addEventListener('hashchange',()=>{ if(!q.value) route(); });
q.addEventListener('input',()=>{ search(q.value); });
document.addEventListener('keydown',e=>{
  if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus();q.select();}
  if(e.key==='Escape'){
    if(document.getElementById('ov').classList.contains('open')) closeViewer();
    else if(document.activeElement===q){ q.value=''; q.blur(); route(); }
  }
});
document.getElementById('pclose').onclick=closeViewer;
document.getElementById('ov').addEventListener('click',e=>{ if(e.target.id==='ov') closeViewer(); });

function tick(){
  const now=new Date();
  const t=new Intl.DateTimeFormat('en-GB',{timeZone:'Africa/Cairo',hour:'2-digit',minute:'2-digit',hour12:false}).format(now);
  const d=new Intl.DateTimeFormat('en-GB',{timeZone:'Africa/Cairo',weekday:'short',day:'numeric',month:'short'}).format(now);
  const h=Number(new Intl.DateTimeFormat('en-GB',{timeZone:'Africa/Cairo',hour:'numeric',hour12:false}).format(now));
  const g=document.getElementById('greet'); if(g) g.textContent=(h<12?'Good morning':h<17?'Good afternoon':'Good evening')+', Zeyad';
  const dt=document.getElementById('gdate'); if(dt) dt.textContent=d+' · '+t+' Cairo';
}
setInterval(tick,20000);
route(); tick();
"""

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<title>Zeyad — Dashboard</title>
<meta name="theme-color" content="#07070C">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='16' fill='%230A0912'/><path d='M20 20h24L20 44h24' stroke='%23A78BFA' stroke-width='5' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>">
<style>
__FONTS__
__CSS__
</style>
</head>
<body>
<div class="aura"><i class="a1"></i><i class="a2"></i><i class="a3"></i></div>
<div class="app">
  <aside class="side">
    <a class="brand" href="#/">
      <span class="mark"><svg viewBox="0 0 64 64" fill="none" stroke="#E9E3FF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 20h24L20 44h24"/></svg></span>
      <span><b>Zeyad Samy</b><span>Dashboard</span></span>
    </a>
    <nav>
      <a href="#/" data-nav="dash"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">__DASH__</svg><span>Dashboard</span></a>
      <a href="#/work" data-nav="work"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">__WORK__</svg><span>Work</span></a>
      <a href="#/study" data-nav="study"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">__STUDY__</svg><span>Study</span></a>
      <a href="#/code" data-nav="code"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">__CODE__</svg><span>Code</span></a>
    </nav>
    <div class="spacer"></div>
    <div class="sfoot"><b>4 drives</b>zeyadxsamy · itszeyadsamy<br>minssyncedits · zeyadsamyx<br><br>Snapshot · 24 Dec 2026</div>
  </aside>
  <main class="main">
    <div class="top">
      <div class="greet"><b id="greet">Welcome, Zeyad</b><span id="gdate">Cairo</span></div>
      <div class="searchwrap">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>
        <input id="q" type="search" placeholder="Search every folder" autocomplete="off" spellcheck="false" aria-label="Search">
        <kbd>/</kbd>
      </div>
    </div>
    <div id="view"></div>
  </main>
</div>

<div class="ov" id="ov">
  <div class="panelv">
    <div class="phead">
      <span class="nm" id="pname"></span><span class="mt" id="pmeta"></span>
      <span class="acts">
        <a class="btn" id="popen" href="#" target="_blank" rel="noopener">Open in Drive
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
        <span class="x" id="pclose"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="m6 6 12 12M18 6 6 18"/></svg></span>
      </span>
    </div>
    <div class="pbody" id="pbody"></div>
  </div>
</div>
<script>
__JS__
</script>
</body>
</html>
"""
HTML = (HTML.replace("__FONTS__", FONT_CSS).replace("__CSS__", CSS)
        .replace("__DASH__", ICONS["dash"] if False else '<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>')
        .replace("__WORK__", '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8.5 7V5.5A1.5 1.5 0 0 1 10 4h4a1.5 1.5 0 0 1 1.5 1.5V7M3 12h18"/>')
        .replace("__STUDY__", '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5v-13Z"/><path d="M20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5v-13Z"/>')
        .replace("__CODE__", '<path d="m9 8.5-4 3.5 4 3.5M15 8.5l4 3.5-4 3.5"/>')
        .replace("__JS__", JS.replace("__DATA__", json.dumps(DATA, ensure_ascii=False, separators=(",", ":")))))

with open(OUT, "w", encoding="utf-8") as f:
    f.write(HTML)
print("wrote", OUT, len(HTML.encode()), "bytes;", {s["id"]: s["counts"] for s in DATA["sections"]})
