"""Draws assets/header.svg. Run by hand after changing the name or the lines."""
from pathlib import Path

NAME = "Hari Vishva"
LINES = [
    "Full-stack web apps",
    "AI tools that see and listen",
    "ESP32 devices that work offline",
    "Algorithms written from scratch",
]
BG, LINE, TAN, CREAM, MUTED = "#0c0a09", "#3a3029", "#c5a078", "#f5e6d3", "#c5b8ac"
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "Consolas,Menlo,'Liberation Mono',monospace"
CHAR, LOOP = 15.4, 4 * len(LINES)

NODES = [(690, 86, 9), (800, 60, 13), (912, 104, 9), (742, 180, 15), (862, 196, 19),
         (944, 240, 9), (700, 272, 9), (806, 292, 12)]
EDGES = [(0, 1), (1, 2), (0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (4, 5), (3, 6), (4, 7), (6, 7), (5, 7)]

style, typed, slot = "", "", 100 / len(LINES)
for i, text in enumerate(LINES):
    start, width = i * slot, len(text) * CHAR
    typed_at, stop = start + slot * 0.45, start + slot
    before = f"0%,{start - 0.01:.2f}%{{opacity:0}}" if i else ""
    after = f"{stop:.2f}%,100%{{opacity:0}}" if stop < 100 else ""
    style += (
        f"@keyframes v{i}{{{before}{start:.2f}%,{stop - 0.01:.2f}%{{opacity:1}}{after}}}"
        f"@keyframes t{i}{{0%,{start:.2f}%{{transform:translateX(0);animation-timing-function:steps({len(text)},end)}}"
        f"{typed_at:.2f}%,100%{{transform:translateX({width:.1f}px)}}}}"
    )
    typed += (
        f'<g opacity="{1 if i == 0 else 0}" style="animation:v{i} {LOOP}s linear infinite">'
        f'<text x="52" y="222" font-family="{MONO}" font-size="28" fill="{TAN}" '
        f'textLength="{width:.1f}" lengthAdjust="spacingAndGlyphs">{text}</text>'
        f'<g class="motion" style="animation:t{i} {LOOP}s infinite"><rect x="52" y="190" width="560" height="46" fill="{BG}"/>'
        f'<rect class="k" x="55" y="197" width="3" height="31" fill="{CREAM}"/></g></g>'
    )

graph = ""
for i, (a, b) in enumerate(EDGES):
    (x1, y1, _), (x2, y2, _) = NODES[a], NODES[b]
    d = f"M{x1} {y1}L{x2} {y2}"
    graph += f'<path d="{d}" stroke="{LINE}" stroke-width="2"/>'
    graph += (f'<path class="p motion" pathLength="100" d="{d}" stroke="{TAN}" stroke-width="3" '
              f'stroke-linecap="round" style="animation-delay:{(i * 1.7) % 6:.1f}s"/>')
for i, (x, y, r) in enumerate(NODES):
    graph += f'<circle class="n" cx="{x}" cy="{y}" r="{r}" fill="{BG}" stroke="{TAN}" stroke-width="3" style="animation-delay:{i * 0.5:.1f}s"/>'

style += (
    ".k{animation:k 1s steps(1) infinite}@keyframes k{50%{opacity:0}}"
    ".p{stroke-dasharray:12 200;stroke-dashoffset:13;animation:p 6s linear infinite both}"
    "@keyframes p{0%{stroke-dashoffset:13}30%,100%{stroke-dashoffset:-101}}"
    f".n{{animation:n 4s ease-in-out infinite}}@keyframes n{{50%{{fill:{TAN}}}}}"
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}.motion{display:none}}"
)
label = f"{NAME}, software engineering student at VIT Vellore"
svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 350" width="1000" height="350" role="img" aria-label="{label}">'
    f"<title>{label}</title><style>{style}</style>"
    f'<clipPath id="box"><rect x="50" y="185" width="560" height="56"/></clipPath>'
    f'<rect x="1" y="1" width="998" height="348" rx="18" fill="{BG}" stroke="{LINE}" stroke-width="2"/>'
    f'<g fill="none">{graph}</g>'
    f'<text x="48" y="144" font-family="{SANS}" font-size="84" font-weight="700" fill="{CREAM}">{NAME}</text>'
    f'<g clip-path="url(#box)">{typed}</g>'
    f'<text x="52" y="290" font-family="{SANS}" font-size="23" fill="{MUTED}">Software Engineering student, VIT Vellore</text></svg>\n'
)
(Path(__file__).resolve().parent.parent / "assets" / "header.svg").write_text(svg, encoding="utf-8", newline="\n")
