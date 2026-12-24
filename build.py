#!/usr/bin/env python3
"""Build Zeyad's dashboard: one static page, fonts inlined, Drive links from his account."""
import base64, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "src", "fonts")
OUT = os.path.join(HERE, "index.html")

def b64(name):
    with open(os.path.join(FONTS, name), "rb") as f:
        return base64.b64encode(f.read()).decode()

FONT_CSS = ""
for fam, weight, f in [
    ("Geist", 400, "Geist-Regular.woff2"),
    ("Geist", 500, "Geist-Medium.woff2"),
    ("Geist", 600, "Geist-SemiBold.woff2"),
    ("Geist Mono", 400, "GeistMono-Regular.woff2"),
]:
    FONT_CSS += (
        "@font-face{font-family:'%s';font-style:normal;font-weight:%d;font-display:swap;"
        "src:url(data:font/woff2;base64,%s) format('woff2')}\n" % (fam, weight, b64(f))
    )

D = "https://drive.google.com/drive/folders/"

SECTIONS = [
    {
        "id": "work", "no": "01", "title": "Work", "brand": "Mindsincedits",
        "kicker": "Video · editing · clients",
        "blurb": "Every client folder, delivery and raw footage.",
        "accent": "#FFB47A",
        "root": {"name": "All work files", "url": D + "12NtJ9hlxF4Dl_xy7xWgpaR9FRv40XbQU"},
        "cards": [
            {"name": "URFit", "ar": "يورفت", "meta": "Raw footage · 7 shots, 4K", "icon": "clapper",
             "url": D + "1BSNSv_EYTViLTG4LGT3Ns2BFgbfOLJU1"},
            {"name": "URFit Deliveries", "ar": "تسليمات", "meta": "12-16 · 12-03 · Kofta 4K", "icon": "send",
             "url": D + "1Lv-57lAL4FB61KWwhhbnrixr3FCro9uN"},
            {"name": "Al Fozan", "ar": "الفوزان", "meta": "10 reels · factory series", "icon": "film",
             "url": D + "1cwnr4R8Ll1lccBUn91kboAs8B-2Jg6Eg"},
            {"name": "XPert Way", "ar": "", "meta": "6 videos · Mazda CX-9", "icon": "car",
             "url": D + "11uHjCAeXOl2adngIIWiSnNbcMqYIwKHp"},
            {"name": "Sky Color Car", "ar": "", "meta": "Wrap · before & after", "icon": "car",
             "url": D + "1PziAIIgKUPxmkZk_hqiALDr5Bd-8QGTj"},
            {"name": "Misc videos", "ar": "متفرقة", "meta": "Loose clips", "icon": "film",
             "url": D + "1CcE0nzEpzPA6FqA9R2Cst0WRTw3CjeGz"},
            {"name": "Unassigned", "ar": "غير محدد", "meta": "21 · 30 · DONE", "icon": "box",
             "url": D + "1wuRoaO7nhgbX42LOOd8kmuii6Zj27WFX"},
        ],
    },
    {
        "id": "study", "no": "02", "title": "Study", "brand": "Term 1 · Baccalaureate",
        "kicker": "Books · projects · plan",
        "blurb": "Second baccalaureate, term one, all in one shelf.",
        "accent": "#7FB0FF",
        "root": {"name": "All study files", "url": D + "18lPb_Wn_xnZT_EhuMK9QzAGivJcrBCCp"},
        "chips": [
            {"name": "Arabic", "url": D + "1S7cFqmMta058mGn724AUgtgtc0lDAbTI"},
            {"name": "English", "url": D + "1k2t7zvnHGNw9xs1SUvnQ3HKTp1PJt3aM"},
            {"name": "History", "url": D + "11NeBl3Th2Rz7flvlHnx8pWJmqYZEBLBY"},
            {"name": "Physics", "url": D + "1cYwXab2fMUSVAnyrTjGpyiadUF1ggZFy"},
        ],
        "cards": [
            {"name": "Term 1 — subjects", "ar": "الترم الأول", "meta": "Arabic · English · History · Physics", "icon": "book",
             "url": D + "1-BOPQRb4D-I5j_qVBTvngpm9vNo8w4Xm"},
            {"name": "Research projects", "ar": "المشاريع", "meta": "4 subjects · sessions 1–4", "icon": "users",
             "url": D + "12uH7FJXwcLOZ1sVf9sk5M-Ef4Zr7eaKU"},
            {"name": "Textbooks", "ar": "الكتب", "meta": "Full books · revision PDFs", "icon": "book",
             "url": D + "1ndSaSW_IM0w7LdLzP8ZQ4_zcXoYexiB6"},
            {"name": "Study plan", "ar": "الخطة", "meta": "Dec 7–29 · 23 days", "icon": "calendar",
             "url": D + "1170nGV5WmQaklyk5dch6SvRdrh0k47AM"},
            {"name": "Plan website", "ar": "", "meta": "Live · ticks save", "icon": "globe", "live": True,
             "url": "https://zeyadxsamy-del.github.io/zizo-plan/"},
        ],
    },
    {
        "id": "code", "no": "03", "title": "Code", "brand": "Apps & tools",
        "kicker": "Apps · extensions · builds",
        "blurb": "Everything built, signed and shipped.",
        "accent": "#A99BFF",
        "root": {"name": "All projects", "url": D + "1OBGwn2N6mWvvdAaLR_D60Dq5uL6-oNgS"},
        "cards": [
            {"name": "Apps", "ar": "التطبيقات", "meta": "Plan · Gallery · Shelf · Keyboard · Hours · Until", "icon": "grid",
             "url": D + "1y7mZSWxAkq73S3okbxKjPAoOu3JYTB2H"},
            {"name": "Extensions", "ar": "الإضافات", "meta": "Video Boost · SOT · Tabs · ORO", "icon": "puzzle",
             "url": D + "1UdftE97QUmOZrGbjzOWtbd1CTYKeaYb4"},
            {"name": "Software", "ar": "البرامج", "meta": "Builds & APKs", "icon": "chip",
             "url": D + "1R0Q_JEH0LqFAei7_ETCriwogogw3oHc9"},
            {"name": "Signing keys", "ar": "المفاتيح", "meta": "Keystore · keep safe", "icon": "key",
             "url": D + "15g7pmrLyIRrS1Hbk_KKnjs4pe4E44msu"},
            {"name": "GitHub", "ar": "", "meta": "zeyadxsamy-del", "icon": "code", "live": True,
             "url": "https://github.com/zeyadxsamy-del"},
        ],
    },
]

ICONS = {
    "clapper": '<path d="M4 8.5A2.5 2.5 0 0 1 6.5 6h11A2.5 2.5 0 0 1 20 8.5v8A2.5 2.5 0 0 1 17.5 19h-11A2.5 2.5 0 0 1 4 16.5v-8Z"/><path d="m4 10 16-3M9.5 8.8 12 5.3m4 2.6 2.4-3.4"/>',
    "send": '<path d="M20 4 3.6 10.4c-.8.3-.8 1.4 0 1.7l6 2.3 2.3 6c.3.8 1.4.8 1.7 0L20 4Z"/><path d="m9.6 14.4 4.6-4.6"/>',
    "film": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M7.5 5v14M16.5 5v14M3 9.5h4.5M3 14.5h4.5M16.5 9.5H21M16.5 14.5H21"/>',
    "car": '<path d="M4.5 15.5v2.2c0 .5.4.8.8.8h1.4c.4 0 .8-.3.8-.8v-2.2m9 0v2.2c0 .5.4.8.8.8h1.4c.4 0 .8-.3.8-.8v-2.2"/><path d="M3.6 15.5h16.8c.5 0 .9-.4.8-.9l-.6-3.2a2.5 2.5 0 0 0-1.4-1.9l-2.6-1.2a3 3 0 0 0-1.3-.3H8.7c-.5 0-.9.1-1.3.3L4.8 9.5a2.5 2.5 0 0 0-1.4 1.9l-.6 3.2c-.1.5.3.9.8.9Z"/><path d="M6.5 12.4h.01M17.5 12.4h.01"/>',
    "box": '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/>',
    "book": '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5v-13Z"/><path d="M20 5.5A1.5 1.5 0 0 0 18.5 4H13v16h5.5a1.5 1.5 0 0 0 1.5-1.5v-13Z"/>',
    "users": '<circle cx="9" cy="8.5" r="3.2"/><path d="M3.5 19.5c0-3 2.5-4.8 5.5-4.8s5.5 1.8 5.5 4.8"/><path d="M16.2 6.1a3.1 3.1 0 0 1 0 6M17.5 14.9c2 .5 3.3 2.1 3.3 4.6"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8.5 3v4M15.5 3v4"/>',
    "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.6 12h16.8M12 3.5c2.4 2.6 3.6 5.5 3.6 8.5S14.4 18.4 12 20.5c-2.4-2.1-3.6-5.5-3.6-8.5S9.6 6.1 12 3.5Z"/>',
    "grid": '<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
    "puzzle": '<path d="M10 4.5a2 2 0 1 1 4 0V6h2.5A1.5 1.5 0 0 1 18 7.5V10h1.5a2 2 0 1 1 0 4H18v2.5a1.5 1.5 0 0 1-1.5 1.5H14v-1.5a2 2 0 1 0-4 0V18H7.5A1.5 1.5 0 0 1 6 16.5V14H4.5a2 2 0 1 1 0-4H6V7.5A1.5 1.5 0 0 1 7.5 6H10V4.5Z"/>',
    "chip": '<rect x="7" y="7" width="10" height="10" rx="2.5"/><path d="M10 3.5v3M14 3.5v3M10 17.5v3M14 17.5v3M3.5 10h3M3.5 14h3M17.5 10h3M17.5 14h3"/>',
    "key": '<circle cx="8" cy="12" r="3.6"/><path d="M11.6 12H21M18 12v3M15 12v2.2"/>',
    "code": '<path d="m9 8.5-4 3.5 4 3.5M15 8.5l4 3.5-4 3.5"/>',
}


def card_html(c, accent):
    icon = ICONS.get(c.get("icon", "box"), ICONS["box"])
    ar = ('<span class="ar">%s</span>' % c["ar"]) if c.get("ar") else ""
    live = '<span class="live"><i></i>live</span>' if c.get("live") else ""
    return (
        '<a class="card" href="%s" target="_blank" rel="noopener" data-name="%s %s %s">'
        '<span class="glyph">%s</span>'
        '<span class="body"><span class="title">%s%s</span>'
        '<span class="meta">%s</span></span>'
        '%s<span class="arrow">%s</span>'
        "</a>"
    ) % (
        c["url"], c["name"].lower(), c.get("ar", ""), c["meta"].lower(),
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % icon,
        c["name"], ar, c["meta"], live,
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg>',
    )


sections_html = ""
for s in SECTIONS:
    chips = ""
    if s.get("chips"):
        chips = '<div class="chips">' + "".join(
            '<a class="chip" href="%s" target="_blank" rel="noopener">%s</a>' % (ch["url"], ch["name"])
            for ch in s["chips"]
        ) + "</div>"
    sections_html += f"""
    <section class="section" id="{s['id']}" style="--accent:{s['accent']}">
      <div class="shead">
        <div class="stitles">
          <p class="eyebrow"><span class="snum">{s['no']}</span><span class="sep">/</span>{s['brand']}<span class="sep">/</span>{s['kicker']}</p>
          <h2>{s['title']}<span class="dot">.</span></h2>
          <p class="blurb">{s['blurb']}</p>
        </div>
        <a class="openall" href="{s['root']['url']}" target="_blank" rel="noopener">{s['root']['name']}
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M9 7h8v8"/></svg>
        </a>
      </div>
      {chips}
      <div class="grid">
        {''.join(card_html(c, s['accent']) for c in s['cards'])}
      </div>
    </section>
    """

total = sum(len(s["cards"]) for s in SECTIONS)

jump_rows = "".join(
    '<a class="jrow" href="#%s" style="--c:%s"><span class="d"></span>'
    '<span class="n">%s</span><span class="c">%02d</span></a>' % (s["id"], s["accent"], s["title"], len(s["cards"]))
    for s in SECTIONS
)

HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Zeyad — Work · Study · Code</title>
<meta name="description" content="Work, study and code — every folder in one place.">
<meta name="theme-color" content="#06070A">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='16' fill='%230A0B10'/><path d='M20 20h24L20 44h24' stroke='%23F5F6F8' stroke-width='5' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>">
<style>
{FONT_CSS}
:root{{
  --bg:#06070A; --ink:#F3F4F7; --muted:#8B8F9A; --line:rgba(255,255,255,.09);
  --glass1:rgba(255,255,255,.055); --glass2:rgba(255,255,255,.017);
  --radius:22px; --maxw:1180px;
}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
body{{
  margin:0;background:var(--bg);color:var(--ink);
  font-family:Geist,-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",system-ui,sans-serif;
  font-size:15px;line-height:1.5;letter-spacing:-.005em;
  -webkit-font-smoothing:antialiased;overflow-x:hidden;
}}
/* ---------- backdrop ---------- */
.aura{{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden}}
.aura i{{position:absolute;display:block;border-radius:50%;filter:blur(90px);opacity:.5}}
.aura .a1{{width:52vw;height:52vw;left:-12vw;top:-16vw;background:radial-gradient(circle,rgba(255,164,102,.20),transparent 62%)}}
.aura .a2{{width:46vw;height:46vw;right:-10vw;top:6vw;background:radial-gradient(circle,rgba(126,168,255,.18),transparent 62%)}}
.aura .a3{{width:60vw;height:40vw;left:22vw;bottom:-22vw;background:radial-gradient(circle,rgba(160,140,255,.14),transparent 65%)}}
.grain{{position:fixed;inset:0;z-index:1;pointer-events:none;opacity:.5;
  background-image:radial-gradient(rgba(255,255,255,.055) .5px,transparent .5px);background-size:3px 3px;
  mask-image:radial-gradient(circle at 50% 30%,#000,transparent 80%)}}
/* ---------- shell ---------- */
.shell{{position:relative;z-index:2;max-width:var(--maxw);margin:0 auto;padding:0 26px 90px}}
/* ---------- top bar ---------- */
header.top{{position:sticky;top:0;z-index:40;margin:0 -26px;padding:14px 26px;
  display:flex;align-items:center;gap:18px;
  background:linear-gradient(180deg,rgba(6,7,10,.92),rgba(6,7,10,.62) 70%,rgba(6,7,10,0));
  backdrop-filter:blur(18px) saturate(160%);-webkit-backdrop-filter:blur(18px) saturate(160%)}}
.brand{{display:flex;align-items:center;gap:11px;text-decoration:none;color:var(--ink);flex:0 0 auto}}
.mark{{width:32px;height:32px;border-radius:10px;display:grid;place-items:center;
  background:linear-gradient(160deg,rgba(255,255,255,.14),rgba(255,255,255,.03));
  border:1px solid rgba(255,255,255,.14);box-shadow:0 6px 18px -8px rgba(0,0,0,.9),inset 0 1px 0 rgba(255,255,255,.16)}}
.mark svg{{width:17px;height:17px}}
.brand b{{font-weight:600;font-size:15px;letter-spacing:-.01em}}
.brand span{{display:block;font-size:10.5px;letter-spacing:.13em;text-transform:uppercase;color:var(--muted);font-family:'Geist Mono',monospace;margin-top:-2px}}
nav{{display:flex;gap:4px;margin-left:8px}}
nav a{{font-size:13.5px;color:var(--muted);text-decoration:none;padding:7px 13px;border-radius:999px;
  border:1px solid transparent;transition:.22s}}
nav a:hover{{color:var(--ink);background:rgba(255,255,255,.05)}}
nav a.on{{color:var(--ink);background:rgba(255,255,255,.075);border-color:rgba(255,255,255,.10)}}
.searchwrap{{margin-left:auto;position:relative;flex:0 1 250px}}
.searchwrap svg{{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:15px;height:15px;color:var(--muted);pointer-events:none}}
input#q{{width:100%;background:rgba(255,255,255,.045);border:1px solid var(--line);color:var(--ink);
  border-radius:11px;padding:9px 12px 9px 34px;font:inherit;font-size:13.5px;outline:none;transition:.2s}}
input#q::placeholder{{color:#71757f}}
input#q:focus{{border-color:rgba(255,255,255,.24);background:rgba(255,255,255,.07)}}
kbd{{position:absolute;right:9px;top:50%;transform:translateY(-50%);font-family:'Geist Mono',monospace;
  font-size:10.5px;color:#6f737d;border:1px solid var(--line);border-radius:6px;padding:2px 5px;pointer-events:none}}
input#q:focus + kbd{{display:none}}
/* ---------- hero ---------- */
.hero{{padding:78px 0 54px}}
.kicker{{display:inline-flex;align-items:center;gap:9px;font-family:'Geist Mono',monospace;font-size:11px;
  letter-spacing:.16em;text-transform:uppercase;color:var(--muted);margin-bottom:22px}}
.kicker .pulse{{width:6px;height:6px;border-radius:50%;background:#6EE7A8;box-shadow:0 0 0 0 rgba(110,231,168,.6);animation:pulse 2.6s infinite}}
@keyframes pulse{{0%{{box-shadow:0 0 0 0 rgba(110,231,168,.45)}}70%{{box-shadow:0 0 0 9px rgba(110,231,168,0)}}100%{{box-shadow:0 0 0 0 rgba(110,231,168,0)}}}}
h1{{margin:0;font-size:clamp(36px,6.2vw,68px);line-height:1.02;font-weight:600;letter-spacing:-.035em}}
h1 em{{font-style:normal;background:linear-gradient(92deg,#FFD3B0,#BFCBFF 48%,#C9BEFF);
  -webkit-background-clip:text;background-clip:text;color:transparent}}
.lede{{margin:20px 0 0;max-width:46ch;color:#A6AAB4;font-size:16.5px;line-height:1.6}}
.stats{{display:flex;flex-wrap:wrap;gap:10px;margin-top:34px}}
.stat{{display:flex;align-items:baseline;gap:8px;padding:9px 15px;border-radius:12px;
  background:linear-gradient(180deg,var(--glass1),var(--glass2));border:1px solid var(--line);
  backdrop-filter:blur(12px)}}
.stat b{{font-size:17px;font-weight:600;font-family:'Geist Mono',monospace;letter-spacing:-.02em}}
.stat span{{font-size:12px;color:var(--muted)}}
.hero-inner{{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;align-items:center}}
.jump{{padding:10px 10px 6px;border-radius:24px;
  background:linear-gradient(180deg,rgba(255,255,255,.062),rgba(255,255,255,.016));
  border:1px solid var(--line);backdrop-filter:blur(18px) saturate(150%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 30px 60px -40px rgba(0,0,0,.95)}}
.jump-t{{margin:8px 10px 6px;font-family:'Geist Mono',monospace;font-size:10px;letter-spacing:.16em;
  text-transform:uppercase;color:#7E828C}}
.jrow{{display:flex;align-items:center;gap:11px;padding:11px 10px;border-radius:14px;text-decoration:none;
  color:inherit;transition:background .2s}}
.jrow:hover{{background:rgba(255,255,255,.055)}}
.jrow .d{{width:7px;height:7px;border-radius:50%;background:var(--c);box-shadow:0 0 14px var(--c)}}
.jrow .n{{font-size:14px;font-weight:500;letter-spacing:-.01em}}
.jrow .c{{margin-left:auto;font-family:'Geist Mono',monospace;font-size:11.5px;color:#74787f}}
.jump-f{{margin:8px 10px 10px;padding-top:10px;border-top:1px solid rgba(255,255,255,.06);
  font-size:11.5px;color:#6F737D;line-height:1.45}}
/* ---------- sections ---------- */
.section{{position:relative;padding:58px 0 18px;scroll-margin-top:86px}}
.section + .section{{border-top:1px solid rgba(255,255,255,.055);margin-top:34px}}
.section::before{{content:"";position:absolute;left:-40px;top:20px;width:300px;height:190px;pointer-events:none;
  background:radial-gradient(60% 60% at 30% 30%,color-mix(in srgb,var(--accent) 16%,transparent),transparent 70%);
  filter:blur(34px);opacity:.5}}
.shead{{display:flex;align-items:flex-start;gap:18px;position:relative}}
.eyebrow{{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin:0 0 12px;
  font-family:'Geist Mono',monospace;font-size:10.5px;letter-spacing:.15em;text-transform:uppercase;color:#7E828C}}
.eyebrow .snum{{color:var(--accent)}}
.eyebrow .sep{{opacity:.3}}
.stitles h2{{margin:0;font-size:clamp(30px,4vw,42px);font-weight:600;letter-spacing:-.032em;line-height:.98}}
.stitles h2 .dot{{color:var(--accent)}}
.openall{{margin-left:auto;display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:#C9CCD4;
  text-decoration:none;padding:8px 13px;border-radius:999px;border:1px solid var(--line);
  background:rgba(255,255,255,.03);transition:.2s;white-space:nowrap;margin-bottom:2px}}
.openall:hover{{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.2)}}
.openall svg{{width:13px;height:13px;opacity:.7}}
.blurb{{margin:14px 0 0;color:#8F939D;font-size:14px;position:relative;max-width:52ch}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px;position:relative}}
.chip{{font-size:12.5px;color:#C6C9D2;text-decoration:none;padding:6px 13px;border-radius:999px;
  border:1px solid var(--line);background:rgba(255,255,255,.028);transition:.2s}}
.chip:hover{{color:var(--ink);border-color:color-mix(in srgb,var(--accent) 55%,transparent);
  background:color-mix(in srgb,var(--accent) 12%,transparent)}}
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:24px;position:relative}}
/* ---------- card ---------- */
.card{{position:relative;display:flex;align-items:center;gap:14px;padding:15px 16px;border-radius:18px;
  text-decoration:none;color:inherit;overflow:hidden;
  background:linear-gradient(180deg,var(--glass1),var(--glass2));
  border:1px solid var(--line);
  backdrop-filter:blur(16px) saturate(150%);-webkit-backdrop-filter:blur(16px) saturate(150%);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.055),0 18px 40px -34px rgba(0,0,0,.9);
  transition:transform .28s cubic-bezier(.2,.7,.3,1),border-color .28s,background .28s,box-shadow .28s}}
.card::after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .3s;
  background:radial-gradient(120% 120% at 0% 0%,color-mix(in srgb,var(--accent) 20%,transparent),transparent 55%)}}
.card:hover{{transform:translateY(-2px);border-color:rgba(255,255,255,.2);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.09),0 24px 50px -30px rgba(0,0,0,.95)}}
.card:hover::after{{opacity:1}}
.card:active{{transform:translateY(0) scale(.996)}}
.glyph{{flex:0 0 38px;height:38px;border-radius:12px;display:grid;place-items:center;
  background:linear-gradient(160deg,rgba(255,255,255,.11),rgba(255,255,255,.025));
  border:1px solid rgba(255,255,255,.10);color:var(--accent)}}
.glyph svg{{width:19px;height:19px}}
.body{{display:flex;flex-direction:column;min-width:0;gap:2px}}
.title{{font-size:14.5px;font-weight:500;letter-spacing:-.012em;display:flex;align-items:center;gap:8px}}
.title .ar{{font-size:11.5px;color:#7E828C;font-weight:400}}
.meta{{font-size:12px;color:#82868F;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.live{{display:inline-flex;align-items:center;gap:4px;font-family:'Geist Mono',monospace;font-size:9.5px;
  letter-spacing:.09em;text-transform:uppercase;color:#8FE3B4;background:rgba(110,231,168,.10);
  border:1px solid rgba(110,231,168,.22);border-radius:999px;padding:1.5px 7px;margin-left:2px}}
.live i{{width:4px;height:4px;border-radius:50%;background:#6EE7A8}}
.arrow{{margin-left:auto;flex:0 0 auto;color:#5F636D;transition:.24s}}
.arrow svg{{width:15px;height:15px;display:block}}
.card:hover .arrow{{color:var(--accent);transform:translate(1px,-1px)}}
/* ---------- footer ---------- */
footer{{margin-top:64px;padding-top:24px;border-top:1px solid var(--line);
  display:flex;flex-wrap:wrap;gap:10px;align-items:center;font-size:12px;color:#71757F}}
footer .right{{margin-left:auto;font-family:'Geist Mono',monospace;font-size:11px;letter-spacing:.04em}}
.empty{{display:none;padding:26px 0;color:#71757F;font-size:14px}}
body.filtering .section.no-match{{display:none}}
/* ---------- responsive ---------- */
@media (max-width:980px){{
  .hero-inner{{grid-template-columns:1fr;gap:34px}}
  .jump{{max-width:420px}}
}}
@media (max-width:860px){{
  .shell{{padding:0 18px 70px}}
  header.top{{margin:0 -18px;padding:12px 18px;gap:10px;flex-wrap:wrap}}
  .searchwrap{{flex:1 1 100%;order:3;margin-left:0}}
  kbd{{display:none}}
  nav{{margin-left:auto}}
  .hero{{padding:36px 0 30px}}
  .lede{{font-size:15.5px}}
  .grid{{grid-template-columns:1fr}}
  .section{{padding:42px 0 12px}}
  .section::before{{left:-30px;width:220px;height:150px}}
  .shead{{flex-wrap:wrap}}
  .openall{{margin-left:0;order:4}}
}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}}}
</style>
</head>
<body>
<div class="aura"><i class="a1"></i><i class="a2"></i><i class="a3"></i></div>
<div class="grain"></div>
<div class="shell">
  <header class="top">
    <a class="brand" href="#top">
      <span class="mark"><svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 20h24L20 44h24"/></svg></span>
      <span><b>Zeyad Samy</b><span>Dashboard</span></span>
    </a>
    <nav id="nav">
      <a href="#work" data-sec="work">Work</a>
      <a href="#study" data-sec="study">Study</a>
      <a href="#code" data-sec="code">Code</a>
    </nav>
    <div class="searchwrap">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>
      <input id="q" type="search" placeholder="Search folders" autocomplete="off" spellcheck="false" aria-label="Search folders">
      <kbd>/</kbd>
    </div>
  </header>

  <main id="top">
    <section class="hero">
     <div class="hero-inner">
      <div class="hero-copy">
        <div class="kicker"><span class="pulse"></span><span id="today">Cairo</span></div>
        <h1>Everything,<br>in <em>one place</em>.</h1>
        <p class="lede">Work, study and code — every folder opens straight from here. No digging through Drive.</p>
        <div class="stats">
          <div class="stat"><b>3</b><span>spaces</span></div>
          <div class="stat"><b>{total}</b><span>folders</span></div>
          <div class="stat"><b>4</b><span>clients</span></div>
          <div class="stat"><b id="clock">—</b><span>Cairo time</span></div>
        </div>
      </div>
      <aside class="jump">
        <p class="jump-t">Spaces</p>
        {jump_rows}
        <p class="jump-f">Every card opens in Google Drive.</p>
      </aside>
     </div>
    </section>

    {sections_html}

    <p class="empty" id="empty">Nothing matches that.</p>

    <footer>
      <span>Built for Zeyad · Work, study &amp; code</span>
      <span class="right">Minds in edits — 2026</span>
    </footer>
  </main>
</div>

<script>
(function(){{
  var q = document.getElementById('q');
  var sections = [].slice.call(document.querySelectorAll('.section'));
  var empty = document.getElementById('empty');

  function apply(){{
    var v = q.value.trim().toLowerCase();
    var shown = 0;
    sections.forEach(function(s){{
      var cards = [].slice.call(s.querySelectorAll('.card'));
      var hit = 0;
      cards.forEach(function(c){{
        var ok = !v || c.dataset.name.indexOf(v) > -1;
        c.style.display = ok ? '' : 'none';
        if(ok) hit++;
      }});
      s.classList.toggle('no-match', v && hit === 0);
      var chips = s.querySelector('.chips');
      if(chips) chips.style.display = (v && hit === 0) ? 'none' : '';
      shown += hit;
    }});
    document.body.classList.toggle('filtering', !!v);
    empty.style.display = (v && shown === 0) ? 'block' : 'none';
  }}
  q.addEventListener('input', apply);
  document.addEventListener('keydown', function(e){{
    if(e.key === '/' && document.activeElement !== q){{ e.preventDefault(); q.focus(); q.select(); }}
    if(e.key === 'Escape' && document.activeElement === q){{ q.value=''; apply(); q.blur(); }}
  }});

  // active nav
  var links = [].slice.call(document.querySelectorAll('#nav a'));
  var io = new IntersectionObserver(function(entries){{
    entries.forEach(function(en){{
      if(en.isIntersecting){{
        links.forEach(function(l){{ l.classList.toggle('on', l.dataset.sec === en.target.id); }});
      }}
    }});
  }}, {{rootMargin:'-45% 0px -50% 0px'}});
  sections.forEach(function(s){{ io.observe(s); }});

  // clock + date in Cairo
  function tick(){{
    var now = new Date();
    var t = new Intl.DateTimeFormat('en-GB', {{timeZone:'Africa/Cairo', hour:'2-digit', minute:'2-digit', hour12:false}}).format(now);
    var d = new Intl.DateTimeFormat('en-GB', {{timeZone:'Africa/Cairo', weekday:'short', day:'numeric', month:'short'}}).format(now);
    document.getElementById('clock').textContent = t;
    document.getElementById('today').textContent = d + ' · Cairo';
  }}
  tick(); setInterval(tick, 20000);
}})();
</script>
</body>
</html>
"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(HTML)
print("wrote", OUT, len(HTML.encode()), "bytes")
