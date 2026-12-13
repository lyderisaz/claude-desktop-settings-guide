#!/usr/bin/env python3
"""Build the guide: verify every doc link and evidence quote, then write the data file and the HTML.

Usage:  python3 tools/build.py [--offline]

--offline skips the link check and marks every record's link as unverified.
Outputs (names carry the guide version):
  data/settings-data_v<V>.json
  claude-desktop-settings-guide_v<V>.html
  data/link-check_v<V>.json   (one row per doc URL: status, title, quotes found or missing)
Inputs besides tools/records.py:
  data/app-layout_<look>.json   how one app look draws each Settings section (rows, controls, linked record ids).
                                A record linked from a layout counts as seen in the app. LOOKS lists the looks the
                                page offers; a look without a file is shown as "not captured yet".
"""
import datetime, glob, html, json, os, re, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import records as R  # noqa: E402

GUIDE_VERSION = "1.3"
TARGET_APP_VERSION = "19.9903.1"   # About Claude: Version 19.9903.1 (f254c3), Windows, 2026-12-12
APP_VERSION_CONFIRMED = True
UA = "settings-guide-link-check/1.3"
LOOKS = [("new", "New look (Beta)"), ("old", "Old look")]   # order shown in the page


def norm(s):
    s = html.unescape(s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace(" ", " ").replace("›", ">").replace("→", ">")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([,.;:!?)])", r"\1", s)
    return s.replace("( ", "(").strip().lower()


def page_text(raw):
    raw = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"(?i)</?(b|strong|em|i|a|span|code|u|mark)(\s[^>]*)?>", "", raw)
    return norm(re.sub(r"(?s)<[^>]+>", " ", raw))


def md_text(md):
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)
    return norm(md.replace("**", "").replace("`", ""))


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, resp.geturl(), resp.read().decode("utf-8", "ignore"), None
    except urllib.error.HTTPError as e:
        return e.code, url, "", None
    except Exception as e:  # network refused, DNS, TLS
        return None, url, "", f"{type(e).__name__}: {e}"


def title_of(raw):
    m = re.search(r'<meta property="og:title" content="([^"]*)"', raw) or re.search(r"(?is)<title>(.*?)</title>", raw)
    t = html.unescape(m.group(1)).strip() if m else ""
    return re.sub(r"\s*[|\-–]\s*(Claude Help Center|Claude Code Docs|Claude Docs)\s*$", "", t)


def check_url(base):
    status, final, raw, err = fetch(base)
    text = page_text(raw) if raw else ""
    if "code.claude.com/docs/" in base and status == 200:
        s2, _, md, _ = fetch(base + ".md")
        if s2 == 200:
            text += " " + md_text(md)
    return {"url": base, "status": status, "final_url": final, "title": title_of(raw) if raw else "",
            "error": err, "_text": text}


def main():
    offline = "--offline" in sys.argv
    today = datetime.date.today().isoformat()
    bases = sorted({rec["doc_url"].split("#")[0] for rec in R.RECORDS if rec["doc_url"]})
    if offline:
        checks = {b: {"url": b, "status": None, "title": "", "error": "offline build", "_text": ""} for b in bases}
    else:
        with ThreadPoolExecutor(8) as ex:
            checks = {c["url"]: c for c in ex.map(check_url, bases)}

    out, problems = [], []
    rec_ids = {rec["id"] for rec in R.RECORDS}
    screen_ids = {s["id"] for s in R.SCREENS}
    layouts = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "app-layout_*.json"))):
        lay = json.load(open(f, encoding="utf-8"))
        layouts[lay["look"]] = lay
    where = {}   # record id -> {look: [screen, ...]}
    for look, lay in layouts.items():
        if look not in dict(LOOKS):
            problems.append(f"layout look '{look}' is not in LOOKS")
        for sid, rows in lay["screens"].items():
            if sid not in screen_ids:
                problems.append(f"layout {look}: unknown screen '{sid}'")
            for row in rows:
                for item in [row] + row.get("menu", []):
                    rid = item.get("rid")
                    if rid and rid not in rec_ids:
                        problems.append(f"layout {look}/{sid}: unknown record id '{rid}'")
                    elif rid:
                        where.setdefault(rid, {}).setdefault(look, []).append(sid)
    new = layouts.get("new")
    if new and new["app_version"] != TARGET_APP_VERSION:
        problems.append(f"new-look layout is from {new['app_version']}, TARGET_APP_VERSION is {TARGET_APP_VERSION}")
    app_seen = set(where)
    for rec in R.RECORDS:
        rec = json.loads(json.dumps(rec))
        c = checks.get(rec["doc_url"].split("#")[0]) if rec["doc_url"] else None
        found = bool(c and c["_text"] and norm(rec["evidence"]) in c["_text"])
        rec["doc_title"] = c["title"] if c else None
        rec["verified"] = {
            "app_version": TARGET_APP_VERSION, "app_version_confirmed": APP_VERSION_CONFIRMED,
            "date": today, "link_status": c["status"] if c else None,
            "evidence_found": found if c and c["status"] == 200 else None,
            "app_seen": rec["id"] in app_seen,
            "in_looks": where.get(rec["id"], {}),
        }
        if rec["id"] in app_seen and c and c["status"] == 200 and found:
            rec["claim"] = "confirmed in docs and in app"
        elif c and c["status"] == 200 and found:
            rec["claim"] = "confirmed in docs; unverified in app"
        elif c and c["status"] == 200:
            rec["claim"] = "docs page live but evidence not found: re-check"
            problems.append(f"{rec['id']}: evidence not found on {rec['doc_url']}")
        else:
            rec["claim"] = "unverified (link not checked)" if offline else "unverified (link failed)"
            if not offline:
                problems.append(f"{rec['id']}: link status {c and c['status']} {c and c['error']}")
        out.append(rec)

    screens = [{**s, "in_looks": [lk for lk, lay in layouts.items() if s["id"] in lay["screens"]]} for s in R.SCREENS]
    looks = [{"id": lk, "label": label, "present": lk in layouts,
              **({k: layouts[lk][k] for k in ("app_version", "platform", "plan", "captured")} if lk in layouts else {})}
             for lk, label in LOOKS]

    data = {
        "guide_version": GUIDE_VERSION, "generated": today,
        "app_version": TARGET_APP_VERSION, "app_version_confirmed": APP_VERSION_CONFIRMED,
        "looks": looks, "layouts": layouts, "screens": screens, "records": out,
        "sources": [{"url": c["url"], "title": c["title"], "status": c["status"]} for c in checks.values()],
    }
    v = GUIDE_VERSION
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", f"settings-data_v{v}.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    with open(os.path.join(ROOT, "data", f"link-check_v{v}.json"), "w", encoding="utf-8") as f:
        json.dump([{k: val for k, val in c.items() if k != "_text"} for c in checks.values()], f, indent=2)

    tpl = open(os.path.join(ROOT, "tools", "template.html"), encoding="utf-8").read()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = tpl.replace("/*__DATA__*/null", payload).replace("__GUIDE_VERSION__", v)
    with open(os.path.join(ROOT, f"claude-desktop-settings-guide_v{v}.html"), "w", encoding="utf-8") as f:
        f.write(page)

    ok = sum(1 for r in out if r["claim"].startswith("confirmed"))
    print(f"records: {len(out)}  confirmed in docs: {ok}  seen in app: {len(app_seen)}  doc URLs: {len(bases)}  "
          f"live: {sum(1 for c in checks.values() if c['status'] == 200)}  looks: {', '.join(layouts) or 'none'}")
    for p in problems:
        print("PROBLEM", p)
    return 1 if problems and not offline else 0


if __name__ == "__main__":
    sys.exit(main())
