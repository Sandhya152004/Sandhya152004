"""Draws the designed (non-live) panels into assets/. Run: python scripts/build_static.py"""
import json
import math
import random
from pathlib import Path

from svgkit import BG, CYAN, DIM, LAV, LINE, PANEL, PINK, TEXT, Svg, width

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

# ── Hero ────────────────────────────────────────────────────────────────────────────────
# Every node is a public project. Every line is a technology both projects use.
NODES = {  # id: (label, x, y, colour, label side), in a 400 x 330 field
    "agent": ("task agent", 205, 48, CYAN, "t"),
    "cache": ("semantic cache", 70, 84, CYAN, "t"),
    "hospital": ("hospital system", 318, 92, PINK, "b"),
    "campushire": ("campushire", 300, 20, PINK, "t"),
    "sakshi": ("sakshi", 148, 150, CYAN, "r"),
    "mcq": ("mcq solver", 52, 212, LAV, "b"),
    "music": ("music genre", 196, 238, LAV, "b"),
    "forecast": ("demand forecast", 318, 186, LAV, "t"),
    "purchase": ("purchase value", 312, 284, LAV, "b"),
    "yolo": ("object detection", 84, 298, LAV, "b"),
}
EDGES = [  # (a, b, shared technology)
    ("cache", "agent", "embeddings"), ("cache", "sakshi", "LLM APIs"), ("agent", "sakshi", "LLM APIs"),
    ("agent", "campushire", "Docker"), ("agent", "hospital", "SQLite"), ("campushire", "hospital", "Flask"),
    ("sakshi", "mcq", "Transformers"), ("sakshi", "music", "Transformers"), ("mcq", "music", "PyTorch"),
    ("yolo", "music", "NumPy"), ("yolo", "mcq", "NumPy"),
    ("forecast", "purchase", "XGBoost"), ("music", "purchase", "pandas"), ("music", "forecast", "scikit-learn"),
]


def network(s, ox, oy, k=1.0, label=11.5):
    at = {n: (ox + v[1] * k, oy + v[2] * k) for n, v in NODES.items()}
    for i, (a, b, _) in enumerate(EDGES):
        (x1, y1), (x2, y2) = at[a], at[b]
        bend = 14 * k * (1 if i % 2 or i == 0 else -1)
        L = math.hypot(x2 - x1, y2 - y1)
        cx, cy = (x1 + x2) / 2 - (y2 - y1) / L * bend, (y1 + y2) / 2 + (x2 - x1) / L * bend
        d = f"M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}"
        s.raw(f'<path d="{d}" fill="none" stroke="{DIM}" stroke-width="1"/>')
        s.pulse(d, PINK if i % 4 == 1 else CYAN, -round(i * 2.3 % 7, 1))
    for n, (text, _, _, colour, side) in NODES.items():
        x, y = at[n]
        degree = sum(n in e[:2] for e in EDGES)
        r = 3.2 + degree * 0.75
        s.dot(x, y, round(r + 6, 1), colour, 'opacity=".12"')
        s.dot(x, y, round(r, 1), BG, f'stroke="{colour}" stroke-width="1.5"')
        s.dot(x, y, 1.9, colour)
        if side == "r":
            s.text(x + r + 9, y + 4, text, size=label, fill=LAV)
        else:
            s.text(x, y - r - 9 if side == "t" else y + r + 17, text, size=label, fill=LAV, anchor="middle")


def dust(s, w, h, n, seed=4):
    rnd = random.Random(seed)
    for _ in range(n):
        s.dot(rnd.uniform(8, w - 8), rnd.uniform(8, h - 8), rnd.choice([0.5, 0.7, 1]), LAV, f'opacity="{rnd.uniform(.12, .45):.2f}"')


HERO_ALT = ("Sandhya Gupta. Software Engineer, AI/ML Engineer, Product Builder. Building intelligent systems that solve "
            "problems beyond the notebook. Behind the name, a network of ten personal projects joined by the technologies they share.")


def glow(s, cx, cy, r):
    s.raw(f'<defs><radialGradient id="gl" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="#1B2A5E" stop-opacity=".75"/>'
          f'<stop offset="1" stop-color="#1B2A5E" stop-opacity="0"/></radialGradient></defs>'
          f'<rect x="1" y="1" width="{s.w-2}" height="{s.h-2}" rx="13" fill="url(#gl)"/>')


def hero():
    s = Svg(840, 420, HERO_ALT)
    glow(s, 625, 190, 340)
    dust(s, 840, 420, 90)
    network(s, 424, 40)
    s.text(40, 122, "SANDHYA", "serif", 74, track=3)
    s.text(40, 196, "GUPTA", "serif", 74, track=3)
    s.text(42, 240, "Software Engineer", "mono", 14, CYAN)
    s.text(42, 262, "AI/ML Engineer", "mono", 14, CYAN)
    s.text(42, 284, "Product Builder", "mono", 14, CYAN)
    s.text(42, 326, "Building intelligent systems that solve", "serif", 19.5, TEXT)
    s.text(42, 351, "problems beyond the notebook.", "serif", 19.5, TEXT)
    s.line(1, 380, 839, 380)
    e = s.text(42, 405, "~/lab $ ls projects --by shared-tech", size=12, fill=LAV)
    s.raw(f'<rect class="b" x="{e+7:.0f}" y="395" width="7" height="13" fill="{PINK}"/>')
    x = 798
    for name, c in (("full stack", PINK), ("machine learning", LAV), ("LLM systems", CYAN)):
        s.text(x, 405, name, size=12, fill=LAV, anchor="end")
        x -= width(name, "mono", 12) + 10
        s.dot(x, 401, 3, c)
        x -= 16
    s.save(OUT / "hero.svg")

    m = Svg(400, 640, HERO_ALT)
    glow(m, 200, 420, 300)
    dust(m, 400, 640, 70)
    m.text(24, 78, "SANDHYA", "serif", 62, track=2)
    m.text(24, 142, "GUPTA", "serif", 62, track=2)
    for i, t in enumerate(("Software Engineer", "AI/ML Engineer", "Product Builder")):
        m.text(25, 178 + i * 22, t, size=15, fill=CYAN)
    m.text(25, 262, "Building intelligent systems that", "serif", 20)
    m.text(25, 288, "solve problems beyond the notebook.", "serif", 20)
    network(m, 14, 320, 0.93, 12.5)
    m.save(OUT / "hero-mobile.svg")


# ── Section plates ──────────────────────────────────────────────────────────────────────
PLATES = {
    "building": ("Currently building", "One in the open, two before their first public commit."),
    "featured": ("Featured projects", "Six systems, each with its evidence."),
}


def plates():
    for key, (title, sub) in PLATES.items():
        s = Svg(840, 92, f"{title}. {sub}")
        s.text(32, 58, title, "serif", 36)
        s.text(808, 55, sub, size=13, fill=LAV, anchor="end")
        s.save(OUT / f"{key}.svg")
        m = Svg(400, 104, f"{title}. {sub}")
        m.text(22, 50, title, "serif", 34)
        m.text(22, 80, sub, "sans", 14.5, LAV)
        m.save(OUT / f"{key}-mobile.svg")


# ── Project cards ───────────────────────────────────────────────────────────────────────
W, H, ART = 414, 346, 164


def card(key, title, desc, tech, status, colour, art, foot="", alt=""):
    s = Svg(W, H, alt or f"{title}. {desc} {status}. {tech}.")
    s.raw(f'<path d="M1 15a14 14 0 0 1 14-14H{W-15}a14 14 0 0 1 14 14V{ART}H1z" fill="{PANEL}"/>')
    art(s)
    s.line(1, ART, W - 1, ART)
    s.text(24, ART + 42, title, "serif", 27)
    y = s.para(24, ART + 70, desc, W - 48)
    assert y <= H - 58, (key, y)
    s.para(24, H - 52, tech, W - 48, "mono", 12, LAV, 17)
    assert width(tech, "mono", 12) <= W - 48, (key, width(tech, "mono", 12))
    s.dot(28, H - 24, 3.5, colour)
    s.text(40, H - 20, status, size=12.5, fill=colour)
    if foot:
        s.text(W - 24, H - 20, foot, size=12.5, fill=TEXT, anchor="end")
    s.save(OUT / "cards" / f"{key}.svg")


def chain(s, items, y=84, h=38):
    """Row of steps. Solid = built, dashed = planned."""
    n, gap = len(items), 14
    w = (W - 48 - gap * (n - 1)) / n
    for i, (lines, built) in enumerate(items):
        x = 24 + i * (w + gap)
        s.box(round(x, 1), y - h / 2, round(w, 1), h, CYAN if built else DIM, BG, 5, "" if built else "4 4")
        for j, t in enumerate(lines):
            s.text(x + w / 2, y + 4 + (j - (len(lines) - 1) / 2) * 14, t, size=11.5, fill=TEXT if built else LAV, anchor="middle")
        if i:
            s.line(x - gap, y, x, y, CYAN if built else DIM, 1, "" if built else 'stroke-dasharray="3 3"')


def art_sakshi(s):
    rnd = random.Random(11)
    for i in range(61):
        a = 4 + 17 * abs(math.sin(i * .33)) * rnd.uniform(.35, 1)
        x = 27 + i * 6
        s.line(x, 46 - a, x, 46 + a, PINK if 33 <= i <= 39 else DIM, 2, 'stroke-linecap="round"')
    chain(s, [(["speech", "to text"], 1), (["hours", "check"], 1), (["rule", "search"], 0), (["LLM", "check"], 0), (["report"], 0)], 104, 42)
    s.text(W / 2, 150, "solid: built    dashed: planned", size=11.5, fill=LAV, anchor="middle")


def art_dash(s):
    s.box(72, 26, 270, 114, DIM, BG, 7, "4 4")
    s.line(72, 48, 342, 48, DIM, 1, 'stroke-dasharray="4 4"')
    for i in range(3):
        s.dot(86 + i * 12, 37, 2.5, DIM)
    s.line(140, 48, 140, 140, DIM, 1, 'stroke-dasharray="4 4"')
    for i in range(4):
        s.line(86, 66 + i * 17, 126, 66 + i * 17, LAV if i == 0 else DIM, 2)
    for x, y, w, h in ((154, 60, 82, 30), (246, 60, 82, 30), (154, 100, 174, 28)):
        s.box(x, y, w, h, PINK if w == 174 else DIM, "none", 4, "3 3")


def art_home(s):
    # Isometric room, drawn as a dashed plan
    def iso(x, y, z):
        return 207 + (x - y) * .8, 91 + (x + y) * .42 - z * .78
    def poly(pts, c=DIM, fill="none"):
        d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in (iso(*p) for p in pts)) + "Z"
        s.raw(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-dasharray="4 4"/>')
    poly([(-50, -50, 0), (58, -50, 0), (58, 50, 0), (-50, 50, 0)], DIM, BG)
    poly([(-50, -50, 0), (58, -50, 0), (58, -50, 48), (-50, -50, 48)])
    poly([(-50, -50, 0), (-50, 50, 0), (-50, 50, 48), (-50, -50, 48)])
    poly([(0, -50, 16), (34, -50, 16), (34, -50, 38), (0, -50, 38)], LAV)
    for z in (0, 14):
        poly([(-34, -6, z), (4, -6, z), (4, 34, z), (-34, 34, z)], PINK)
    for x, y in ((-34, 34), (4, 34), (4, -6)):
        a, b = iso(x, y, 0), iso(x, y, 14)
        s.line(*a, *b, PINK)


def art_forecast(s):
    d = json.loads((Path(__file__).parent / "forecast_sample.json").read_text())
    top, base, x0, step = 42, 138, 27, 6.1
    k = (base - top) / max(d["actual"] + d["predicted"])
    for i, v in enumerate(d["actual"]):
        if v:
            s.line(x0 + i * step, base, x0 + i * step, base - v * k, DIM, 3.4)
    pts = [(x0 + i * step, base - v * k) for i, v in enumerate(d["predicted"])]
    path = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    s.raw(f'<path d="{path}" fill="none" stroke="{CYAN}" stroke-width="1.6" stroke-linejoin="round"/>')
    s.raw(f'<path d="M24 26h10" stroke="{DIM}" stroke-width="4"/><path d="M104 26h12" stroke="{CYAN}" stroke-width="2"/>')
    s.text(39, 30, "actual", size=12, fill=LAV)
    s.text(121, 30, "forecast", size=12, fill=LAV)
    s.text(W - 24, 30, "units a day, last 60 days", size=12, fill=LAV, anchor="end")
    s.line(24, base + .5, W - 24, base + .5)


def art_cache(s):
    rows = (("exact repeats", 10, "10 of 10 from cache", CYAN), ("paraphrases", 9, "9 of 10 from cache", CYAN), ("lookalikes", 0, "0 of 10, all rejected", PINK))
    for j, (name, hits, note, c) in enumerate(rows):
        y = 34 + j * 44
        s.text(24, y + 4, name, size=12, fill=TEXT)
        s.text(W - 24, y + 4, note, size=12, fill=LAV, anchor="end")
        for i in range(10):
            on = i < hits
            s.raw(f'<rect x="{24+i*36.9:.1f}" y="{y+12}" width="33" height="9" rx="2" fill="{c if on else BG}" stroke="{c if on else DIM}"/>')


def art_agent(s):
    s.box(24, 62, 62, 42, CYAN, BG)
    s.text(55, 87, "task", size=12, anchor="middle")
    s.dot(136, 83, 26, BG, f'stroke="{CYAN}"')
    s.text(136, 87, "agent", size=12, anchor="middle")
    s.line(86, 83, 110, 83, CYAN)
    s.box(190, 30, 200, 106, PINK, "none", 7)
    s.text(290, 50, "sandbox: 21 tools", size=12, fill=PINK, anchor="middle")
    for i in range(21):
        s.box(203 + (i % 7) * 26, 62 + (i // 7) * 22, 18, 14, DIM, BG, 3)
    s.raw(f'<path d="M156 66C172 54 176 54 190 62M190 104C176 112 170 110 156 100" fill="none" stroke="{CYAN}"/>')
    s.pulse("M156 66C172 54 176 54 190 62", CYAN)


def art_campus(s):
    for t, y in (("student", 36), ("company", 82), ("admin", 128)):
        s.box(24, y - 14, 84, 28, LAV, BG)
        s.text(66, y + 4, t, size=12, anchor="middle")
        s.raw(f'<path d="M108 {y}C130 {y} 128 82 148 82" fill="none" stroke="{DIM}"/>')
    s.box(148, 62, 96, 40, CYAN, BG)
    s.text(196, 79, "Vue.js", size=12, anchor="middle")
    s.text(196, 94, "Flask API", size=12, anchor="middle")
    for t, y in (("PostgreSQL", 52), ("Redis, Celery", 112)):
        s.raw(f'<path d="M244 82C264 82 258 {y} 278 {y}" fill="none" stroke="{DIM}"/>')
        s.box(278, y - 15, 112, 30, LAV, BG)
        s.text(334, y + 4, t, size=12, anchor="middle")


def art_mcq(s):
    s.text(24, 34, "final ensemble", size=12, fill=LAV)
    w = W - 48
    s.raw(f'<rect x="24" y="46" width="{w*.8-2:.1f}" height="34" rx="4" fill="{BG}" stroke="{CYAN}"/>')
    s.raw(f'<rect x="{24+w*.8+2:.1f}" y="46" width="{w*.2-2:.1f}" height="34" rx="4" fill="{BG}" stroke="{PINK}"/>')
    s.text(38, 68, "ELECTRA, fine-tuned", size=12.5)
    s.text(24 + w * .8 - 14, 68, "80%", size=12.5, fill=CYAN, anchor="end")
    s.text(24 + w * .9 + 1, 68, "20%", size=12.5, fill=PINK, anchor="middle")
    s.text(W - 24, 100, "own Transformer, from scratch", size=12, fill=PINK, anchor="end")
    for i, o in enumerate("ABCDE"):
        x = 24 + i * 34
        top = i < 3
        s.box(x, 116, 26, 26, CYAN if top else DIM, BG)
        s.text(x + 13, 133, str(i + 1), size=12, fill=TEXT if top else LAV, anchor="middle")
    s.text(W - 24, 133, "top three answers count", size=12, fill=LAV, anchor="end")


def art_music(s):
    s.box(24, 64, 68, 38, LAV, BG)
    s.text(58, 80, "log-mel", size=12, anchor="middle")
    s.text(58, 94, "audio", size=12, anchor="middle")
    for t, y in (("ResNet-50", 36), ("EfficientNet-B2", 83), ("Audio Transformer", 130)):
        s.raw(f'<path d="M92 83C108 83 102 {y} 118 {y}M252 {y}C268 {y} 262 83 278 83" fill="none" stroke="{DIM}"/>')
        s.box(118, y - 14, 134, 28, CYAN, BG)
        s.text(185, y + 4, t, size=12, anchor="middle")
    s.box(278, 64, 112, 38, PINK, BG)
    s.text(334, 80, "CatBoost", size=12, anchor="middle")
    s.text(334, 94, "10 genres", size=12, fill=LAV, anchor="middle")


def auditor_wide():
    """The one project in active development gets the full width on larger screens."""
    desc = "Sakshi, built to check loan-recovery calls against RBI guidelines and quote its evidence for every finding."
    s = Svg(840, 212, f"AI Call Auditor. {desc} Version 0 in development.")
    s.raw(f'<path d="M1 15a14 14 0 0 1 14-14H{W}V211H15a14 14 0 0 1-14-14z" fill="{PANEL}"/>')
    s.line(W, 1, W, 211)
    s.raw('<g transform="translate(0 22)">')
    art_sakshi(s)
    s.raw("</g>")
    s.text(W + 28, 56, "AI Call Auditor", "serif", 30)
    s.para(W + 28, 86, desc, 370)
    s.text(W + 28, 156, "Speech processing, RAG, LLMs, evaluation", size=12, fill=LAV)
    s.dot(W + 32, 184, 3.5, CYAN)
    s.text(W + 44, 188, "v0 in development", size=12.5, fill=CYAN)
    s.text(812, 188, "Open repository", size=12.5, anchor="end")
    s.save(OUT / "cards" / "call-auditor-wide.svg")


def cards():
    paper = "No public code yet"
    card("call-auditor", "AI Call Auditor", "Sakshi, built to check loan-recovery calls against RBI guidelines and quote its evidence.",
         "Speech processing, RAG, LLMs, evaluation", "v0 in development", CYAN, art_sakshi, "Open repository")
    auditor_wide()
    card("personal-dashboard", "Personal Dashboard", "A planned full-stack workspace that puts a working day in one place.",
         "Full stack, app architecture, productivity", paper, LAV, art_dash)
    card("home-designer", "AI Home Designer", "Planned design recommendations that understand the room, shown in 3D.",
         "AI, spatial intelligence, 3D visualization", paper, LAV, art_home)

    card("forecasting", "Spare-Part Forecasting", "Predicts bursty demand on synthetic factory data, then plans safety stock and reorder points.",
         "Python, XGBoost, scikit-learn, pandas", "38.75% lower MAE than naive", CYAN, art_forecast, "Open repository")
    card("semantic-cache", "LLM Semantic Cache", "Answers repeated questions without calling the model twice, and refuses lookalikes.",
         "Cloudflare Workers, KV, Vectorize", "0 false hits in 10 lookalikes", CYAN, art_cache, "Open repository")
    card("task-agent", "Task Agent API", "Takes a task in plain language, picks its own tools and returns a trace of every step.",
         "Python, FastAPI, function calling, Docker", "Tests run in CI", CYAN, art_agent, "Open repository")
    card("campushire", "CampusHire", "Runs campus placements end to end for students, companies and administrators.",
         "Vue.js, Flask, PostgreSQL, Redis, Celery", "Three role-based workspaces", CYAN, art_campus, "Open repository")
    card("mcq-solver", "Smart MCQ Solver", "Ranks answers to academic questions with a fine-tuned model and one built from scratch.",
         "PyTorch, ELECTRA, DeBERTa, Streamlit", "0.759 MAP@3, Kaggle rank 237", CYAN, art_mcq, "Open repository")
    card("music-genre", "Music Genre Classifier", "Names the genre of a messy audio mashup by combining three neural networks.",
         "PyTorch, torchvision, timm, CatBoost", "Trained on synthetic mashups", CYAN, art_music, "Open repository")


# ── Engineering lab ─────────────────────────────────────────────────────────────────────
TRACKS = [
    ("LLM evaluation", "Which checks catch a wrong answer?"),
    ("RAG retrieval", "Which chunks deserve the context window?"),
    ("Vector databases", "What does recall cost in milliseconds?"),
    ("Inference cost", "When is the smaller model good enough?"),
    ("Prompt engineering", "Does the change survive a fixed test set?"),
    ("Speech to text", "What breaks on code-mixed speech?"),
    ("API latency", "Where do the slow requests spend time?"),
    ("AI reliability", "When should a system refuse to answer?"),
]
STEPS = ["Objective", "Hypothesis", "Methodology", "Implementation", "Results", "Conclusions"]


def lab():
    sub = "Questions first. Results appear only after they are measured."
    alt = "Engineering lab. " + sub + " Open tracks: " + " ".join(f"{a}: {b}" for a, b in TRACKS) + " Every experiment records: " + ", ".join(STEPS) + "."
    s = Svg(840, 470, alt)
    s.text(32, 58, "Engineering lab", "serif", 36)
    s.text(32, 86, sub, "sans", 14.5, LAV)
    for i, (name, q) in enumerate(TRACKS):
        x, y = 32 + (i % 2) * 400, 112 + (i // 2) * 62
        s.line(x, y, x + 376, y)
        s.dot(x + 7, y + 25, 5, "none", f'stroke="{PINK}" stroke-width="1.5"')
        s.text(x + 26, y + 30, name, size=14)
        s.text(x + 26, y + 50, q, "sans", 13.5, LAV)
    s.raw(f'<path d="M1 378H839V456a14 14 0 0 1-14 13H15a14 14 0 0 1-14-13z" fill="{PANEL}"/>')
    s.line(1, 378, 839, 378)
    s.text(32, 408, "Every experiment follows the same record", "sans", 13.5, LAV)
    x = 32
    for i, t in enumerate(STEPS):
        e = s.text(x, 440, t, size=13, fill=CYAN)
        if i < 5:
            s.line(e + 8, 436, e + 28, 436, DIM)
        x = e + 36
    s.save(OUT / "lab.svg")

    m = Svg(400, 760, alt)
    m.text(22, 54, "Engineering lab", "serif", 34)
    m.para(22, 82, sub, 356)
    for i, (name, q) in enumerate(TRACKS):
        y = 122 + i * 62
        m.line(22, y, 378, y)
        m.dot(29, y + 25, 5, "none", f'stroke="{PINK}" stroke-width="1.5"')
        m.text(48, y + 30, name, size=15)
        m.text(48, y + 50, q, "sans", 14.5, LAV)
    m.raw(f'<path d="M1 630H399V746a14 14 0 0 1-14 13H15a14 14 0 0 1-14-13z" fill="{PANEL}"/>')
    m.line(1, 630, 399, 630)
    m.text(22, 660, "Every experiment follows the same record", "sans", 14.5, LAV)
    for i, t in enumerate(STEPS):
        m.text(22 + (i % 2) * 180, 690 + (i // 2) * 24, t, size=14, fill=CYAN)
    m.save(OUT / "lab-mobile.svg")


# ── Philosophy ──────────────────────────────────────────────────────────────────────────
CREED = [("Build", "before overengineering."), ("Measure", "before making assumptions."), ("Design systems,", "not just features."),
         ("Test AI", "instead of blindly trusting it."), ("Treat privacy and reliability", "as engineering requirements.")]


def creed():
    alt = "Engineering philosophy. " + " ".join(f"{a} {b}" for a, b in CREED)
    s = Svg(840, 330, alt)
    for i, (a, b) in enumerate(CREED):
        y = 66 + i * 54
        e = s.text(48, y, a, "serif", 30)
        s.text(e + 9, y, b, "serif", 30, LAV)
    s.raw(f'<path d="M24 40V290" stroke="{PINK}" stroke-width="1.5"/>')
    s.save(OUT / "philosophy.svg")
    m = Svg(400, 400, alt)
    for i, (a, b) in enumerate(CREED):
        y = 52 + i * 74
        m.text(40, y, a, "serif", 25)
        m.text(40, y + 29, b, "serif", 25, LAV)
    m.raw(f'<path d="M20 32V378" stroke="{PINK}" stroke-width="1.5"/>')
    m.save(OUT / "philosophy-mobile.svg")


# ── Ask ─────────────────────────────────────────────────────────────────────────────────
ASKS = ["Explain the architecture of the AI Call Auditor.", "Why did you choose a particular model?",
        "How do you evaluate LLM performance?", "What engineering challenges did you encounter?"]


def ask():
    sub = "A retrieval-augmented assistant answers from my project documentation and links its sources."
    alt = "Ask my engineering lab. " + sub + " It runs on my portfolio site. Example questions: " + " ".join(ASKS)
    for name, w, h in (("ask", 840, 300), ("ask-mobile", 400, 426)):
        s = Svg(w, h, alt)
        big = w > 500
        x = 32 if big else 22
        s.text(x, 58 if big else 54, "Ask my engineering lab", "serif", 36 if big else 32)
        y = s.para(x, 86, sub, w - 2 * x)
        y += 4 if big else 8
        for i, q in enumerate(ASKS):
            if big:
                bx, by, bw = x + (i % 2) * 394, y + (i // 2) * 52, 382
            else:
                bx, by, bw = x, y + i * 50, w - 2 * x
            s.box(bx, by, bw, 40, LINE, PANEL, 8)
            s.text(bx + 15, by + 25, q, "sans", 14.5 if big else 14.2, TEXT)
        y = by + 60
        s.box(x, y, w - 2 * x, 50, PINK, BG, 8)
        e = s.text(x + 16, y + 31, "Ask a question", size=15)
        s.raw(f'<rect class="b" x="{e+7:.0f}" y="{y+18}" width="8" height="16" fill="{PINK}"/>')
        s.text(w - x - 16, y + 31, "Opens my portfolio" if big else "On my portfolio", size=13, fill=PINK, anchor="end")
        assert y + 50 < h - 10, (name, y)
        s.save(OUT / f"{name}.svg")


if __name__ == "__main__":
    for f in (hero, plates, cards, lab, creed, ask):
        f()
    files = sorted(OUT.rglob("*.svg"))
    print(f"{len(files)} files, {sum(f.stat().st_size for f in files)/1024:.0f} KB")
