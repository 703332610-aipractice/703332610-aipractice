"""Render assets/stats.svg from the GitHub contribution calendar (stdlib only).

Only calendar data is used so the card stays accurate with the default
Actions GITHUB_TOKEN, which cannot see private/enterprise repositories.
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

LOGIN = os.environ.get("GH_LOGIN", "703332610-aipractice")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
OUT = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"

SANS = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, Consolas, monospace"
WEEKDAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date weekday } }
      }
    }
  }
}
"""


def fetch():
    if not TOKEN:
        sys.exit("GH_TOKEN or GITHUB_TOKEN is required")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if payload.get("errors"):
        sys.exit(f"GraphQL errors: {payload['errors']}")
    return payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def streaks(days):
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        longest = max(longest, run)
    current = 0
    for i, d in enumerate(reversed(days)):
        if d["contributionCount"]:
            current += 1
        elif i == 0:
            continue  # today may not be over yet
        else:
            break
    return current, longest


def compact(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def render(cal):
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    weekly = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]
    total = cal["totalContributions"]
    active = sum(1 for d in days if d["contributionCount"])
    best = max(days, key=lambda d: d["contributionCount"]) if days else {"contributionCount": 0}
    cur, longest = streaks(days)

    W, H = 1000, 340
    tiles = [
        ("CONTRIBUTIONS · 1Y", compact(total), "#22D3EE"),
        ("ACTIVE DAYS · 1Y", str(active), "#A78BFA"),
        ("AVG / ACTIVE DAY", f"{total / active:.1f}" if active else "0", "#F472B6"),
        ("CURRENT STREAK", f"{cur}d", "#34D399"),
        ("LONGEST STREAK", f"{longest}d", "#60A5FA"),
        ("BEST DAY", str(best["contributionCount"]), "#FBBF24"),
    ]
    tile_svg = []
    for i, (label, value, c) in enumerate(tiles):
        x, y = 30 + (i % 3) * 156, 70 + (i // 3) * 82
        tile_svg.append(
            f'<g transform="translate({x},{y})">'
            f'<rect width="148" height="72" rx="12" fill="#ffffff" fill-opacity=".03" stroke="{c}" stroke-opacity=".35"/>'
            f'<rect x="0" y="14" width="3" height="44" rx="1.5" fill="{c}"/>'
            f'<text x="16" y="28" class="lbl">{label}</text><text x="16" y="57" class="val" fill="{c}">{escape(value)}</text></g>'
        )

    by_day = [0] * 7
    for d in days:
        by_day[d["weekday"]] += d["contributionCount"]
    order = [1, 2, 3, 4, 5, 6, 0]
    peak_day = max(by_day) or 1
    bx, bw, gap, base, bh = 540, 44, 20, 204, 104
    bars = []
    for i, wd in enumerate(order):
        v = by_day[wd]
        h = max(bh * v / peak_day, 3)
        x = bx + i * (bw + gap)
        fill = "url(#hot)" if v == max(by_day) and v else "url(#bar)"
        bars.append(
            f'<rect x="{x}" y="{base - bh}" width="{bw}" height="{bh}" rx="8" fill="#ffffff" fill-opacity=".03"/>'
            f'<rect x="{x}" y="{base - h:.1f}" width="{bw}" height="{h:.1f}" rx="8" fill="{fill}"/>'
            f'<text x="{x + bw / 2}" y="{base - h - 7:.1f}" text-anchor="middle" class="pct">{compact(v)}</text>'
            f'<text x="{x + bw / 2}" y="{base + 18}" text-anchor="middle" class="wd">{WEEKDAYS[wd]}</text>'
        )

    sx, sy, sw, sh = 30, 262, 940, 56
    peak = max(weekly) or 1
    n = max(len(weekly) - 1, 1)
    pts = [(sx + sw * i / n, sy + sh - sh * v / peak) for i, v in enumerate(weekly)]
    line = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    area = line + f" L{sx + sw} {sy + sh} L{sx} {sy + sh}Z"
    lx, ly = pts[-1]
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="GitHub contribution telemetry for {LOGIN}">
<title>GitHub contribution telemetry for {LOGIN}</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1124"/><stop offset="1" stop-color="#110A22"/></linearGradient>
  <linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="#22D3EE"/><stop offset=".5" stop-color="#A78BFA"/><stop offset="1" stop-color="#F472B6"/></linearGradient>
  <linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A78BFA" stop-opacity=".35"/><stop offset="1" stop-color="#A78BFA" stop-opacity="0"/></linearGradient>
  <linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A78BFA"/><stop offset="1" stop-color="#22D3EE" stop-opacity=".55"/></linearGradient>
  <linearGradient id="hot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F472B6"/><stop offset="1" stop-color="#A78BFA" stop-opacity=".6"/></linearGradient>
</defs>
<style>
  .h{{font:700 15px {SANS};fill:#F8FAFC;letter-spacing:2px}}
  .sub{{font:400 12px {MONO};fill:#64748B}}
  .lbl{{font:600 10.5px {SANS};fill:#94A3B8;letter-spacing:1px}}
  .val{{font:800 25px {SANS}}}
  .wd{{font:600 12px {SANS};fill:#94A3B8}}
  .pct{{font:500 11px {MONO};fill:#CBD5E1}}
</style>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="17.5" fill="none" stroke="#ffffff" stroke-opacity=".08"/>
<circle cx="38" cy="38" r="5" fill="#34D399"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>
<text x="52" y="43" class="h">NEURAL TELEMETRY</text>
<text x="{W - 30}" y="43" text-anchor="end" class="sub">@{escape(LOGIN)} · refreshed {updated}</text>
{"".join(tile_svg)}
<text x="540" y="82" class="lbl">WEEKLY RHYTHM · CONTRIBUTIONS BY DAY</text>
{"".join(bars)}
<text x="{sx}" y="{sy - 12}" class="lbl">CONTRIBUTION SIGNAL · 52 WEEKS · PEAK {peak}/WK</text>
<line x1="{sx}" y1="{sy + sh}" x2="{sx + sw}" y2="{sy + sh}" stroke="#ffffff" stroke-opacity=".08"/>
<path d="{area}" fill="url(#ar)"/>
<path d="{line}" fill="none" stroke="url(#ln)" stroke-width="2.2" stroke-linejoin="round"/>
<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4" fill="#F472B6"/>
<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4" fill="none" stroke="#F472B6"><animate attributeName="r" values="4;12" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="1.8s" repeatCount="indefinite"/></circle>
</svg>'''


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(render(fetch()))
    print(f"wrote {OUT}")
