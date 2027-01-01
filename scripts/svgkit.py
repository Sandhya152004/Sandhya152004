"""Tiny SVG toolkit. Standard library only.

GitHub shows README images as <img>, where web fonts do not load. Text is therefore drawn
from glyph outlines in glyphs.json, so it looks the same on every device.
"""
import json
from pathlib import Path
from xml.sax.saxutils import escape

GLYPHS = json.loads((Path(__file__).parent / "glyphs.json").read_text(encoding="utf-8"))

BG, PANEL, LINE, DIM = "#060A16", "#0B1124", "#1D2849", "#3A4A78"
TEXT, LAV, PINK, CYAN = "#EEECF6", "#ABA5CF", "#FF5CA0", "#6FD8E6"

MOTION = """
.p{stroke-dasharray:3 97;stroke-dashoffset:100;animation:p 7s linear infinite}
.b{animation:b 1.2s steps(1) infinite}
.g{animation:g 5s ease-in-out infinite}
@keyframes p{to{stroke-dashoffset:0}}
@keyframes b{50%{opacity:0}}
@keyframes g{50%{opacity:.35}}
@media (prefers-reduced-motion:reduce){.p{display:none}.b,.g{animation:none}}
"""


def clean(text, font):
    """Replace characters the glyph set does not have."""
    return "".join(c if c in GLYPHS[font] else "?" for c in text)


def width(text, font, size, track=0):
    return sum(GLYPHS[font][c][0] * size / 1000 + track for c in clean(text, font)) - track


def wrap(text, font, size, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and width(trial, font, size) > max_w:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def fit(text, font, size, max_w):
    """Cut text with an ellipsis so that it fits max_w."""
    text = clean(text, font)
    if width(text, font, size) <= max_w:
        return text
    while text and width(text + "…", font, size) > max_w:
        text = text[:-1]
    return text.rstrip() + "…"


class Svg:
    def __init__(self, w, h, label, radius=14, bg=BG):
        self.w, self.h, self.label = w, h, label
        self.parts, self.used = [], {}
        self.raw(f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{radius}" fill="{bg}" stroke="{LINE}"/>')

    def raw(self, s):
        self.parts.append(s)

    def text(self, x, y, s, font="mono", size=13, fill=TEXT, anchor="start", track=0):
        s = clean(s, font)
        w = width(s, font, size, track)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        if x < 0 or x + w > self.w + 0.5:
            raise ValueError(f"text leaves the canvas: {s!r} ({x:.0f}..{x+w:.0f} of {self.w})")
        k, pen, uses = size / 1000, 0, []
        for c in s:
            if c != " ":
                gid = self.used.setdefault((font, c), f"{font[1]}{ord(c):x}")
                uses.append(f'<use href="#{gid}" x="{pen:.0f}"/>')
            pen += GLYPHS[font][c][0] + track / k
        self.raw(f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.4f} {-k:.4f})">{"".join(uses)}</g>')
        return x + w

    def para(self, x, y, s, max_w, font="sans", size=14.5, fill=LAV, lead=21):
        lines = wrap(s, font, size, max_w)
        for i, line in enumerate(lines):
            self.text(x, y + i * lead, line, font, size, fill)
        return y + len(lines) * lead

    def line(self, x1, y1, x2, y2, stroke=LINE, w=1, extra=""):
        self.raw(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" fill="none" stroke="{stroke}" stroke-width="{w}" {extra}/>')

    def pulse(self, d, stroke=CYAN, delay=0.0):
        self.raw(f'<path class="p" d="{d}" pathLength="100" fill="none" stroke="{stroke}" stroke-width="1.8" stroke-linecap="round" style="animation-delay:{delay}s"/>')

    def dot(self, x, y, r, fill, extra=""):
        self.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" {extra}/>')

    def box(self, x, y, w, h, stroke=LINE, fill="none", r=5, dash=""):
        d = f'stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {d}/>')

    def render(self):
        defs = "".join(f'<path id="{i}" d="{GLYPHS[f][c][1]}"/>' for (f, c), i in self.used.items())
        t = escape(self.label)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-label="{escape(self.label, {chr(34): "&quot;"})}"><title>{t}</title>'
                f'<style>{MOTION}</style><defs>{defs}</defs>{"".join(self.parts)}</svg>\n')

    def save(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(self.render(), encoding="utf-8")
