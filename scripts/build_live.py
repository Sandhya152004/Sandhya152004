"""Draws the live panels from public GitHub data.

  python scripts/build_live.py OUT_DIR                  fetch with GITHUB_TOKEN, then draw
  python scripts/build_live.py OUT_DIR --data FILE      draw from a saved snapshot

Every value comes from the API. If a request fails or looks wrong, the script stops with an
error and writes nothing, so the last good panels stay online.
"""
import json
import math
import os
import sys
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from svgkit import CYAN, DIM, LAV, LINE, PANEL, PINK, Svg, fit, width

USER = "Sandhya152004"
FOCUS = "AI/ML engineering"  # the one hand-written value: edit it when the focus changes
SHOWN = {  # only these personal, public repositories may be named on the dashboard
    "sakshi-call-auditor",
    "LLM-Semantic_Cache", "task-agent-api", "CampusHire", "manufacturing-demand-forecasting", "Smart-MCQ-Solver-App",
    "Music-Genre-Classificattion", "customer-purchase-prediction", "opencv-yolo-object-detection", "Hospital-management-system",
}
ACTIVE_DAYS = 30             # "ACTIVE" means a public contribution within this many days


def call(path, body=None):
    req = urllib.request.Request(
        "https://api.github.com/" + path, data=json.dumps(body).encode() if body else None,
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json",
                 "User-Agent": "profile-lab"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch():
    repos = []
    for page in range(1, 11):
        batch = call(f"users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos += batch
        if len(batch) < 100:
            break
    repos = [r for r in repos if not r["private"]]
    own = sorted((r for r in repos if not r["fork"] and r["name"] in SHOWN), key=lambda r: r["pushed_at"], reverse=True)
    commits = []
    for r in own[:4]:
        for c in call(f"repos/{USER}/{r['name']}/commits?per_page=5"):
            commits.append({"repo": r["name"], "date": c["commit"]["author"]["date"], "message": c["commit"]["message"].split("\n")[0]})
    q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"
    res = call("graphql", {"query": q, "variables": {"u": USER}})
    if res.get("errors"):
        raise RuntimeError(res["errors"])
    cal = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {
        "read_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "public_repos": len(repos),
        "latest": {"repo": own[0]["name"], "date": own[0]["pushed_at"]},
        "commits": commits,
        "total": cal["totalContributions"],
        "days": {d["date"]: d["contributionCount"] for w in cal["weeks"] for d in w["contributionDays"]},
    }


def check(d):
    assert d["public_repos"] > 0 and len(d["days"]) >= 360, "incomplete data"
    assert sum(d["days"].values()) == d["total"], "calendar does not add up to its own total"
    assert d["commits"], "no commits returned"
    assert {c["repo"] for c in d["commits"]} | {d["latest"]["repo"]} <= SHOWN, "a repository outside SHOWN"


def nice(iso):
    t = date.fromisoformat(iso[:10])
    return f"{t.day} {t:%b %Y}"


def status(d):
    lit = [k for k, v in d["days"].items() if v]
    last = max(lit) if lit else None
    gap = (date.fromisoformat(d["read_at"][:10]) - date.fromisoformat(last)).days if last else 10**6
    return "ACTIVE" if gap <= ACTIVE_DAYS else "QUIET"


def recent(d, n=4):
    rows = [c for c in d["commits"] if not c["message"].startswith("Merge ")]
    return sorted(rows, key=lambda c: c["date"], reverse=True)[:n]


def dashboard(d, out):
    st = status(d)
    colour = CYAN if st == "ACTIVE" else LAV
    fields = [("System status", st), ("Focus", FOCUS), ("Latest push", f"{d['latest']['repo']}, {nice(d['latest']['date'])}"),
              ("Public repositories", str(d["public_repos"])), ("Contributions, last year", str(d["total"]))]
    log = recent(d)
    alt = "Currently in the lab. " + ". ".join(f"{a}: {b}" for a, b in fields) + ". Recent public commits: " + \
          "; ".join(f"{c['message']} ({c['repo']}, {nice(c['date'])})" for c in log) + f". Read from GitHub {nice(d['read_at'])}."
    stamp = f"Read from the GitHub API on {nice(d['read_at'])}, {d['read_at'][11:16]} UTC"

    s = Svg(840, 436, alt)
    s.text(32, 58, "Currently in the lab", "serif", 36)
    label = f"SYSTEM STATUS: {st}"
    sx = 808 - width(label, "mono", 13.5, 1) - 16
    s.dot(sx, 50, 9, colour, 'class="g" opacity=".3"')
    s.dot(sx, 50, 4, colour)
    s.text(808, 55, label, size=13.5, fill=colour, anchor="end", track=1)
    s.line(1, 92, 839, 92)
    for i, (k, v) in enumerate(fields[1:]):
        y = 128 + i * 66
        s.text(32, y, k, "sans", 13.5, LAV)
        big = v.isdigit()
        s.text(32, y + (29 if big else 24), fit(v, "serif" if big else "mono", 30 if big else 14, 300), "serif" if big else "mono", 30 if big else 14)
    s.line(360, 92, 360, 388)
    s.text(388, 128, "Recent public commits", "sans", 13.5, LAV)
    for i, c in enumerate(log):
        y = 160 + i * 58
        s.dot(392, y - 4, 3, CYAN if i == 0 else DIM)
        if i < len(log) - 1:
            s.line(392, y + 3, 392, y + 47, LINE)
        s.text(410, y, fit(c["message"], "mono", 14, 398), size=14)
        s.text(410, y + 21, f"{c['repo']}, {nice(c['date'])}", "sans", 13.5, LAV)
    s.raw(f'<path d="M1 388H839V422a14 14 0 0 1-14 13H15a14 14 0 0 1-14-13z" fill="{PANEL}"/>')
    s.line(1, 388, 839, 388)
    s.text(32, 417, stamp, size=12, fill=LAV)
    s.text(808, 417, f"Active: contributed in the last {ACTIVE_DAYS} days", size=12, fill=LAV, anchor="end")
    s.save(out / "dashboard.svg")

    m = Svg(400, 716, alt)
    m.text(22, 54, "Currently in the lab", "serif", 34)
    m.dot(28, 82, 8, colour, 'class="g" opacity=".3"')
    m.dot(28, 82, 4, colour)
    m.text(42, 87, f"SYSTEM STATUS: {st}", size=13.5, fill=colour, track=1)
    for i, (k, v) in enumerate(fields[1:3]):
        m.text(22, 124 + i * 54, k, "sans", 14.5, LAV)
        m.text(22, 146 + i * 54, fit(v, "mono", 15, 356), size=15)
    for i, (k, v) in enumerate(fields[3:]):
        m.text(22 + i * 176, 236, k, "sans", 14.5, LAV)
        m.text(22 + i * 176, 272, v, "serif", 34)
    m.line(1, 298, 399, 298)
    m.text(22, 328, "Recent public commits", "sans", 14.5, LAV)
    for i, c in enumerate(log):
        y = 360 + i * 74
        m.dot(26, y - 4, 3, CYAN if i == 0 else DIM)
        if i < len(log) - 1:
            m.line(26, y + 3, 26, y + 63, LINE)
        m.text(42, y, fit(c["message"], "sans", 15.5, 336), "sans", 15.5)
        m.text(42, y + 23, fit(c["repo"], "sans", 14.5, 210) + f", {nice(c['date'])}", "sans", 14.5, LAV)
    m.line(1, 656, 399, 656)
    m.text(22, 682, "Read from the GitHub API", "sans", 14, LAV)
    m.text(22, 702, f"{nice(d['read_at'])}, {d['read_at'][11:16]} UTC", "sans", 14, LAV)
    m.save(out / "dashboard-mobile.svg")


def constellation(d, out):
    days = sorted(d["days"])
    first = date.fromisoformat(days[0])
    start = first - timedelta(days=(first.weekday() + 1) % 7)  # back to Sunday
    lit = [k for k in days if d["days"][k]]
    peak = max(lit, key=lambda k: d["days"][k]) if lit else None
    alt = (f"Contribution constellation. {d['total']} contributions on {len(lit)} days in the last year. "
           + (f"Brightest day: {nice(peak)}, with {d['days'][peak]}. " if peak else "") + "Each star is one day.")
    weeks = (date.fromisoformat(days[-1]) - start).days // 7 + 1

    for name, w, h, x0, top, row in (("constellation", 840, 372, 44, 132, 27), ("constellation-mobile", 400, 430, 28, 158, 30)):
        big = w > 500
        s = Svg(w, h, alt)
        step = (w - 2 * x0) / (weeks - 1)

        def at(k):
            n = (date.fromisoformat(k) - start).days
            return x0 + n // 7 * step, top + n % 7 * row

        x = 32 if big else 22
        s.text(x, 58 if big else 54, "Contribution constellation", "serif", 36 if big else 30)
        line = f"{d['total']} contributions, {len(lit)} lit days. Each star is one day."
        s.text(x, 86 if big else 84, line, "sans", 14.5, LAV)
        dark = "".join("M{:.1f} {:.1f}h.01".format(*at(k)) for k in days if not d["days"][k])
        s.raw(f'<path d="{dark}" stroke="{LINE}" stroke-width="{2.4 if big else 1.8}" stroke-linecap="round"/>')
        seen, last_x = None, -99
        for k in days:
            if k[:7] != seen and int(k[8:]) <= 7:
                seen, mx = k[:7], at(k)[0]
                if mx - last_x > (30 if big else 50) and mx < w - 40:
                    s.text(mx, top + 6 * row + 32, f"{date.fromisoformat(k):%b}", size=12, fill=LAV)
                    last_x = mx
        if lit:
            d_path = "M" + "L".join("{:.1f} {:.1f}".format(*at(k)) for k in lit)
            s.raw(f'<path d="{d_path}" fill="none" stroke="{DIM}" stroke-width="1" stroke-linejoin="round"/>')
            s.pulse(d_path, CYAN)
        for k in lit:
            px, py = at(k)
            n = d["days"][k]
            r = min(2 + 1.5 * math.sqrt(n), 10) * (1 if big else .8)
            c = PINK if k == peak else CYAN
            s.dot(px, py, round(r + 5, 1), c, 'opacity=".13"')
            s.dot(px, py, round(r, 1), c)
        if peak:
            s.dot(x + 5, h - 25, 5, PINK)
            s.text(x + 18, h - 20, f"brightest: {nice(peak)}, {d['days'][peak]} contributions", size=12.5, fill=LAV)
        s.save(out / f"{name}.svg")


def main():
    out = Path(sys.argv[1])
    data = json.loads(Path(sys.argv[3]).read_text()) if sys.argv[2:3] == ["--data"] else fetch()
    check(data)
    out.mkdir(parents=True, exist_ok=True)
    dashboard(data, out)
    constellation(data, out)
    print("drawn:", data["public_repos"], "repos,", data["total"], "contributions,", status(data))


if __name__ == "__main__":
    main()
