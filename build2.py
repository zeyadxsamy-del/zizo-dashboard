#!/usr/bin/env python3
"""Build Zeyad's dashboard v2: in-site Drive browser (static snapshot) + curated links mode."""
import base64, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "src", "fonts")
OUT = os.path.join(HERE, "index.html")
CRAWL = os.environ.get("DASH_CRAWL") or ("/workspace/crawl-data" if os.path.isdir("/workspace/crawl-data") else "/tmp/crawl")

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
     "accent": "#FFB47A",
     "account": "minssyncedits", "srcnote": "+ Zeyadxsamy (temp until mid-Jan)",
     "sources": [{"state": "msi", "roots": None, "tag": None},
                 {"state": "work", "roots": ["12NtJ9hlxF4Dl_xy7xWgpaR9FRv40XbQU", "1bN53f3p-89W_j7c_Pz9CzH0wcomx2euM"], "tag": "temp \u00b7 Zeyadxsamy"}]},
    {"id": "study", "no": "02", "title": "Study", "brand": "Term 1 · Baccalaureate",
     "kicker": "Books · projects · plan",
     "blurb": "Second baccalaureate, term one — every subject, session and PDF.",
     "accent": "#7FB0FF",
     "account": "Zeyadxsamy", "srcnote": "",
     "sources": [{"state": "study", "roots": ["18lPb_Wn_xnZT_EhuMK9QzAGivJcrBCCp"], "tag": None}]},
    {"id": "code", "no": "03", "title": "Code", "brand": "Apps & tools",
     "kicker": "Apps · extensions · builds",
     "blurb": "Everything built, signed and shipped — APKs, extensions, keys.",
     "accent": "#A99BFF",
     "account": "itszeyadsamy + zeyadsamyx", "srcnote": "+ Zeyadxsamy (temp)",
     "sources": [{"state": "its", "roots": None, "tag": "itszeyadsamy"},
                 {"state": "code", "roots": ["1OBGwn2N6mWvvdAaLR_D60Dq5uL6-oNgS", "1R0Q_JEH0LqFAei7_ETCriwogogw3oHc9"], "tag": "temp \u00b7 Zeyadxsamy"}]},
]

FOLDER = "application/vnd.google-apps.folder"


def load(sec):
    data = {}
    roots = []
    tags = {}
    for src in sec["sources"]:
        st = json.load(open(os.path.join(CRAWL, "%s.state.json" % src["state"])))
        data.update(st["data"])
        if src["roots"] is None:
            rs = [k for k, v in st["data"].items() if v["depth"] == 0]
        else:
            rs = list(src["roots"])
        roots += rs
        if src.get("tag"):
            for r in rs:
                tags[r] = src["tag"]
    folders, kids = {}, {}
    for fid, node in data.items():
        folders[fid] = {"n": node["name"]}
        entries = []
        for c in node["children"]:
            entries.append({
                "i": c["id"], "n": c["name"], "m": c["mime"],
                "s": int(c["size"]) if c.get("size") else None,
                "d": iso(c.get("mod")), "f": c["folder"],
            })
        kids[fid] = entries
    # parent links from crawl paths
    for fid, node in data.items():
        parent = None
        for other_id, other in data.items():
            if other_id == fid:
                continue
            if any(c["id"] == fid for c in other["children"]):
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

# curated cards (links mode + fallback for folders outside the crawled tree)
D = "https://drive.google.com/drive/folders/"
LINKS = [
    {"sec": "work", "name": "URFit", "ar": "يورفت", "meta": "Raw footage · 7 shots, 4K", "url": D + "1BSNSv_EYTViLTG4LGT3Ns2BFgbfOLJU1"},
    {"sec": "work", "name": "URFit Deliveries", "ar": "تسليمات", "meta": "12-16 · 12-03 · Kofta 4K", "url": D + "1Lv-57lAL4FB61KWwhhbnrixr3FCro9uN"},
    {"sec": "work", "name": "Al Fozan", "ar": "الفوزان", "meta": "10 reels · factory series", "url": D + "1cwnr4R8Ll1lccBUn91kboAs8B-2Jg6Eg"},
    {"sec": "work", "name": "XPert Way", "meta": "6 videos · Mazda CX-9", "url": D + "11uHjCAeXOl2adngIIWiSnNbcMqYIwKHp"},
    {"sec": "work", "name": "Sky Color Car", "meta": "Wrap · before & after", "url": D + "1PziAIIgKUPxmkZk_hqiALDr5Bd-8QGTj"},
    {"sec": "study", "name": "Term 1 — subjects", "meta": "Arabic · English · History · Physics", "url": D + "1-BOPQRb4D-I5j_qVBTvngpm9vNo8w4Xm"},
    {"sec": "study", "name": "Research projects", "meta": "4 subjects · sessions 1–4", "url": D + "12uH7FJXwcLOZ1sVf9sk5M-Ef4Zr7eaKU"},
    {"sec": "study", "name": "Textbooks", "meta": "Full books · revision PDFs", "url": D + "1ndSaSW_IM0w7LdLzP8ZQ4_zcXoYexiB6"},
    {"sec": "code", "name": "Apps", "meta": "Plan · Gallery · Shelf · Keyboard", "url": D + "1y7mZSWxAkq73S3okbxKjPAoOu3JYTB2H"},
    {"sec": "code", "name": "Extensions", "meta": "Video Boost · SOT · ORO", "url": D + "1UdftE97QUmOZrGbjzOWtbd1CTYKeaYb4"},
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
:root{--bg:#06070A;--ink:#F3F4F7;--muted:#8B8F9A;--line:rgba(255,255,255,.09);
  --g1:rgba(255,255,255,.055);--g2:rgba(255,255,255,.017);--maxw:1200px}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:Geist,-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",system-ui,sans-serif;
  font-size:15px;line-height:1.5;letter-spacing:-.005em;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit}
.aura{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}
.aura i{position:absolute;display:block;border-radius:50%;filter:blur(100px);opacity:.55}
.aura .a1{width:54vw;height:54vw;left:-14vw;top:-18vw;background:radial-gradient(circle,rgba(255,164,102,.20),transparent 62%)}
.aura .a2{width:48vw;height:48vw;right:-12vw;top:4vw;background:radial-gradient(circle,rgba(126,168,255,.18),transparent 62%)}
.aura .a3{width:60vw;height:42vw;left:20vw;bottom:-24vw;background:radial-gradient(circle,rgba(160,140,255,.15),transparent 65%)}
.grain{position:fixed;inset:0;z-index:1;pointer-events:none;opacity:.45;
  background-image:radial-gradient(rgba(255,255,255,.05) .5px,transparent .5px);background-size:3px 3px;
  mask-image:radial-gradient(circle at 50% 30%,#000,transparent 78%)}
.shell{position:relative;z-index:2;max-width:var(--maxw);margin:0 auto;padding:0 26px 90px}
header.top{position:sticky;top:0;z-index:40;margin:0 -26px;padding:14px 26px;display:flex;align-items:center;gap:16px;
  background:linear-gradient(180deg,rgba(6,7,10,.94),rgba(6,7,10,.66) 72%,rgba(6,7,10,0));
  backdrop-filter:blur(18px) saturate(160%);-webkit-backdrop-filter:blur(18px) saturate(160%)}
.brand{display:flex;align-items:center;gap:11px;text-decoration:none;flex:0 0 auto}
.mark{width:32px;height:32px;border-radius:10px;display:grid;place-items:center;
  background:linear-gradient(160deg,rgba(255,255,255,.14),rgba(255,255,255,.03));
  border:1px solid rgba(255,255,255,.14);box-shadow:0 6px 18px -8px rgba(0,0,0,.9),inset 0 1px 0 rgba(255,255,255,.16)}
.mark svg{width:17px;height:17px}
.brand b{font-weight:600;font-size:15px;letter-spacing:-.01em;display:block}
.brand span{display:block;font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);
  font-family:'Geist Mono',monospace;margin-top:-1px}
nav{display:flex;gap:3px;margin-left:6px}
nav a{display:flex;align-items:center;gap:9px;font-size:13.5px;color:var(--muted);text-decoration:none;padding:7px 13px;border-radius:999px;
  border:1px solid transparent;transition:.22s;cursor:pointer}
nav a:hover{color:var(--ink);background:rgba(255,255,255,.05)}
nav a svg{width:16px;height:16px;flex:0 0 auto;opacity:.8}
nav a.on svg{opacity:1}
.brandrow{display:flex;align-items:center;gap:8px;justify-content:space-between}
.collapse{width:28px;height:28px;flex:0 0 auto;border-radius:8px;border:1px solid var(--line);
  background:rgba(255,255,255,.04);color:var(--muted);display:grid;place-items:center;cursor:pointer;transition:.18s}
.collapse:hover{color:#fff;background:rgba(255,255,255,.1)}
.collapse svg{width:14px;height:14px;transition:transform .25s}
body.side-collapsed .collapse svg{transform:rotate(180deg)}
nav a.on{color:var(--ink);background:rgba(255,255,255,.075);border-color:rgba(255,255,255,.1)}
.searchwrap{margin-left:auto;position:relative;flex:0 1 280px}
.searchwrap svg{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:15px;height:15px;color:var(--muted);pointer-events:none}
input#q{width:100%;background:rgba(255,255,255,.045);border:1px solid var(--line);color:var(--ink);
  border-radius:11px;padding:9px 12px 9px 34px;font:inherit;font-size:13.5px;outline:none;transition:.2s}
input#q::placeholder{color:#71757f}
input#q:focus{border-color:rgba(255,255,255,.24);background:rgba(255,255,255,.07)}
kbd{position:absolute;right:9px;top:50%;transform:translateY(-50%);font-family:'Geist Mono',monospace;font-size:10.5px;
  color:#6f737d;border:1px solid var(--line);border-radius:6px;padding:2px 5px;pointer-events:none}
input#q:focus+kbd{display:none}
/* hero */
.hero{padding:64px 0 22px}
.kicker{display:inline-flex;align-items:center;gap:9px;font-family:'Geist Mono',monospace;font-size:11px;
  letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin-bottom:20px}
.kicker .pulse{width:6px;height:6px;border-radius:50%;background:#6EE7A8;animation:pulse 2.6s infinite}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(110,231,168,.45)}70%{box-shadow:0 0 0 9px rgba(110,231,168,0)}100%{box-shadow:0 0 0 0 rgba(110,231,168,0)}}
h1{margin:0;font-size:clamp(36px,6vw,66px);line-height:1.02;font-weight:600;letter-spacing:-.035em}
h1 em{font-style:normal;background:linear-gradient(92deg,#FFD3B0,#BFCBFF 48%,#C9BEFF);
  -webkit-background-clip:text;background-clip:text;color:transparent}
.lede{margin:18px 0 0;max-width:48ch;color:#A6AAB4;font-size:16.5px;line-height:1.6}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
.stat{display:flex;align-items:baseline;gap:8px;padding:9px 15px;border-radius:12px;
  background:linear-gradient(180deg,var(--g1),var(--g2));border:1px solid var(--line);backdrop-filter:blur(12px)}
.stat b{font-size:17px;font-weight:600;font-family:'Geist Mono',monospace;letter-spacing:-.02em}
.stat span{font-size:12px;color:var(--muted)}
/* section cards on home */
.spaces{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:46px}
.space{position:relative;display:block;text-decoration:none;padding:22px 22px 20px;border-radius:24px;overflow:hidden;
  background:linear-gradient(180deg,var(--g1),var(--g2));border:1px solid var(--line);
  backdrop-filter:blur(18px) saturate(150%);box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 30px 60px -46px #000;
  transition:transform .3s cubic-bezier(.2,.7,.3,1),border-color .3s}
.space::after{content:"";position:absolute;inset:0;opacity:.5;pointer-events:none;
  background:radial-gradient(120% 90% at 10% 0%,color-mix(in srgb,var(--c) 20%,transparent),transparent 62%)}
.space:hover{transform:translateY(-3px);border-color:rgba(255,255,255,.2)}
.space .top{display:flex;align-items:center;gap:9px;position:relative}
.space .dot{width:7px;height:7px;border-radius:50%;background:var(--c);box-shadow:0 0 14px var(--c)}
.space .no{font-family:'Geist Mono',monospace;font-size:10.5px;letter-spacing:.14em;color:#7E828C}
.space h3{margin:14px 0 0;font-size:25px;font-weight:600;letter-spacing:-.03em;position:relative}
.space h3 span{color:var(--c)}
.space .sub{margin:5px 0 0;font-size:12.5px;color:#8B8F9A;position:relative}
.space .names{margin:16px 0 0;font-size:12.5px;color:#9AA0AA;line-height:1.7;position:relative;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2.9em}
.space .foot{display:flex;align-items:center;gap:8px;margin-top:16px;position:relative;
  font-family:'Geist Mono',monospace;font-size:11px;color:#7E828C;letter-spacing:.04em}
.space .foot svg{width:13px;height:13px;margin-left:auto;color:#5F636D;transition:.24s}
.space:hover .foot svg{color:var(--c);transform:translate(1px,-1px)}
/* recent */
.recents{margin-top:44px}
.h2row{display:flex;align-items:baseline;gap:12px;margin-bottom:16px}
.h2row h2{margin:0;font-size:13px;font-family:'Geist Mono',monospace;letter-spacing:.16em;
  text-transform:uppercase;color:#7E828C;font-weight:400}
.recgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
/* browse view */
.viewhead{padding:34px 0 8px}
.crumbs{display:flex;align-items:center;flex-wrap:wrap;gap:7px;font-size:12.5px;color:#7E828C;
  font-family:'Geist Mono',monospace;letter-spacing:.03em;margin-bottom:16px}
.crumbs a{text-decoration:none;color:#9AA0AA;cursor:pointer}
.crumbs a:hover{color:#fff}
.crumbs .sepc{opacity:.35}
.eyebrow{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin:0 0 10px;font-family:'Geist Mono',monospace;font-size:10.5px;letter-spacing:.15em;text-transform:uppercase;color:#7E828C}
.eyebrow .snum{color:var(--accent)}
.acct{display:flex;align-items:center;flex-wrap:wrap;gap:7px;margin:12px 0 0;font-size:12px;color:#8B8F9A}
.acct .g{width:13px;height:13px;border-radius:50%;background:conic-gradient(#4285F4,#34A853,#FBBC05,#EA4335,#4285F4);opacity:.85}
.acct b{color:#D6D9E0;font-weight:500;letter-spacing:-.005em}
.acct .src{color:#6F737D;font-family:'Geist Mono',monospace;font-size:10.5px;letter-spacing:.03em}
.acctpill{margin-left:auto;font-family:'Geist Mono',monospace;font-size:10px;letter-spacing:.07em;color:#9AA0AA;border:1px solid var(--line);border-radius:999px;padding:3px 9px;background:rgba(255,255,255,.035);white-space:nowrap}
.space .top{justify-content:space-between}
.vtitle{display:flex;align-items:flex-end;gap:16px;flex-wrap:wrap}
.vtitle h2{margin:0;font-size:clamp(26px,3.6vw,38px);font-weight:600;letter-spacing:-.032em;line-height:1}
.vtitle .meta{font-size:12.5px;color:#82868F;font-family:'Geist Mono',monospace;letter-spacing:.02em;padding-bottom:5px}
.vtitle .acts{margin-left:auto;display:flex;gap:8px}
.btn{display:inline-flex;align-items:center;gap:7px;font-size:12.5px;color:#C9CCD4;text-decoration:none;
  padding:8px 13px;border-radius:999px;border:1px solid var(--line);background:rgba(255,255,255,.03);
  transition:.2s;cursor:pointer;font-family:inherit}
.btn:hover{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.2)}
.btn svg{width:13px;height:13px;opacity:.8}
.list{margin-top:26px}
.lhead{display:flex;align-items:center;gap:10px;margin:26px 0 12px;
  font-family:'Geist Mono',monospace;font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:#6F737D}
.lhead .rule{flex:1;height:1px;background:rgba(255,255,255,.07)}
.fgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.fcard{display:flex;align-items:center;gap:12px;padding:14px;border-radius:16px;text-decoration:none;cursor:pointer;
  background:linear-gradient(180deg,var(--g1),var(--g2));border:1px solid var(--line);
  backdrop-filter:blur(14px);transition:transform .26s,border-color .26s,background .26s;min-width:0}
.fcard:hover{transform:translateY(-2px);border-color:rgba(255,255,255,.2);background:rgba(255,255,255,.06)}
.fcard .ico{flex:0 0 34px;height:34px;border-radius:10px;display:grid;place-items:center;
  background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.09);color:var(--c,var(--accent))}
.fcard .ico svg{width:17px;height:17px}
.fcard .tx{display:flex;flex-direction:column;min-width:0;line-height:1.35}
.fcard .nm,.fcard .mt{display:block}
.fcard .hint{display:block;font-size:11px;color:#6F737D;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:3px}
.fcard .nm{font-size:13.5px;font-weight:500;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fcard .mt{font-size:11.5px;color:#7E828C;font-family:'Geist Mono',monospace;letter-spacing:.02em;margin-top:1px}
.row{display:flex;align-items:center;gap:13px;padding:11px 14px;border-radius:14px;cursor:pointer;
  border:1px solid transparent;transition:.18s;min-width:0}
.row:hover{background:rgba(255,255,255,.045);border-color:rgba(255,255,255,.08)}
.row .ico{flex:0 0 30px;height:30px;border-radius:9px;display:grid;place-items:center;
  background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.08);color:var(--c,#9AA0AA)}
.row .ico svg{width:15px;height:15px}
.row .nm{font-size:13.5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;flex:1}
.row .mt{font-size:11px;color:#71757F;font-family:'Geist Mono',monospace;white-space:nowrap;letter-spacing:.02em}
.row .sz{font-size:11px;color:#8B8F9A;font-family:'Geist Mono',monospace;width:70px;text-align:right;flex:0 0 auto}
.row .op{opacity:0;transition:.2s;color:#71757F;flex:0 0 auto}
.row:hover .op{opacity:1}
.row .op svg{width:13px;height:13px}
.empty{padding:60px 0;text-align:center;color:#6F737D;font-size:14px}
/* viewer */
.ov{position:fixed;inset:0;z-index:90;display:none;align-items:center;justify-content:center;padding:26px;
  background:rgba(4,5,8,.72);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px)}
.ov.open{display:flex}
.panel{width:min(1080px,100%);height:min(86vh,900px);display:flex;flex-direction:column;border-radius:22px;overflow:hidden;
  background:linear-gradient(180deg,rgba(22,24,30,.96),rgba(12,13,17,.97));border:1px solid rgba(255,255,255,.12);
  box-shadow:0 50px 120px -40px #000,inset 0 1px 0 rgba(255,255,255,.08)}
.phead{display:flex;align-items:center;gap:12px;padding:13px 16px;border-bottom:1px solid rgba(255,255,255,.08);min-width:0}
.phead .nm{font-size:13.5px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.phead .mt{font-size:11px;color:#7E828C;font-family:'Geist Mono',monospace;white-space:nowrap}
.phead .acts{margin-left:auto;display:flex;gap:8px;flex:0 0 auto}
.pbody{flex:1;background:#0B0C10;position:relative;min-height:0}
.pbody iframe{width:100%;height:100%;border:0;display:block}
.pbody img{width:100%;height:100%;object-fit:contain;display:block}
.x{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;border:1px solid var(--line);
  background:rgba(255,255,255,.04);cursor:pointer;color:#C9CCD4}
.x:hover{background:rgba(255,255,255,.1)}
footer{margin-top:70px;padding-top:22px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:10px;
  align-items:center;font-size:12px;color:#71757F}
footer .right{margin-left:auto;font-family:'Geist Mono',monospace;font-size:11px;letter-spacing:.04em}
.hide{display:none!important}
@media (max-width:980px){
  .spaces{grid-template-columns:1fr}
  .fgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .recgrid{grid-template-columns:1fr}
}
@media (max-width:720px){
  .shell{padding:0 18px 70px}
  header.top{margin:0 -18px;padding:12px 18px;flex-wrap:wrap;gap:10px}
  .searchwrap{flex:1 1 100%;order:3;margin-left:0}
  kbd{display:none}
  nav{margin-left:auto}
  .hero{padding:34px 0 10px}
  .fgrid{grid-template-columns:1fr}
  .vtitle .acts{margin-left:0;width:100%}
  .ov{padding:0}
  .panel{height:100%;border-radius:0;border:0}
  .row .sz{width:56px}
}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}

/* v3: sidebar + bento */
:root{--bg:#0E0B0F;--line:rgba(255,235,250,.1);--plum:#B887A8;--card:#0D0A0E;--maxw:1400px}
body{background:radial-gradient(90% 70% at 70% 0%,#3A2A38,transparent 70%),var(--bg);background-attachment:fixed}
.aura,.grain{display:none}
header.top{background:var(--card);backdrop-filter:none;-webkit-backdrop-filter:none}
nav a.on{background:linear-gradient(90deg,rgba(184,135,168,.55),rgba(184,135,168,.08));border-color:transparent}
.greet{display:flex;align-items:center;flex-wrap:wrap;gap:6px 16px;margin:26px 0 18px}
.greet-t{min-width:0}
.avatar{width:36px;height:36px;border-radius:50%;object-fit:cover;display:block;flex:0 0 auto;
  border:1px solid rgba(255,255,255,.18);box-shadow:0 6px 18px -8px #000}
.avatar-lg{width:58px;height:58px;border-radius:50%;object-fit:cover;display:block;flex:0 0 auto;
  border:1px solid rgba(255,255,255,.14);box-shadow:0 10px 26px -12px #000}
.greet h1{font-size:30px;font-weight:500}.greet p{margin:0;color:var(--muted);font-size:13px}
.bento{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:20px;min-width:0}
.card h2{margin:0 0 14px;font-size:15px;font-weight:500}
.total{grid-column:span 4;background:radial-gradient(100% 120% at 85% 0%,#5A3F53,transparent 65%),var(--card)}
.total b{display:block;font-size:56px;font-weight:600;letter-spacing:-.04em;line-height:1.1}
.total span{color:var(--muted);font-size:13px}
.list8{grid-column:span 8;grid-row:span 2}
.sp{grid-column:span 4;display:flex;flex-direction:column;gap:8px}
.sp a{display:flex;align-items:center;gap:12px;padding:13px 14px;border-radius:14px;border:1px solid var(--line);text-decoration:none}
.sp a:hover{border-color:var(--plum)}
.sp i{width:9px;height:9px;border-radius:50%;background:var(--c)}
.sp small{margin-left:auto;color:var(--muted)}
.pills{display:flex;gap:7px;margin-bottom:10px;flex-wrap:wrap}
.pills button{font:inherit;font-size:12.5px;color:var(--ink);background:none;border:1px solid var(--line);border-radius:99px;padding:6px 15px;cursor:pointer}
.pills button[aria-pressed=true]{background:var(--plum);border-color:var(--plum);color:#160E14}
.chart{grid-column:1/-1}
.bars{display:flex;align-items:flex-end;gap:10px;height:170px}
.bars div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%;gap:6px;font-size:11px;color:var(--muted)}
.bars i{width:100%;max-width:46px;border-radius:8px 8px 3px 3px;background:linear-gradient(var(--plum),rgba(184,135,168,.15))}
@media(min-width:981px){
 .shell{max-width:var(--maxw);padding-left:262px}
 header.top{position:fixed;left:16px;top:16px;bottom:16px;width:220px;margin:0;padding:20px 14px;flex-direction:column;align-items:stretch;gap:26px;border:1px solid var(--line);border-radius:22px}
 nav{flex-direction:column;margin:0}nav a{padding:11px 14px;border-radius:12px}
 .searchwrap{position:fixed;top:24px;right:26px;width:270px}
 .greet{padding-right:290px;min-height:40px}.viewhead{padding-top:80px}
 body.side-collapsed header.top{width:72px;padding:20px 8px;align-items:center}
 body.side-collapsed .shell{padding-left:104px}
 body.side-collapsed .brandrow{flex-direction:column;align-items:center;gap:10px}
 body.side-collapsed .brand>span{display:none!important}
 body.side-collapsed .brand{justify-content:center}
 body.side-collapsed nav{align-self:stretch;width:100%!important}
 body.side-collapsed nav a{justify-content:center!important;padding:11px 0!important;width:100%}
 body.side-collapsed nav a span{display:none!important}
}
@media(max-width:980px){.bento>*{grid-column:1/-1;grid-row:auto}}
@media(max-width:980px){.collapse{display:none!important}}
@media(max-width:720px){nav{flex-wrap:nowrap;width:100%;gap:2px;justify-content:space-between;margin-left:0}nav a{padding:8px 8px;font-size:12px;gap:7px}}

/* v4: favorites, recent, copy, csv, ozmo */
.row .star{flex:0 0 auto}
.star{width:26px;height:26px;border:0;background:none;padding:0;cursor:pointer;color:#5D616B;display:grid;place-items:center;border-radius:8px;transition:color .15s,background .15s}
.star svg{width:15px;height:15px}
.star:hover{color:#D7AFC6;background:rgba(255,255,255,.05)}
.star.on{color:var(--plum)}
.star.on svg path{fill:currentColor;fill-opacity:.22}
.fcard .tx{padding-right:54px}
.fcard .fx{position:absolute;top:9px;right:9px;display:flex;gap:4px;opacity:0;transition:opacity .15s}
.fcard:hover .fx,.fcard:focus-within .fx{opacity:1}
.fcard .fx button{width:26px;height:26px;border-radius:8px;border:1px solid var(--line);background:rgba(12,9,12,.72);color:#9AA0AA;display:grid;place-items:center;cursor:pointer;padding:0}
.fcard .fx button:hover{color:#EDE7EC;border-color:var(--plum)}
.fcard .fx svg{width:14px;height:14px}
.btn.ghost{background:rgba(255,255,255,.04);border:1px solid var(--line);color:#D6D9E0;cursor:pointer;font:inherit;font-size:12.5px;padding:8px 13px;border-radius:99px}
.btn.ghost:hover{background:rgba(255,255,255,.09)}
.hintpad{padding:38px 2px;color:#6F737D;font-size:13px}
#toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,18px);background:rgba(26,20,26,.96);border:1px solid var(--line);
  color:#EDE7EC;font-size:12.5px;padding:9px 16px;border-radius:99px;opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;z-index:70}
#toast.show{opacity:1;transform:translate(-50%,0)}
.chat{display:flex;flex-direction:column;gap:12px;margin-top:22px}
.chatlog{display:flex;flex-direction:column;gap:10px;min-height:200px}
.bub{max-width:min(720px,88%);padding:11px 14px;border-radius:16px;font-size:13.5px;line-height:1.55;white-space:pre-wrap;word-break:break-word}
.bub.u{align-self:flex-end;background:linear-gradient(135deg,rgba(184,135,168,.92),rgba(184,135,168,.62));color:#1A1016;border-bottom-right-radius:6px}
.bub.a{align-self:flex-start;background:var(--card);border:1px solid var(--line);border-bottom-left-radius:6px}
.bub.e{align-self:flex-start;background:rgba(255,120,120,.08);border:1px solid rgba(255,120,120,.26);color:#FFB4B4}
.chatbar{display:flex;gap:8px;align-items:center;margin-top:4px}
.chatbar input{flex:1;background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--ink);font:inherit;font-size:13.5px;outline:none}
.chatbar input:focus{border-color:var(--plum)}
.chatcfg{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-top:8px;font-size:12px;color:#8B8F9A}
.chatcfg input{flex:1;max-width:300px;background:rgba(255,255,255,.03);border:1px solid var(--line);border-radius:10px;padding:9px 12px;color:var(--ink);font:inherit;font-size:12.5px;outline:none}
.bub a.lnk{color:#E7BFD6;text-decoration:underline;text-underline-offset:2px;word-break:break-all}
.bub .cards{display:flex;flex-direction:column;gap:8px;margin-top:10px}
.dcard{display:flex;align-items:center;gap:10px;padding:9px 11px;border:1px solid var(--line);border-radius:12px;background:rgba(255,255,255,.035);max-width:100%}
.dcard .dico{flex:0 0 28px;height:28px;border-radius:8px;display:grid;place-items:center;color:#FFB47A;background:rgba(255,180,122,.12)}
.dcard .dico svg{width:15px;height:15px}
.dcard .dtx{min-width:0;display:flex;flex-direction:column;line-height:1.35;flex:1}
.dcard .dtx b{font-weight:500;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dcard .dtx small{font-size:10.5px;color:#7E828C;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dcard .dacts{margin-left:auto;display:flex;gap:6px;flex:0 0 auto}
.dcard .btn{font-size:11.5px;padding:6px 10px}
@media(max-width:720px){.dcard{flex-wrap:wrap}.dcard .dacts{margin-left:0;width:100%}}
@media(max-width:720px){nav a span{display:none}nav a{justify-content:center;padding:10px 8px}}
"""

JS = r"""
const MODE = "browse"; // "browse" = Drive browser (static snapshot) · "links" = curated cards only
const DATA = __DATA__;
const LINKS = __LINKS__;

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
  file:'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z"/><path d="M14 3v5h5"/>'
};
const TINT = {pdf:'#FF8A80',image:'#7FB0FF',video:'#B39DFF',audio:'#6EE7A8',doc:'#8FB8FF',
  sheet:'#7FE0A8',slide:'#FFC46B',zip:'#A0A6B2',apk:'#6ED8C8',code:'#C6A8FF',file:'#9AA0AA',folder:'#FFB47A'};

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
function svg(k,w){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+(ICON[k]||ICON.file)+'</svg>';}
function bytes(n){ if(!n) return ''; const u=['B','KB','MB','GB']; let i=0,v=n; while(v>=1024&&i<u.length-1){v/=1024;i++;} return (v<10&&i>0?v.toFixed(1):Math.round(v))+' '+u[i]; }
function day(iso){ if(!iso) return ''; const d=new Date(iso+'T00:00:00'); return d.toLocaleDateString('en-GB',{day:'numeric',month:'short'}); }
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}

const byId = {}; DATA.sections.forEach(s=>byId[s.id]=s);
const view = document.getElementById('view');
const q = document.getElementById('q');
let current = {sec:null, folder:null};

function rootEntries(sec){
  if(sec.roots.length===1) return sec.kids[sec.roots[0]]||[];
  return sec.roots.map(r=>({i:r, n:(sec.folders[r]||{}).n, m:'application/vnd.google-apps.folder', f:true, d:null, s:null}));
}
function entriesFor(sec, folderId){
  if(!folderId) return rootEntries(sec);
  return sec.kids[folderId]||[];
}
function crumbs(sec, folderId){
  const parts=[]; let id=folderId;
  while(id){ const f=sec.folders[id]; if(!f) break; parts.unshift({id:id,name:f.n}); id=f.p; }
  return parts.filter(p=>sec.roots.indexOf(p.id)===-1);
}
function countOf(sec, folderId){
  const kids = sec.kids[folderId]||[];
  const f = kids.filter(e=>e.f).length, n = kids.filter(e=>!e.f).length;
  return f+' folders · '+n+' files';
}

/* ---------- home ---------- */
function renderHome(){
  current={sec:null,folder:null};
  const all=[];
  DATA.sections.forEach(s=>Object.values(s.kids).forEach(l=>l.forEach(e=>{if(!e.f&&e.d)all.push({e:e,s:s});})));
  all.sort((a,b)=>b.e.d.localeCompare(a.e.d));
  const files=DATA.sections.reduce((a,s)=>a+s.counts.files,0), folders=DATA.sections.reduce((a,s)=>a+s.counts.folders,0);
  const months=[];
  const last=all.length?new Date(all[0].e.d):new Date();
  for(let i=11;i>=0;i--){const d=new Date(last.getFullYear(),last.getMonth()-i,1);
    months.push({k:d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0'),l:d.toLocaleDateString('en-GB',{month:'short'}),n:0});}
  all.forEach(r=>{const m=months.find(x=>r.e.d.startsWith(x.k));if(m)m.n++;});
  const max=Math.max(1,...months.map(m=>m.n));
  view.innerHTML='<div class="greet"><img class="avatar-lg" src="assets/zeyad@2x.jpg" alt="Zeyad" width="58" height="58"><div class="greet-t"><h1>Welcome, Zeyad</h1><p><span id="today"></span>, <span id="clock"></span></p></div></div><div class="bento">'
   +'<section class="card total"><h2>Total files</h2><b>'+files+'</b><span>in '+folders+' folders</span></section>'
   +'<section class="card list8"><h2>Recently touched</h2><div class="pills">'
   +[['','All']].concat(DATA.sections.map(s=>[s.id,s.title])).map((p,i)=>'<button data-f="'+p[0]+'" aria-pressed="'+!i+'">'+p[1]+'</button>').join('')
   +'</div><div id="rec"></div></section>'
   +'<section class="card sp"><h2>Spaces</h2>'+DATA.sections.map(s=>'<a href="#/'+s.id+'" style="--c:'+s.accent+'"><i></i>'+s.title+'<small>'+s.counts.files+' files</small></a>').join('')+'</section>'
   +'<section class="card chart"><h2>Files by last change, past 12 months</h2><div class="bars">'
   +months.map(m=>'<div title="'+m.n+' files">'+(m.n||'')+'<i style="height:'+(m.n/max*75)+'%"></i>'+m.l+'</div>').join('')+'</div></section></div>';
  const show=f=>{
    document.getElementById('rec').innerHTML=all.filter(r=>!f||r.s.id===f).slice(0,7).map(r=>{const k=kind(r.e.m);
      return '<div class="row" data-open="'+r.e.i+'" data-sec="'+r.s.id+'" data-name="'+esc(r.e.n)+'" data-mime="'+esc(r.e.m)+'"><span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span><span class="nm">'+esc(r.e.n)+'</span><span class="mt">'+day(r.e.d)+'</span><span class="sz">'+bytes(r.e.s)+'</span></div>';}).join('');
    bindRows();};
  view.querySelectorAll('.pills button').forEach(b=>b.onclick=()=>{view.querySelectorAll('.pills button').forEach(x=>x.setAttribute('aria-pressed',x===b));show(b.dataset.f);});
  show(''); tick();
  document.querySelector('nav a[data-sec=""]').classList.add('on');
}

/* ---------- browse ---------- */
function renderSection(secId, folderId){
  const sec = byId[secId]; if(!sec){ location.hash='#/'; return; }
  current={sec:secId,folder:folderId||null};
  const entries = entriesFor(sec, folderId);
  const folders = entries.filter(e=>e.f);
  const files = entries.filter(e=>!e.f);
  const cr = crumbs(sec, folderId);
  const title = folderId ? (sec.folders[folderId]||{}).n : sec.title+'.';
  const crumbHtml = '<a href="#/">Home</a><span class="sepc">/</span><a href="#/'+sec.id+'">'+sec.title+'</a>' + cr.map(c=>
    '<span class="sepc">/</span><a href="#/'+sec.id+'/'+c.id+'">'+esc(c.name)+'</a>').join('');
  const driveUrl = folderId ? 'https://drive.google.com/drive/folders/'+folderId
                            : 'https://drive.google.com/drive/folders/'+sec.roots[0];

  const fcards = folders.map(e=>{
    const kids=(sec.kids[e.i]||[]);
    const hint=kids.filter(x=>x.f).slice(0,3).map(x=>x.n).join(' · ');
    return '<div class="fcard" data-folder="'+e.i+'" data-sec="'+sec.id+'">'
      +'<span class="ico" style="--c:'+TINT.folder+'">'+svg('folder')+'</span>'
      +'<span class="tx"><span class="nm">'+esc(e.n)+'</span>'
      +'<span class="mt">'+(kids.length?(kids.length===1?'1 item':kids.length+' items'):'0 items')+(e.d?' · '+day(e.d):'')+'</span>'
      +(hint?'<span class="hint">'+esc(hint)+'</span>':'')+'</span>'
      +'<span class="fx">'+starBtn(sec.id,e.i)
      +'<button class="cp" data-cp="'+esc(sec.id+'|'+e.i)+'" type="button" aria-label="Copy link" title="Copy link">'+LINKICON+'</button></span></div>';
  }).join('');

  const rows = files.map(e=>{
    const k=kind(e.m);
    return '<div class="row" data-open="'+e.i+'" data-sec="'+sec.id+'" data-name="'+esc(e.n)+'" data-mime="'+esc(e.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(e.n)+'</span>'
      +'<span class="mt">'+day(e.d)+'</span>'
      +'<span class="sz">'+bytes(e.s)+'</span>'
      +starBtn(sec.id,e.i)
      +'<span class="op"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg></span></div>';
  }).join('');

  view.innerHTML =
    '<div class="viewhead" style="--accent:'+sec.accent+'"><div class="crumbs">'+crumbHtml+'</div>'
    +'<div class="vtitle"><h2>'+esc(title)+'</h2>'
    +'<span class="meta">'+(folderId?countOf(sec,folderId):(sec.counts.folders+' folders · '+sec.counts.files+' files'))+'</span>'
    +'<span class="acts">'+(folderId?'<button class="btn ghost" id="cplink" type="button">Copy link</button>':'')
    +'<button class="btn ghost" id="csv" type="button">Export CSV</button>'
    +'<a class="btn" href="'+driveUrl+'" target="_blank" rel="noopener">Open in Drive'
    +'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg></a></span></div></div>'
    +'<div class="list">'
    +(folders.length?'<div class="lhead">Folders <span class="rule"></span><span>'+folders.length+'</span></div><div class="fgrid">'+fcards+'</div>':'')
    +(files.length?'<div class="lhead">Files <span class="rule"></span><span>'+files.length+'</span></div>'+rows:'')
    +'</div>';
  bindRows();
  document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',a.dataset.sec===sec.id));
}

function bindRows(){
  view.querySelectorAll('.fcard').forEach(el=>{
    el.onclick=()=>{ location.hash='#/'+el.dataset.sec+'/'+el.dataset.folder; };
  });
  view.querySelectorAll('.row[data-folder]').forEach(el=>{
    el.onclick=()=>{ location.hash='#/'+el.dataset.sec+'/'+el.dataset.folder; };
  });
  view.querySelectorAll('.row[data-open]').forEach(el=>{
    el.onclick=()=>openViewer(el.dataset.open, el.dataset.name, el.dataset.mime, el.dataset.sec);
  });
  view.querySelectorAll('[data-star]').forEach(el=>{
    el.onclick=function(ev){
      ev.preventDefault(); ev.stopPropagation();
      const on=toggleFav(el.dataset.star);
      applyStars();
      toast(on?'Added to favorites':'Removed from favorites');
      if((location.hash||'').indexOf('#/fav')===0) renderFavs();
    };
  });
  view.querySelectorAll('[data-cp]').forEach(el=>{
    el.onclick=function(ev){
      ev.preventDefault(); ev.stopPropagation();
      const parts=el.dataset.cp.split('|');
      copyText(pageUrl(parts[0],parts[1]),'Link copied');
    };
  });
  const cl=document.getElementById('cplink');
  if(cl) cl.onclick=function(){ copyText(pageUrl(current.sec,current.folder),'Link copied'); };
  const cs=document.getElementById('csv');
  if(cs) cs.onclick=function(){ downloadCsv(current.sec,current.folder); };
}

/* ---------- viewer ---------- */
function openViewer(id, name, mime, secId){
  if(secId) pushRecent(secId, id);
  const k=kind(mime);
  const ov=document.getElementById('ov');
  const src = (k==='image')
    ? '<img src="https://drive.google.com/thumbnail?id='+id+'&sz=w2000" alt="">'
    : '<iframe src="https://drive.google.com/file/d/'+id+'/preview" allow="autoplay" allowfullscreen></iframe>';
  document.getElementById('pname').textContent = name;
  document.getElementById('pmeta').textContent = k.toUpperCase();
  document.getElementById('pbody').innerHTML = src;
  document.getElementById('popen').href = 'https://drive.google.com/file/d/'+id+'/view';
  ov.classList.add('open');
  document.body.style.overflow='hidden';
}
function closeViewer(){
  document.getElementById('ov').classList.remove('open');
  document.getElementById('pbody').innerHTML='';
  document.body.style.overflow='';
}

/* ---------- search ---------- */
function search(term){
  const t=normSearch(term);
  if(!t){ route(); return; }
  const toks=t.split(' ').filter(Boolean);
  const hits=[];
  SEARCH.forEach(function(x){
    const hay=normSearch(x.n+' '+x.path+' '+((byId[x.sec]||{}).title||''));
    let ok=true;
    for(let i=0;i<toks.length;i++){ if(hay.indexOf(toks[i])===-1){ ok=false; break; } }
    if(ok) hits.push(x);
  });
  hits.sort(function(a,b){
    const an=normSearch(a.n).indexOf(t), bn=normSearch(b.n).indexOf(t);
    const aName=an===0, bName=bn===0;
    if(aName!==bName) return aName?-1:1;
    return (b.d||'').localeCompare(a.d||'');
  });
  const rows=hits.slice(0,120).map(function(x){
    const k=kind(x.m);
    const secTitle=(byId[x.sec]||{}).title||'';
    return '<div class="row" data-'+(x.f?'folder':'open')+'="'+esc(x.id)+'" data-sec="'+esc(x.sec)+'" data-name="'+esc(x.n)+'" data-mime="'+esc(x.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(x.n)+'</span>'
      +'<span class="mt">'+esc(secTitle)+(x.path?' / '+esc(x.path):'')+'</span>'
      +'<span class="sz">'+(x.f?'folder':bytes(x.s))+'</span>'
      +starBtn(x.sec,x.id)+'</div>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Search</div>'
    +'<div class="vtitle"><h2>'+esc(term)+'</h2><span class="meta">'+hits.length+' results</span></div></div>'
    +'<div class="list">'+(rows||'<div class="hintpad">Nothing matched</div>')+'</div>';
  document.querySelectorAll('nav a').forEach(function(a){ a.classList.remove('on'); });
  bindRows();
}

/* ---------- links mode ---------- */
function renderLinks(){
  const cards=DATA.sections.map(s=>{
    const items=LINKS.filter(l=>l.sec===s.id).map(l=>
      '<a class="fcard" href="'+l.url+'" target="_blank" rel="noopener">'
      +'<span class="ico" style="--c:'+TINT.folder+'">'+svg('folder')+'</span>'
      +'<span class="tx"><span class="nm">'+esc(l.name)+'</span><span class="mt">'+esc(l.meta)+'</span></span></a>').join('');
    return '<section class="recents" style="--accent:'+s.accent+'"><div class="h2row"><h2 style="color:'+s.accent+'">'+s.title+'</h2></div>'
      +'<div class="fgrid">'+items+'</div></section>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="vtitle"><h2>Links</h2></div></div>'+cards;
}


/* ---------- v4: storage, index, favorites, recent, csv, ozmo ---------- */
const LS = {
  get: function(k, d){ try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch(e){ return d; } },
  set: function(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
};
const K_FAV='zeyad-favs', K_REC='zeyad-recent', K_OZ='zeyad-ozmo-chat', K_OZKEY='zeyad-ozmo-key';
const STARICON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m12 4.5 2.35 4.9 5.15.72-3.75 3.63.9 5.25L12 16.5l-4.65 2.5.9-5.25L4.5 10.1l5.15-.72L12 4.5Z"/></svg>';
const LINKICON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13.5a3.5 3.5 0 0 0 5 0l3-3a3.5 3.5 0 0 0-5-5l-1.2 1.2"/><path d="M14 10.5a3.5 3.5 0 0 0-5 0l-3 3a3.5 3.5 0 0 0 5 5l1.2-1.2"/></svg>';

const REG = {};
const SEARCH = [];
function buildIndex(){
  DATA.sections.forEach(function(sec){
    var seen = {};
    function walk(fid, trail){
      (sec.kids[fid]||[]).forEach(function(e){
        var path = trail.join(' / ');
        var rec = {sec:sec.id, id:e.i, n:e.n, m:e.m, f:!!e.f, path:path, d:e.d, s:e.s};
        REG[sec.id+'|'+e.i] = rec;
        SEARCH.push(rec);
        if(e.f && !seen[e.i]){ seen[e.i]=1; walk(e.i, trail.concat([e.n])); }
      });
    }
    (sec.roots||[]).forEach(function(r){
      if(seen[r]) return;
      seen[r]=1;
      if(sec.roots.length>1){
        var rec={sec:sec.id, id:r, n:(sec.folders[r]||{}).n||'', m:'application/vnd.google-apps.folder', f:true, path:'', d:null, s:null};
        REG[sec.id+'|'+r]=rec; SEARCH.push(rec);
      }
      walk(r, []);
    });
  });
}

function toast(msg){
  var el=document.getElementById('toast');
  if(!el){ el=document.createElement('div'); el.id='toast'; document.body.appendChild(el); }
  el.textContent=msg; el.classList.add('show');
  clearTimeout(el._t); el._t=setTimeout(function(){ el.classList.remove('show'); },1700);
}
function pageUrl(sec,id){ return location.origin+location.pathname+'#/'+sec+'/'+id; }
function copyText(t,msg){
  function done(){ toast(msg||'Copied'); }
  function fallback(){
    var ta=document.createElement('textarea'); ta.value=t; ta.style.position='fixed'; ta.style.top='-1000px';
    document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); }catch(e){}
    document.body.removeChild(ta); done();
  }
  if(navigator.clipboard && navigator.clipboard.writeText){
    navigator.clipboard.writeText(t).then(done, fallback);
  } else fallback();
}

function getFavs(){ return LS.get(K_FAV, []); }
function isFav(k){ return getFavs().some(function(f){ return f.k===k; }); }
function toggleFav(k){
  var list=getFavs(), i=-1;
  for(var j=0;j<list.length;j++){ if(list[j].k===k){ i=j; break; } }
  if(i>-1){ list.splice(i,1); LS.set(K_FAV,list); return false; }
  var r=REG[k]; if(!r) return false;
  list.unshift({k:k, sec:r.sec, id:r.id, n:r.n, m:r.m, f:r.f, path:r.path, t:Date.now()});
  LS.set(K_FAV, list); return true;
}
function starBtn(sec,id){
  var k=sec+'|'+id;
  return '<button class="star'+(isFav(k)?' on':'')+'" data-star="'+esc(k)+'" type="button" aria-label="Favorite" title="Favorite">'+STARICON+'</button>';
}
function applyStars(){
  view.querySelectorAll('[data-star]').forEach(function(b){ b.classList.toggle('on', isFav(b.dataset.star)); });
}
function pushRecent(sec,id){
  var r=REG[sec+'|'+id]; if(!r || r.f) return;
  var list=LS.get(K_REC,[]).filter(function(x){ return !(x.sec===sec && x.id===id); });
  list.unshift({sec:sec, id:id, n:r.n, m:r.m, path:r.path, t:Date.now()});
  LS.set(K_REC, list.slice(0,30));
}

function normSearch(str){
  var s=String(str==null?'':str).toLowerCase();
  s=s.replace(/[\u0660-\u0669]/g,function(d){ return String(d.charCodeAt(0)-0x0660); })
     .replace(/[\u06F0-\u06F9]/g,function(d){ return String(d.charCodeAt(0)-0x06F0); });
  s=s.replace(/[\u064B-\u0652\u0670\u0640\u06D6-\u06ED]/g,'');
  s=s.replace(/[\u0623\u0625\u0622\u0671]/g,'\u0627')
     .replace(/\u0649/g,'\u064A')
     .replace(/\u0629/g,'\u0647')
     .replace(/\u0624/g,'\u0648')
     .replace(/\u0626/g,'\u064A');
  return s.replace(/[^0-9a-z\u0600-\u06FF]+/g,' ').trim();
}

function csvCell(v){ var t=String(v==null?'':v); return /[",\r\n]/.test(t) ? '"'+t.replace(/"/g,'""')+'"' : t; }
function csvFor(secId, folderId){
  var sec=byId[secId], rows=[];
  function addFiles(list, path){
    list.forEach(function(e){ if(!e.f) rows.push([e.n, kind(e.m), e.d||'', e.s||'', path, 'https://drive.google.com/file/d/'+e.i+'/view']); });
  }
  if(folderId){
    addFiles(sec.kids[folderId]||[], crumbs(sec,folderId).map(function(c){ return c.name; }).join(' / '));
  } else {
    var seen={};
    var walk=function(fid, path){
      var list=sec.kids[fid]||[];
      addFiles(list, path);
      list.forEach(function(e){ if(e.f && !seen[e.i]){ seen[e.i]=1; walk(e.i, (path?path+' / ':'')+e.n); } });
    };
    (sec.roots||[]).forEach(function(r){ if(!seen[r]){ seen[r]=1; walk(r, ''); } });
  }
  var head=['Name','Type','Modified','Size','Folder','Drive link'];
  return [head].concat(rows).map(function(r){ return r.map(csvCell).join(','); }).join('\r\n');
}
function downloadCsv(secId, folderId){
  var sec=byId[secId]; if(!sec) return;
  var label=sec.title + (folderId ? ' - ' + ((sec.folders[folderId]||{}).n||'') : '');
  var name=(label+'.csv').replace(/[\\/:*?"<>|]+/g,'-');
  var blob=new Blob(['\ufeff'+csvFor(secId,folderId)], {type:'text/csv;charset=utf-8'});
  var a=document.createElement('a'); a.href=URL.createObjectURL(blob); a.download=name;
  document.body.appendChild(a); a.click();
  setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 600);
  toast('CSV exported');
}

function renderFavs(){
  current={sec:null, folder:null};
  var list=getFavs();
  var rows=list.map(function(f){
    var k=kind(f.m), secTitle=(byId[f.sec]||{}).title||'';
    return '<div class="row" data-'+((f.f)?'folder':'open')+'="'+esc(f.id)+'" data-sec="'+esc(f.sec)+'" data-name="'+esc(f.n)+'" data-mime="'+esc(f.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(f.n)+'</span>'
      +'<span class="mt">'+esc(secTitle)+(f.path?' / '+esc(f.path):'')+'</span>'
      +starBtn(f.sec,f.id)+'</div>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Favorites</div>'
    +'<div class="vtitle"><h2>Favorites.</h2><span class="meta">'+list.length+' saved</span></div></div>'
    +'<div class="list">'+(rows||'<div class="hintpad">No favorites</div>')+'</div>';
  bindRows();
}

function renderRecent(){
  current={sec:null, folder:null};
  var list=LS.get(K_REC,[]);
  var rows=list.map(function(f){
    var k=kind(f.m), secTitle=(byId[f.sec]||{}).title||'';
    var when='';
    try{ when=new Date(f.t).toLocaleString('en-GB',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'}); }catch(e){}
    return '<div class="row" data-open="'+esc(f.id)+'" data-sec="'+esc(f.sec)+'" data-name="'+esc(f.n)+'" data-mime="'+esc(f.m)+'">'
      +'<span class="ico" style="--c:'+TINT[k]+'">'+svg(k)+'</span>'
      +'<span class="nm">'+esc(f.n)+'</span>'
      +'<span class="mt">'+esc(secTitle)+(f.path?' / '+esc(f.path):'')+'</span>'
      +'<span class="sz">'+esc(when)+'</span>'
      +starBtn(f.sec,f.id)+'</div>';
  }).join('');
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Recent</div>'
    +'<div class="vtitle"><h2>Recent.</h2><span class="meta">'+list.length+(list.length===1?' file':' files')+'</span></div></div>'
    +'<div class="list">'+(rows||'<div class="hintpad">No recent files</div>')+'</div>';
  bindRows();
}

/* ---------- ozmo ---------- */
var OZCFG=null;
var K_OZBASE='zeyad-ozmo-base';
function ozSetState(txt){ var el=document.getElementById('ozstate'); if(el) el.textContent=txt; }
function ozWaitEl(txt){
  var log=document.getElementById('ozlog'); if(!log) return null;
  var el=log.querySelector('.ozwait');
  if(!el){ el=document.createElement('div'); el.className='bub a ozwait'; log.appendChild(el); }
  el.textContent=txt; log.scrollTop=log.scrollHeight; return el;
}
function ozDropWait(){ var log=document.getElementById('ozlog'); if(!log) return; var el=log.querySelector('.ozwait'); if(el) el.remove(); }
function ozUrlsFrom(txt){
  var urls=[];
  String(txt||'').split('\n').forEach(function(line){
    line=line.trim(); if(!line) return;
    try{
      var o=JSON.parse(line);
      var m=String((o && o.message) || '').match(/https?:\/\/[^\s"']+/i);
      if(m) urls.push(m[0]);
    }catch(e){}
  });
  urls=urls.filter(function(u,k){ return urls.indexOf(u)===k; });
  return urls.reverse();
}
function ozCandidates(){
  return fetch('config.json?t='+Date.now(), {cache:'no-store'})
    .then(function(r){ return r.json(); })
    .catch(function(){ return {}; })
    .then(function(cfg){
      cfg=cfg||{};
      var askPath=cfg.ozmoAskPath || '/public/ask';
      var topics=cfg.ozmoNtfyTopics || (cfg.ozmoNtfyTopic ? [cfg.ozmoNtfyTopic] : ['ozmo-zeyad-2f7c1a9b']);
      var cached=LS.get(K_OZBASE,'') || cfg.ozmoApiBase || '';
      return Promise.all(topics.map(function(t){
        return fetch('https://ntfy.sh/'+encodeURIComponent(t)+'/json?poll=1&since=30m', {cache:'no-store'})
          .then(function(r){ return r.text(); })
          .catch(function(){ return ''; })
          .then(function(txt){ return ozUrlsFrom(txt); });
      })).then(function(lists){
        var urls=[];
        lists.forEach(function(list){
          list.slice(0,3).forEach(function(u){ if(urls.indexOf(u)===-1) urls.push(u); });
        });
        if(cached && urls.indexOf(cached)===-1) urls.push(cached);
        return {urls:urls, askPath:askPath, cached:cached, topics:topics};
      });
    });
}
function ozPost(base, askPath, text){
  var ctrl=(typeof AbortController!=='undefined') ? new AbortController() : null;
  var timer=setTimeout(function(){ if(ctrl) ctrl.abort(); }, 12000);
  var opts={method:'POST', headers:{'content-type':'application/json'}, body:JSON.stringify({question:text})};
  if(ctrl) opts.signal=ctrl.signal;
  return fetch(String(base).replace(/\/+$/,'')+(askPath||'/public/ask'), opts)
    .then(function(r){
      clearTimeout(timer);
      if(!r.ok) throw new Error('http '+r.status);
      return r.text();
    })
    .then(function(txt){ clearTimeout(timer); return txt; }, function(e){ clearTimeout(timer); throw e; });
}
function ozAnswer(txt){
  var out=txt, parsed=null;
  try{ parsed=JSON.parse(txt); }catch(e){}
  if(parsed && typeof parsed==='object'){
    out = parsed.answer || parsed.response || parsed.text || parsed.reply || parsed.output || parsed.message || txt;
    if(typeof out!=='string') out=JSON.stringify(out);
  }
  return out;
}
function ozTryList(list, k, text){
  if(k>=list.length) return Promise.reject(new Error('all failed'));
  return ozPost(list[k], OZCFG && OZCFG.askPath, text)
    .then(function(txt){ return {text:ozAnswer(txt), base:list[k]}; })
    .catch(function(){ return ozTryList(list, k+1, text); });
}
function ozProbe(base){
  var ctrl=(typeof AbortController!=='undefined') ? new AbortController() : null;
  var timer=setTimeout(function(){ if(ctrl) ctrl.abort(); }, 7000);
  var opts={method:'GET', cache:'no-store'};
  if(ctrl) opts.signal=ctrl.signal;
  return fetch(String(base).replace(/\/+$/,'')+'/', opts).then(function(){ clearTimeout(timer); return base; },
    function(e){ clearTimeout(timer); throw e; });
}
function ozProbeList(list, k){
  if(k>=list.length) return Promise.reject(new Error('none alive'));
  return ozProbe(list[k]).catch(function(){ return ozProbeList(list, k+1); });
}
function ozDiscover(cb, attempt){
  attempt=attempt||0;
  if(attempt===0) ozSetState('بيدور على السيرفر…');
  ozCandidates().then(function(res){
    OZCFG=res;
    if(!res.urls.length) throw new Error('no candidates');
    return ozProbeList(res.urls, 0);
  }).then(function(base){
    OZCFG.baseUrl=base;
    LS.set(K_OZBASE, base);
    ozSetState('متصل');
    if(cb) cb(OZCFG);
  }).catch(function(){
    if(!document.getElementById('ozstate')) return;
    if(attempt<6){
      ozSetState('السيرفر بيعيد التشغيل…');
      setTimeout(function(){ ozDiscover(cb, attempt+1); }, 5000);
    } else {
      ozSetState('غير متاح');
      if(cb) cb(OZCFG||{});
    }
  });
}
function ozHist(){ return LS.get(K_OZ,[]); }
function ozSave(list){ LS.set(K_OZ, list.slice(-60)); }
var OZIDX=null, OZIDXP=null;
function ozEnsureIndex(){
  if(OZIDXP) return OZIDXP;
  OZIDXP=fetch('files-index.json?t='+Date.now(), {cache:'no-store'})
    .then(function(r){ return r.json(); })
    .then(function(j){
      var map={};
      ((j && j.files) || []).forEach(function(f){ map[f.id]={name:f.name, path:f.path, link:f.link}; });
      OZIDX=map; return map;
    })
    .catch(function(){ OZIDX={}; return OZIDX; });
  return OZIDXP;
}
function ozDriveInfo(url){
  var m=url.match(/drive\.google\.com\/file\/d\/([A-Za-z0-9_-]{10,})/)
      || url.match(/drive\.google\.com\/open\?[^ ]*\bid=([A-Za-z0-9_-]{10,})/)
      || url.match(/drive\.google\.com\/[^ ]*[?&]id=([A-Za-z0-9_-]{10,})/);
  if(m) return {kind:'file', id:m[1], url:url};
  var f=url.match(/drive\.google\.com\/drive\/(?:u\/\d+\/)?folders\/([A-Za-z0-9_-]{10,})/);
  if(f) return {kind:'folder', id:f[1], url:url};
  return null;
}
function ozDriveCard(info){
  var el=document.createElement('div');
  el.className='dcard';
  var icon=info.kind==='folder' ? 'folder' : 'file';
  el.innerHTML='<span class="dico">'+svg(icon)+'</span>'
    +'<span class="dtx"><b data-did="'+esc(info.id)+'">'+(info.kind==='folder'?'Drive folder':'Drive file')+'</b><small></small></span>'
    +'<span class="dacts"><a class="btn ghost" href="'+esc(info.url)+'" target="_blank" rel="noopener">افتح في درايف</a>'
    +'<button class="btn ghost" type="button" data-cpurl="'+esc(info.url)+'">Copy link</button></span>';
  return el;
}
function ozBindCopy(scope){
  scope.querySelectorAll('[data-cpurl]').forEach(function(b){
    b.onclick=function(ev){ ev.preventDefault(); ev.stopPropagation(); copyText(b.getAttribute('data-cpurl'),'Link copied'); };
  });
}
function ozFillNames(scope){
  if(!OZIDX) return;
  (scope||document).querySelectorAll('[data-did]').forEach(function(b){
    var e=OZIDX[b.getAttribute('data-did')];
    if(!e) return;
    b.textContent=e.name;
    var small=b.parentNode.querySelector('small');
    if(small && e.path) small.textContent=e.path;
  });
}
function ozRenderBody(el, text){
  var re=/(https?:\/\/[^\s<>"']+)/g;
  var parts=String(text||'').split(re);
  var cards=[];
  for(var i=0;i<parts.length;i++){
    var part=parts[i];
    if(!part) continue;
    if(i%2===0){ el.appendChild(document.createTextNode(part)); continue; }
    var info=ozDriveInfo(part);
    if(info){ cards.push(info); }
    else {
      var a=document.createElement('a');
      a.className='lnk'; a.href=part; a.target='_blank'; a.rel='noopener'; a.textContent=part;
      el.appendChild(a);
    }
  }
  if(cards.length){
    var wrap=document.createElement('div');
    wrap.className='cards';
    cards.forEach(function(c){ wrap.appendChild(ozDriveCard(c)); });
    el.appendChild(wrap);
    ozEnsureIndex().then(function(){ ozFillNames(wrap); });
  }
}
function ozBubbleEl(m){
  var d=document.createElement('div');
  d.className='bub '+(m.r==='u'?'u':(m.r==='e'?'e':'a'));
  if(m.r==='u') d.textContent=m.t;
  else { ozRenderBody(d, m.t); ozBindCopy(d); }
  return d;
}
function renderOzmo(){
  current={sec:null, folder:null};
  var hist=ozHist();
  view.innerHTML='<div class="viewhead"><div class="crumbs"><a href="#/">Home</a><span class="sepc">/</span>Ozmo</div>'
    +'<div class="vtitle"><h2>Ozmo.</h2><span class="meta" id="ozstate" dir="auto">بيدور على السيرفر…</span>'
    +'<span class="acts"><button class="btn ghost" id="ozclear" type="button">Clear chat</button></span></div></div>'
    +'<div class="chat"><div class="chatlog" id="ozlog"></div>'
    +'<form class="chatbar" id="ozform"><input id="ozin" placeholder="Ask Ozmo" autocomplete="off" spellcheck="false" aria-label="Message Ozmo"><button class="btn ghost" type="submit">Send</button></form>'
    +'<div class="chatcfg" id="ozcfg"></div></div>';
  var log=document.getElementById('ozlog');
  hist.forEach(function(m){ log.appendChild(ozBubbleEl(m)); });
  log.scrollTop=log.scrollHeight;
  ozDiscover(function(){});
  var clr=document.getElementById('ozclear');
  if(clr) clr.onclick=function(){ ozSave([]); renderOzmo(); };
  var form=document.getElementById('ozform');
  if(form) form.onsubmit=function(ev){ ev.preventDefault(); var inp=document.getElementById('ozin'); var t=(inp.value||'').trim(); if(!t) return; inp.value=''; ozSend(t); };
}
function ozAppend(m){
  var list=ozHist(); list.push(m); ozSave(list);
  var log=document.getElementById('ozlog');
  if(!log) return;
  log.appendChild(ozBubbleEl(m));
  log.scrollTop=log.scrollHeight;
}
function ozSend(text){
  ozAppend({r:'u', t:text, ts:Date.now()});
  var attempt=0, MAX=6;
  function round(){
    attempt++;
    if(attempt===1){ ozSetState('بيدور على السيرفر…'); ozWaitEl('بيدور على السيرفر…'); }
    else { ozSetState('السيرفر بيعيد التشغيل…'); ozWaitEl('السيرفر بيعيد التشغيل… محاولة '+attempt+' من '+MAX); }
    ozCandidates().then(function(res){
      OZCFG=res;
      if(!res.urls.length) throw new Error('no candidates');
      return ozTryList(res.urls, 0, text);
    }).then(function(out){
      LS.set(K_OZBASE, out.base);
      OZCFG.baseUrl=out.base;
      ozSetState('متصل');
      ozDropWait();
      ozAppend({r:'a', t: out.text || '(empty reply)', ts:Date.now()});
    }).catch(function(){
      if(attempt<MAX){ setTimeout(round, 4000); }
      else {
        ozSetState('غير متاح');
        ozDropWait();
        ozAppend({r:'e', t:'أوزمو مش متاح دلوقتي — جرّب تاني بعد شوية.', ts:Date.now()});
      }
    });
  }
  round();
}
buildIndex();

/* ---------- router ---------- */
function markTab(t){ const a=document.querySelector('nav a[data-tab="'+t+'"]'); if(a) a.classList.add('on'); }
function route(){
  const h=location.hash.replace(/^#\/?/,'');
  const parts=h.split('/').filter(Boolean);
  document.querySelectorAll('nav a').forEach(a=>a.classList.remove('on'));
  if(!parts.length){ renderHome(); return; }
  if(parts[0]==='fav'){ markTab('fav'); renderFavs(); return; }
  if(parts[0]==='recent'){ markTab('recent'); renderRecent(); return; }
  if(parts[0]==='ozmo'){ markTab('ozmo'); renderOzmo(); return; }
  renderSection(parts[0], parts[1]||null);
}
window.addEventListener('hashchange',()=>{ if(q.value){ q.value=''; } route(); });
q.addEventListener('input',()=>{ if(MODE==='browse') search(q.value); });
document.addEventListener('keydown',e=>{
  if(e.key==='/'&&document.activeElement!==q){e.preventDefault();q.focus();q.select();}
  if(e.key==='Escape'){ if(document.getElementById('ov').classList.contains('open')) closeViewer();
    else if(document.activeElement===q){q.value='';q.blur();route();} }
});
document.getElementById('pclose').onclick=closeViewer;
document.getElementById('ov').addEventListener('click',e=>{ if(e.target.id==='ov') closeViewer(); });

const cbtn=document.getElementById('collapse');
try{ if(localStorage.getItem('zeyad-side')==='collapsed') document.body.classList.add('side-collapsed'); }catch(e){}
if(cbtn) cbtn.onclick=function(){
  const c=document.body.classList.toggle('side-collapsed');
  try{ localStorage.setItem('zeyad-side', c?'collapsed':'open'); }catch(e){}
};

function tick(){
  const now=new Date();
  const t=new Intl.DateTimeFormat('en-GB',{timeZone:'Africa/Cairo',hour:'2-digit',minute:'2-digit',hour12:false}).format(now);
  const d=new Intl.DateTimeFormat('en-GB',{timeZone:'Africa/Cairo',weekday:'short',day:'numeric',month:'short'}).format(now);
  const c=document.getElementById('clock'); if(c) c.textContent=t;
  const td=document.getElementById('today'); if(td) td.textContent=d+' · Cairo';
}
setInterval(tick,20000);

if(MODE==='links'){ renderLinks(); } else { route(); }
"""

JS = JS.replace("__DATA__", json.dumps(DATA, ensure_ascii=False, separators=(",", ":")))
JS = JS.replace("__LINKS__", json.dumps(LINKS, ensure_ascii=False, separators=(",", ":")))

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<title>Zeyad — Work · Study · Code</title>
<meta name="theme-color" content="#06070A">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='16' fill='%230A0B10'/><path d='M20 20h24L20 44h24' stroke='%23F5F6F8' stroke-width='5' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>">
<style>
__FONTS__
__CSS__
</style>
</head>
<body>
<div class="aura"><i class="a1"></i><i class="a2"></i><i class="a3"></i></div>
<div class="grain"></div>
<div class="shell">
  <header class="top">
    <div class="brandrow">
      <a class="brand" href="#/">
        <img class="avatar" src="assets/zeyad.jpg" alt="Zeyad" width="36" height="36" loading="eager">
        <span><b>Zeyad Samy</b></span>
      </a>
      <button class="collapse" id="collapse" type="button" aria-label="Collapse sidebar" title="Collapse sidebar">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m14 6-6 6 6 6"/></svg>
      </button>
    </div>
    <nav>
      <a href="#/" data-sec=""><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/></svg><span>Dashboard</span></a>
      <a href="#/work" data-sec="work"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8.5 7V5.5A1.5 1.5 0 0 1 10 4h4a1.5 1.5 0 0 1 1.5 1.5V7M3 12h18"/></svg><span>Work</span></a>
      <a href="#/study" data-sec="study"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5v-13Z"/><path d="M20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5v-13Z"/></svg><span>Study</span></a>
      <a href="#/code" data-sec="code"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m9 8.5-4 3.5 4 3.5M15 8.5l4 3.5-4 3.5"/></svg><span>Code</span></a>
      <a href="#/fav" data-tab="fav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m12 4.5 2.35 4.9 5.15.72-3.75 3.63.9 5.25L12 16.5l-4.65 2.5.9-5.25L4.5 10.1l5.15-.72L12 4.5Z"/></svg><span>Favorites</span></a>
      <a href="#/recent" data-tab="recent"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg><span>Recent</span></a>
      <a href="#/ozmo" data-tab="ozmo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 6.5A2 2 0 0 1 6.5 4.5h11a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-6l-4.5 3.5v-3.5h-.5a2 2 0 0 1-2-2v-7Z"/><path d="M9 8.5h6M9 11.5h4"/></svg><span>Ozmo</span></a>
    </nav>
    <div class="searchwrap">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>
      <input id="q" type="search" placeholder="Search every folder" autocomplete="off" spellcheck="false" aria-label="Search">
      <kbd>/</kbd>
    </div>
  </header>
  <main id="view"></main>
</div>

<div class="ov" id="ov">
  <div class="panel">
    <div class="phead">
      <span class="nm" id="pname"></span>
      <span class="mt" id="pmeta"></span>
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
# ---------- files-index.json (for Ozmo file lookup) ----------
def write_files_index():
    import datetime
    files, seen = [], set()
    for sec in DATA["sections"]:
        def walk(fid, trail):
            for e in sec["kids"].get(fid, []):
                if e["f"]:
                    if e["i"] in seen:
                        continue
                    seen.add(e["i"])
                    walk(e["i"], trail + [e["n"]])
                else:
                    files.append({
                        "name": e["n"],
                        "path": sec["title"] + "/" + ("/".join(trail) + "/" if trail else ""),
                        "id": e["i"],
                        "link": "https://drive.google.com/file/d/%s/view" % e["i"],
                        "mime": e["m"],
                        "size": e["s"],
                        "modified": e["d"],
                        "section": sec["id"],
                    })
        for r in sec["roots"]:
            if r in seen:
                continue
            seen.add(r)
            walk(r, [])
    uniq = {}
    for f in files:
        uniq.setdefault(f["id"], f)
    files = list(uniq.values())
    payload = {
        "generated": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "count": len(files),
        "files": files,
    }
    path = os.path.join(HERE, "files-index.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, separators=(",", ":"))
    print("files-index:", len(files), "files,", os.path.getsize(path), "bytes")


HTML = HTML.replace("__FONTS__", FONT_CSS).replace("__CSS__", CSS).replace("__JS__", JS)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(HTML)
write_files_index()
print("wrote", OUT, len(HTML.encode()), "bytes;",
      {s["id"]: s["counts"] for s in DATA["sections"]})
