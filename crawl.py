import json, os, subprocess, sys, time

OUT = "/tmp/crawl"
BUDGET = float(os.environ.get("BUDGET", "95"))
FOLDER = "application/vnd.google-apps.folder"

SOURCES = [
    {"state": "msi",  "account": "minssyncedits@gmail.com", "roots": None},
    {"state": "work", "account": "zeyadxsamy@gmail.com", "roots": ["12NtJ9hlxF4Dl_xy7xWgpaR9FRv40XbQU", "1bN53f3p-89W_j7c_Pz9CzH0wcomx2euB"]},
    {"state": "study","account": "zeyadxsamy@gmail.com", "roots": ["18lPb_Wn_xnZT_EhuMK9QzAGivJcrBCCp"]},
    {"state": "its",  "account": "itszeyadsamy@gmail.com", "roots": None},
    {"state": "code", "account": "zeyadxsamy@gmail.com", "roots": ["1OBGwn2N6mWvvdAaLR_D60Dq5uL6-oNgS", "1R0Q_JEH0LqFAei7_ETCriwogogw3oHc9"]},
]

def load(state):
    p = os.path.join(OUT, state + ".state.json")
    if os.path.exists(p):
        with open(p) as f:
            return json.load(f)
    return {"data": {}, "queue": None, "truncated": [], "errors": []}

def save(state, st):
    p = os.path.join(OUT, state + ".state.json")
    tmp = p + ".tmp"
    with open(tmp, "w") as f:
        json.dump(st, f, ensure_ascii=False)
    os.replace(tmp, p)

def list_folder(account, fid):
    r = subprocess.run(["tools", "google-drive", "list-folder", "--account-id", account,
                        "--folder-id", fid, "--limit", "100", "--json"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None, (r.stderr or r.stdout)[:300]
    try:
        return json.loads(r.stdout), None
    except Exception as e:
        return None, "parse:%s" % e

def entry(f):
    mime = f.get("mime_type") or ""
    return {"id": f["id"], "name": f.get("name") or "",
            "mime": mime, "size": f.get("size") or 0,
            "mod": f.get("modified_time") or "",
            "folder": mime == FOLDER}

start = time.time()
pending = []
for src in SOURCES:
    st = load(src["state"])
    if st.get("queue") is None:
        # first run: resolve roots
        if src["roots"] is None:
            res, err = list_folder(src["account"], "root")
            if res is None:
                st["errors"].append("root:%s" % err)
                st["queue"] = []
                save(src["state"], st)
                print(src["state"], "ROOT ERROR", err); continue
            roots = []
            for f in res.get("files", []):
                e = entry(f)
                if e["folder"]:
                    roots.append([e["id"], 0, e["name"]])
            if len(res.get("files", [])) >= 100:
                st["truncated"].append("root")
            st["queue"] = roots
        else:
            q = []
            for rid in src["roots"]:
                q.append([rid, 0, ""])
            st["queue"] = q
        st["data"].setdefault("__roots__", {"name": "root", "depth": -1, "children": []})
        save(src["state"], st)
    pending.append(src)

# process breadth-first across sources, round-robin, until budget
i = 0
while pending and time.time() - start < BUDGET:
    src = pending[i % len(pending)]
    i += 1
    st = load(src["state"])
    if not st["queue"]:
        pending.remove(src)
        continue
    fid, depth, name = st["queue"].pop(0)
    res, err = list_folder(src["account"], fid)
    if res is None:
        st["errors"].append("%s:%s" % (fid, err))
        save(src["state"], st)
        continue
    kids = [entry(f) for f in res.get("files", [])]
    if len(kids) >= 100:
        st["truncated"].append(fid)
    st["data"][fid] = {"name": name or fid, "depth": depth, "children": kids}
    for k in kids:
        if k["folder"] and k["id"] not in st["data"]:
            st["queue"].append([k["id"], depth + 1, k["name"]])
    save(src["state"], st)

for src in SOURCES:
    st = load(src["state"])
    print("%-6s data=%d queue=%d trunc=%d errors=%d" % (src["state"], len(st["data"]), len(st["queue"]), len(st["truncated"]), len(st["errors"])))
rem = sum(len(load(s["state"])["queue"]) for s in SOURCES)
print("remaining_queue", rem, "elapsed %.1fs" % (time.time() - start))
sys.exit(0 if rem == 0 else 2)
