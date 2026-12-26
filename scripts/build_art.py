"""Draws the header and the project cards in assets/. Standard library only.

    python scripts/build_art.py

Every drawing shows something the project really does; see the comment above each one.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
BG, PANEL, LINE = "#0c0a09", "#1a1613", "#3a3029"
TAN, CREAM, MUTED, ALERT = "#c5a078", "#f5e6d3", "#c5b8ac", "#e2703a"
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "Consolas,Menlo,'Liberation Mono',monospace"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.motion{display:none}}"


def svg(width, height, label, body, style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="{label}"><title>{label}</title><style>{style}{STILL}</style>'
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" fill="{BG}" stroke="{LINE}" stroke-width="2"/>'
        f"{body}</svg>\n"
    )


def text(x, y, value, size=22, fill=CREAM, font=SANS, anchor="start", weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{extra}>{value}</text>')


def line(x1, y1, x2, y2, stroke=LINE, width=2, extra=""):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{stroke}" stroke-width="{width}" fill="none"{extra}/>'


def circle(x, y, r, stroke=TAN, fill=BG, width=3, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


# --- Header: a route through a network loses a node and is replaced by another route. ------------
def header():
    lines = ["failure simulators", "offline sensor networks", "local-first Android apps", "rules that show their evidence"]
    char, loop, slot = 13.2, 4 * len(lines), 100 / len(lines)
    style, typed = "", ""
    for i, value in enumerate(lines):
        start, width = i * slot, len(value) * char
        done, stop = start + slot * 0.4, start + slot
        before = f"0%,{start - 0.01:.2f}%{{opacity:0}}" if i else ""
        after = f"{stop:.2f}%,100%{{opacity:0}}" if stop < 100 else ""
        style += (
            f"@keyframes v{i}{{{before}{start:.2f}%,{stop - 0.01:.2f}%{{opacity:1}}{after}}}"
            f"@keyframes t{i}{{0%,{start:.2f}%{{transform:translateX(0);animation-timing-function:steps({len(value)},end)}}"
            f"{done:.2f}%,100%{{transform:translateX({width:.1f}px)}}}}"
        )
        typed += (
            f'<g opacity="{0 if i else 1}" style="animation:v{i} {loop}s linear infinite">'
            + text(52, 305, value, 24, TAN, MONO, extra=f' textLength="{width:.1f}" lengthAdjust="spacingAndGlyphs"')
            + f'<g class="motion" style="animation:t{i} {loop}s infinite"><rect x="52" y="278" width="520" height="40" fill="{BG}"/>'
              f'<rect class="k" x="55" y="284" width="3" height="27" fill="{CREAM}"/></g></g>'
        )
    # start, upper route (fails), lower route (takes over), end
    a, up, lo1, lo2, z = (700, 180), (815, 92), (780, 268), (880, 262), (940, 160)
    extra = [(728, 74), (918, 62), (690, 292), (950, 300)]
    graph = "".join(line(*p, *q) for p, q in [
        (a, up), (up, z), (a, lo1), (lo1, lo2), (lo2, z), (extra[0], a), (extra[0], up), (extra[1], up),
        (extra[1], z), (extra[2], a), (extra[2], lo1), (extra[3], lo2), (extra[3], z), (up, lo1)])
    first = f"M{a[0]} {a[1]}L{up[0]} {up[1]}L{z[0]} {z[1]}"
    second = f"M{a[0]} {a[1]}L{lo1[0]} {lo1[1]}L{lo2[0]} {lo2[1]}L{z[0]} {z[1]}"
    # Without animation the drawing shows the end state: node down, second route in use.
    graph += f'<path class="r1" d="{first}" stroke="{TAN}" stroke-width="4" fill="none" opacity="0"/>'
    graph += f'<path class="r2" d="{second}" stroke="{TAN}" stroke-width="4" fill="none"/>'
    graph += f'<path class="r2 flow motion" pathLength="100" d="{second}" stroke="{CREAM}" stroke-width="4" fill="none"/>'
    graph += f'<path class="r1 flow motion" pathLength="100" d="{first}" stroke="{CREAM}" stroke-width="4" fill="none" opacity="0"/>'
    graph += "".join(circle(x, y, 8, LINE) for x, y in extra)
    graph += circle(*lo1, 12) + circle(*lo2, 12)
    graph += circle(*up, 15, ALERT, extra=' class="x"')
    graph += f'<path class="xm" d="M{up[0] - 6} {up[1] - 6}l12 12m0 -12l-12 12" stroke="{ALERT}" stroke-width="3" stroke-linecap="round"/>'
    graph += circle(*a, 16, CREAM) + circle(*z, 16, CREAM)
    style += (
        ".k{animation:k 1s steps(1) infinite}@keyframes k{50%{opacity:0}}"
        ".r1{animation:r1 12s infinite}@keyframes r1{0%,38%{opacity:1}42%,96%{opacity:0}100%{opacity:1}}"
        ".r2{animation:r2 12s infinite}@keyframes r2{0%,46%{opacity:0}52%,94%{opacity:1}98%,100%{opacity:0}}"
        f".x{{animation:x 12s infinite}}@keyframes x{{0%,38%{{stroke:{TAN}}}42%,96%{{stroke:{ALERT}}}100%{{stroke:{TAN}}}}}"
        ".xm{animation:xm 12s infinite}@keyframes xm{0%,38%{opacity:0}42%,96%{opacity:1}100%{opacity:0}}"
        ".flow{stroke-dasharray:5 28;stroke-linecap:round}"
        ".r1.flow{animation:r1 12s infinite,f 2.4s linear infinite}.r2.flow{animation:r2 12s infinite,f 2.4s linear infinite}"
        "@keyframes f{to{stroke-dashoffset:-33}}"
    )
    body = (graph + text(48, 118, "Hari Vishva", 74, CREAM, weight=700)
            + text(52, 186, "I build software that keeps", 34, CREAM) + text(52, 230, "working when things go wrong.", 34, CREAM)
            + f'<clipPath id="typing"><rect x="50" y="276" width="570" height="44"/></clipPath><g clip-path="url(#typing)">{typed}</g>')
    return svg(1000, 350, "Hari Vishva. I build software that keeps working when things go wrong.", body, style)


PULSE = "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}.pulse{animation:pulse 2.4s ease-in-out infinite}"
DASH = "@keyframes d{to{stroke-dashoffset:-32}}.dash{stroke-dasharray:8 8;animation:d 1.6s linear infinite}"


# --- DependenSee: sample project A, scenario "bytes fails". The failure climbs three hops. --------
def dependensee():
    chain = [(80, 140, "app"), (235, 140, "express"), (400, 76, "body-parser"), (555, 140, "bytes")]
    dim = [(235, 60), (235, 220), (400, 150), (400, 224), (555, 60), (555, 226)]
    links = [((80, 140), dim[0]), ((80, 140), dim[1]), ((235, 140), dim[2]), (dim[1], dim[3]), (dim[2], dim[4]),
             (dim[3], dim[5]), (dim[0], (400, 76)), ((235, 140), dim[3]), ((400, 76), dim[4])]
    body = "".join(line(*p, *q) for p, q in links) + "".join(circle(x, y, 9, LINE) for x, y in dim)
    for (x1, y1, _), (x2, y2, _) in zip(chain[1:], chain):
        body += line(x1, y1, x2, y2, ALERT, 3, ' class="dash"')
    for x, y, name in chain:
        failed = name == "bytes"
        body += circle(x, y, 17, ALERT if failed else TAN, ALERT if failed else BG, extra=' class="pulse"' if failed else "")
        body += text(x, y - 32 if name == "body-parser" else y + 44, name, 21, CREAM, MONO, "middle")
    return svg(640, 290, "DependenSee: when the package bytes fails, body-parser, express and the app are affected", body, DASH + PULSE)


# --- VisionPath-AI: camera and microphone in, a rule quotes the words that fired it. --------------
def visionpath():
    body = ""
    cx, cy = 112, 112
    ring = [(cx + 48 * math.cos(t * math.pi / 8), cy + 64 * math.sin(t * math.pi / 8)) for t in range(16)]
    body += '<path d="M' + "L".join(f"{x:.0f} {y:.0f}" for x, y in ring) + f'Z" stroke="{LINE}" stroke-width="2" fill="none"/>'
    marks = ring + [(cx - 20, cy - 16), (cx + 20, cy - 16), (cx - 30, cy - 14), (cx + 30, cy - 14), (cx, cy + 6),
                    (cx - 16, cy + 30), (cx, cy + 34), (cx + 16, cy + 30), (cx - 22, cy - 32), (cx + 22, cy - 32)]
    body += "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.5" fill="{TAN}"/>' for x, y in marks)
    for i in range(17):
        h = 6 + 26 * abs(math.sin(i * 0.9) * math.cos(i * 0.35))
        body += f'<rect x="{42 + i * 8.6:.1f}" y="{228 - h:.1f}" width="4" height="{2 * h:.1f}" rx="2" fill="{TAN}"/>'
    body += line(196, 145, 244, 145, TAN, 3, ' class="dash"')
    body += f'<rect x="256" y="44" width="352" height="202" rx="10" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>'
    body += f'<rect x="256" y="44" width="6" height="202" rx="3" fill="{ALERT}"/>'
    body += text(282, 84, "R-NEURO-SUDDEN", 24, ALERT, MONO, weight=700)
    body += text(282, 126, "“I suddenly have", 24) + text(282, 158, "trouble speaking”", 24)
    body += line(282, 182, 584, 182) + text(282, 220, "Waiting for staff review", 21, MUTED)
    return svg(640, 290, "VisionPath-AI: camera and microphone input reach a safety rule that quotes its evidence and waits for staff review", body, DASH)


# --- ResiliMesh: node A at the river, B on the hillside relaying, C hosting the dashboard. --------
def resilimesh():
    body = f'<path d="M0 232C60 232 90 232 150 230C220 226 250 150 320 146C392 150 420 226 490 230L640 230" stroke="{LINE}" stroke-width="3" fill="none"/>'
    for i in range(3):
        body += f'<path d="M{34 + i * 36} 250q9 -9 18 0t18 0" stroke="{TAN}" stroke-width="2.5" fill="none"/>'
    nodes = [(98, 176, "A", "River", "middle"), (320, 92, "B", "Hillside relay", "middle"), (542, 176, "C", "Rescue team", "middle")]
    body += line(124, 164, 294, 102, TAN, 3, ' class="dash"') + line(346, 102, 516, 164, TAN, 3, ' class="dash"')
    body += text(192, 112, "LoRa", 20, MUTED, MONO, "middle") + text(448, 112, "LoRa", 20, MUTED, MONO, "middle")
    for x, y, letter, place, anchor in nodes:
        body += circle(x, y, 26) + text(x, y + 9, letter, 26, CREAM, SANS, "middle", 700)
        body += text(x, 46 if letter == "B" else y - 42, place, 21, CREAM, SANS, anchor)
    body += text(542, 264, "no internet needed", 20, MUTED, SANS, "middle")
    return svg(640, 290, "ResiliMesh: node A at the river sends over LoRa to node B on the hillside, which relays to node C at the rescue team", body, DASH)


# --- Silent SOS: the firmware ignores spikes that do not stay above the threshold. ----------------
def silent_sos():
    base, limit = 206, 128
    def tap(x):
        return f"L{x} {base}L{x + 6} 84C{x + 18} 66 {x + 30} 92 {x + 38} 118C{x + 46} 160 {x + 54} {base} {x + 62} {base}"
    wave = f"M34 {base}L78 {base}L81 70L84 {base}L132 {base}L135 92L138 {base}" + tap(228) + tap(350) + tap(472) + f"L606 {base}"
    body = line(34, limit, 606, limit, LINE, 2, ' stroke-dasharray="6 7"')
    body += text(606, 118, "threshold", 18, MUTED, SANS, "end")
    body += f'<path d="{wave}" stroke="{TAN}" stroke-width="3.5" fill="none" stroke-linejoin="round"/>'
    body += text(108, 246, "noise", 22, MUTED, SANS, "middle")
    for i, x in enumerate((256, 378, 500)):
        body += circle(x, 239, 15, ALERT if i == 2 else TAN, BG, 2.5) + text(x, 246, i + 1, 20, CREAM, SANS, "middle", 700)
    body += text(34, 48, "Three real taps arm the alert", 22)
    return svg(640, 290, "Silent SOS Device: short noise spikes are ignored, three real taps arm the alert", body)


# --- NexGrade: VIT grade points; the ring is grade S and A with 4 credits each, as the app computes it. ---
def nexgrade():
    gpa, r = (10 * 4 + 9 * 4) / 8, 74
    whole = 2 * math.pi * r
    body = f'<circle cx="136" cy="144" r="{r}" fill="none" stroke="{PANEL}" stroke-width="15"/>'
    body += (f'<circle cx="136" cy="144" r="{r}" fill="none" stroke="{TAN}" stroke-width="15" stroke-linecap="round" '
             f'stroke-dasharray="{whole * gpa / 10:.1f} {whole:.1f}" transform="rotate(-90 136 144)"/>')
    body += text(136, 157, f"{gpa:.2f}", 38, CREAM, SANS, "middle", 700)
    for row, (course, pick) in enumerate([("Calculus", 0), ("Physics", 1)]):
        y = 54 + row * 96
        body += text(258, y + 14, course, 22) + text(608, y + 14, "4 credits", 19, MUTED, SANS, "end")
        for i, grade in enumerate("SABCDEFN"):
            x, on = 258 + i * 44.4, i == pick
            body += f'<rect x="{x:.1f}" y="{y + 28}" width="38" height="38" rx="8" fill="{TAN if on else PANEL}"/>'
            body += text(f"{x + 19:.1f}", y + 54, grade, 20, BG if on else MUTED, SANS, "middle", 700)
    return svg(640, 290, f"NexGrade: grades S and A with four credits each give a GPA of {gpa:.2f}", body)


# --- BiLi-Fair: hood section from the CAD model, four LED wavelengths and the spectral sensor. ----
def bilifair():
    body = f'<path d="M214 226L262 72L378 72L426 226" stroke="{TAN}" stroke-width="4" fill="none" stroke-linejoin="round"/>'
    body += f'<rect x="204" y="226" width="232" height="11" rx="5" fill="{LINE}"/>'
    body += f'<rect x="292" y="46" width="56" height="26" rx="4" fill="{PANEL}" stroke="{CREAM}" stroke-width="2.5"/>'
    body += f'<path d="M60 262C180 246 460 246 580 262" stroke="{MUTED}" stroke-width="3" fill="none"/>'
    leds = [(270, 104, "450 nm", 176, 88, "end", "#6fa8ff"), (258, 146, "550 nm", 164, 140, "end", "#7fcf8a"),
            (370, 104, "650 nm", 464, 88, "start", "#ff7a66"), (382, 146, "880 nm", 476, 140, "start", None)]
    for x, y, label, lx, ly, anchor, hue in leds:
        body += line(x, y, 320, 244, hue or MUTED, 2, ' opacity=".55"' + ("" if hue else ' stroke-dasharray="5 6"'))
        body += circle(x, y, 9, hue or MUTED, hue or BG, 2.5) + text(lx, ly + 6, label, 21, CREAM, MONO, anchor)
        body += line(lx + (8 if anchor == "end" else -8), ly, x + (-13 if anchor == "end" else 13), y, LINE, 2)
    body += line(320, 72, 320, 236, CREAM, 2, ' stroke-dasharray="3 7"')
    body += text(320, 32, "spectral sensor", 20, MUTED, SANS, "middle")
    return svg(640, 290, "BiLi-Fair: section of the hood with 450, 550, 650 and 880 nanometre LEDs and a spectral sensor", body)


if __name__ == "__main__":
    drawings = {"header": header, "card-dependensee": dependensee, "card-visionpath": visionpath, "card-resilimesh": resilimesh,
                "card-silent-sos": silent_sos, "card-nexgrade": nexgrade, "card-bili-fair": bilifair}
    for name, draw in drawings.items():
        content = draw()
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8", newline="\n")
        print(f"{name}.svg {len(content)} bytes")
