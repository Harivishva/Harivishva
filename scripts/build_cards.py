"""Draws the two GitHub activity cards in the profile README from live GitHub data.

The "Refresh activity cards" workflow runs this every week. Standard library only.
To run it by hand:
    GITHUB_TOKEN=$(gh auth token) python scripts/build_cards.py
"""
import json
import os
import urllib.request
from datetime import date
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "Harivishva")
OUT = Path(__file__).resolve().parent.parent / "assets"
# Second copies of a project that is already counted: VisionPath is an earlier copy of
# VisionPath-AI, and Portfolio-Neobrutalist is another version of Portfolio-Website.
SKIP_REPOS = {USER, "VisionPath", "Portfolio-Neobrutalist"}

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
        weeks { contributionDays { contributionCount } }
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
    }
    for name, content in cards.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
    print(date.today(), {n: len(c) for n, c in cards.items()}, languages, len(repos))


if __name__ == "__main__":
    main()
