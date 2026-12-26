"""Draws the SVG cards used in the profile README from live GitHub data.

Standard library only. Run locally with a token:
    GITHUB_TOKEN=$(gh auth token) python scripts/build_cards.py
"""
import json
import os
import urllib.request
from datetime import date
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "Harivishva")
OUT = Path(__file__).resolve().parent.parent / "assets"
# VisionPath is an earlier copy of VisionPath-AI, so counting both would double it.
SKIP_REPOS = {USER, "VisionPath"}

BG, PANEL, LINE = "#0c0a09", "#1a1613", "#3a3029"
TAN, CREAM, MUTED = "#c5a078", "#f5e6d3", "#c5b8ac"
SANS = "'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "Consolas,Menlo,'Liberation Mono',monospace"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.motion{display:none}}"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      nodes {
        name
        isEmpty
        languages(first: 20) { edges { size node { name } } }
      }
    }
  }
}
"""


def fetch():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "User-Agent": "profile-cards",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors"):
        raise SystemExit(f"GitHub API error: {body['errors']}")
    return body["data"]["user"]


def svg(width, height, label, body, style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{label}">'
        f"<title>{label}</title><style>{style}{STILL}</style>"
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="14" '
        f'fill="{BG}" stroke="{LINE}" stroke-width="2"/>{body}</svg>\n'
    )


def heading(text):
    return (
        f'<text x="28" y="42" font-family="{SANS}" font-size="19" '
        f'font-weight="600" fill="{TAN}">{text}</text>'
    )


def stats_card(days, total, repos, languages):
    active = sum(1 for d in days if d["contributionCount"])
    cells = [
        (total, "contributions, last year"),
        (active, "active days, last year"),
        (repos, "projects with code"),
        (len(languages), "languages used"),
    ]
    body = heading("GitHub at a glance")
    for i, (value, label) in enumerate(cells):
        x, y = 28 + (i % 2) * 212, 104 + (i // 2) * 82
        body += (
            f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="40" '
            f'font-weight="700" fill="{CREAM}">{value}</text>'
            f'<text x="{x}" y="{y + 24}" font-family="{SANS}" font-size="15" '
            f'fill="{MUTED}">{label}</text>'
        )
    return svg(440, 236, f"{total} contributions on {active} days in the last year", body)


def language_card(languages):
    whole = sum(languages.values()) or 1
    top = sorted(languages.items(), key=lambda kv: -kv[1])[:6]
    biggest = top[0][1] if top else 1
    body = heading("Languages in my repos")
    for i, (name, size) in enumerate(top):
        y, share = 74 + i * 26, 100 * size / whole
        width = max(3, 210 * size / biggest)
        body += (
            f'<text x="28" y="{y + 5}" font-family="{SANS}" font-size="15" fill="{CREAM}">{name}</text>'
            f'<rect x="130" y="{y - 5}" width="210" height="10" rx="5" fill="{PANEL}"/>'
            f'<rect class="b" x="130" y="{y - 5}" width="{width:.1f}" height="10" rx="5" fill="{TAN}"/>'
            f'<text x="412" y="{y + 5}" text-anchor="end" font-family="{MONO}" font-size="14" '
            f'fill="{MUTED}">{share:.1f}%</text>'
        )
    style = (
        ".b{transform-box:fill-box;transform-origin:left;animation:g 1.2s ease-out}"
        "@keyframes g{from{transform:scaleX(0)}}"
    )
    label = "Languages: " + ", ".join(f"{n} {100 * s / whole:.0f}%" for n, s in top)
    return svg(440, 236, label, body, style)


def shade(count):
    if count == 0:
        return PANEL
    return "#6b4f33" if count < 3 else "#96714a" if count < 5 else TAN if count < 9 else CREAM


def snake_card(weeks, total):
    """A snake walks the calendar column by column and eats the active days."""
    pitch, size, left, top = 17.9, 14, 28, 60
    columns = len(weeks)
    steps = columns * 7 + 12           # a few extra steps so the tail leaves the card
    loop, travel = 45.0, 0.92          # seconds per loop, share of it spent moving

    def when(step):
        return 100 * travel * step / steps

    route, step = [(0, -3, 0)], 3      # (step, column, row)
    cells, eaten = "", ""
    for c, week in enumerate(weeks):
        down = c % 2 == 0
        route.append((step, c, 0 if down else 6))
        route.append((step + 6, c, 6 if down else 0))
        for day in week["contributionDays"]:
            row, count = day["weekday"], day["contributionCount"]
            x, y = left + c * pitch, top + row * pitch
            name = ""
            if count:
                at = when(step + (row if down else 6 - row))
                name = f' class="c" style="animation-name:e{c}_{row}"'
                eaten += (
                    f"@keyframes e{c}_{row}{{0%,{at:.2f}%{{fill:{shade(count)}}}"
                    f"{at + 0.1:.2f}%,95%{{fill:{PANEL}}}100%{{fill:{shade(count)}}}}}"
                )
            cells += f'<rect{name} x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" rx="3" fill="{shade(count)}"/>'
        step += 7
    route.append((steps, columns + 8, route[-1][2]))

    frames = "".join(
        f"{when(s):.3f}%{{transform:translate({left + c * pitch:.1f}px,{top + r * pitch:.1f}px)}}"
        for s, c, r in route
    )
    end = route[-1]
    frames += f"100%{{transform:translate({left + end[1] * pitch}px,{top + end[2] * pitch}px)}}"
    lag = loop * travel / steps
    body = heading(f"{total} contributions in the last year") + cells
    snake = ""
    for i in reversed(range(6)):
        inset = 0 if i == 0 else 0.5 + i * 0.5
        side = size - 2 * inset
        eyes = f'<circle cx="4" cy="5" r="1.5" fill="{BG}"/><circle cx="9" cy="5" r="1.5" fill="{BG}"/>' if i == 0 else ""
        snake += (
            f'<g class="s" style="animation-delay:{i * lag:.3f}s">'
            f'<rect x="{inset}" y="{inset}" width="{side}" height="{side}" rx="4" '
            f'fill="{"#e2703a" if i == 0 else "#c9582a"}"/>{eyes}</g>'
        )
    body += f'<g class="motion">{snake}</g>'
    style = (
        f".c{{animation-duration:{loop}s;animation-iteration-count:infinite;animation-timing-function:linear}}"
        f".s{{transform:translate(-60px,0);animation:walk {loop}s linear infinite}}"
        f"@keyframes walk{{{frames}}}{eaten}"
    )
    return svg(1000, 210, f"Contribution calendar: {total} contributions in the last year", body, style)


def main():
    user = fetch()
    calendar = user["contributionsCollection"]["contributionCalendar"]
    weeks = calendar["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    repos = [r for r in user["repositories"]["nodes"] if r["name"] not in SKIP_REPOS and not r["isEmpty"]]
    languages = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            languages[name] = languages.get(name, 0) + edge["size"]
    # Config-file formats are not languages worth listing.
    for noise in ("Procfile", "Mako", "Dockerfile"):
        languages.pop(noise, None)

    total = calendar["totalContributions"]
    OUT.mkdir(exist_ok=True)
    cards = {
        "stats.svg": stats_card(days, total, sum(1 for r in repos if r["languages"]["edges"]), languages),
        "languages.svg": language_card(languages),
        "snake.svg": snake_card(weeks, total),
    }
    for name, content in cards.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
    print(date.today(), {n: len(c) for n, c in cards.items()}, languages, len(repos))


if __name__ == "__main__":
    main()
