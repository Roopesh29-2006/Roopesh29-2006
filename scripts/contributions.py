"""Draws the last 12 weeks of GitHub contributions as 3D blocks.

GitHub Actions runs this once a day (.github/workflows/contributions.yml).
It needs only Python: USER_LOGIN and GITHUB_TOKEN come from the workflow.
"""
import datetime as dt
import json
import os
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
GLYPHS = json.loads((ROOT / "scripts/glyphs.json").read_text())
WEEKS, W, H = 12, 880, 490
A, B = 30, 13.5            # half width and half height of one floor tile
X0, Y0 = 170, 338          # where the oldest Sunday stands
TALLEST = 150
LEVELS = [  # top, left and right side of a block, from quiet to busy days
    ("#22335C", "#1A294C", "#16233F"),
    ("#3F6FC4", "#2C519A", "#234280"),
    ("#5B9BFF", "#3D74CF", "#2F5DAB"),
    ("#8FC0FF", "#5E92DD", "#4877BC"),
    ("#FF8A5B", "#D9663A", "#B5502A"),
]


def fetch(login, token):
    query = """query($login:String!){user(login:$login){contributionsCollection{
      contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""
    body = json.dumps({"query": query, "variables": {"login": login}}).encode()
    request = urllib.request.Request(
        "https://api.github.com/graphql", body, {"Authorization": f"bearer {token}"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    if data.get("errors"):
        raise SystemExit(data["errors"])
    calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = {d["date"]: d["contributionCount"] for w in calendar["weeks"] for d in w["contributionDays"]}
    return days, calendar["totalContributions"]


def longest_streak(days):
    best = run = 0
    for date in sorted(days):
        run = run + 1 if days[date] else 0
        best = max(best, run)
    return best


class Text:
    """Writes text as outlines, so it looks the same on every device."""
    def __init__(self):
        self.used = {}

    def __call__(self, text, x, y, size, font="t", fill="#F3F6FB", anchor="start"):
        glyphs, k = GLYPHS[font], size / GLYPHS["upm"]
        width = sum(glyphs[c][0] for c in text) * k
        x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
        pen, out = 0, []
        for c in text:
            advance, path = glyphs[c]
            if path:
                key = f"{font}{ord(c)}"
                self.used[key] = path
                out.append(f'<use href="#{key}" x="{pen}"/>')
            pen += advance
        return f'<g fill="{fill}" transform="translate({x:.1f} {y}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>'


def draw(days, total):
    today = dt.date.fromisoformat(max(days))
    sunday = today - dt.timedelta(days=(today.weekday() + 1) % 7)
    start = sunday - dt.timedelta(weeks=WEEKS - 1)
    shown = [(start + dt.timedelta(days=i)) for i in range((today - start).days + 1)]
    counts = {d: days.get(d.isoformat(), 0) for d in shown}
    top = max(max(counts.values()), 1)
    busiest = max(shown, key=lambda d: counts[d])
    text, out = Text(), []

    def block(week, weekday, count):
        x, y = X0 + (week + weekday) * A, Y0 + (weekday - week) * B
        share = count / top
        level = 0 if not count else 4 if share > .6 else 3 if share > .33 else 2 if share > .14 else 1
        h = 4 if not count else 10 + share * TALLEST
        lid, left, right = LEVELS[level]
        w, slope = A - 2, B / A
        d = w * slope
        move = f' style="--h:{h:.1f}px;animation-delay:{week * .16 + weekday * .05 - 5.5:.2f}s"' if count else ""
        side, cap = (' class="s"' + move, ' class="c"' + move) if count else ("", "")
        return (f'<g transform="translate({x:.1f} {y:.1f})"><g transform="matrix(1 {slope} 0 1 {-w} 0)"><rect{side} y="{-h:.1f}" width="{w}" height="{h:.1f}" fill="{left}"/></g>'
                f'<g transform="matrix(1 {-slope} 0 1 0 {d:.2f})"><rect{side} y="{-h:.1f}" width="{w}" height="{h:.1f}" fill="{right}"/></g>'
                f'<path{cap} d="M0 {-h - d:.1f}L{w} {-h:.1f}L0 {-h + d:.1f}L{-w} {-h:.1f}Z" fill="{lid}"/></g>')

    # blocks at the back are drawn first
    for date in sorted(shown, key=lambda d: ((d - start).days % 7) - (d - start).days // 7):
        i = (date - start).days
        out.append(block(i // 7, i % 7, counts[date]))

    for week in range(WEEKS):   # month names along the front edge
        first = start + dt.timedelta(weeks=week)
        if week == 0 or first.month != (first - dt.timedelta(weeks=1)).month:
            if week == 0 and (first + dt.timedelta(weeks=1)).month != first.month:
                continue
            out.append(text(f"{first:%b}", X0 + (week + 6.9) * A + 2, Y0 + (7.4 - week) * B + 20, 20, "t", "#A9B6CC"))

    recent = sum(counts.values())
    out.append(text(f"{recent:,}", 38, 84, 66, "n"))
    out.append(text("contributions in", 42, 116, 23, "t", "#A9B6CC"))
    out.append(text(f"the last {WEEKS} weeks", 42, 143, 23, "t", "#A9B6CC"))
    for y, value, label in (
        (H - 100, f"{longest_streak(days)} days", "longest streak"),
        (H - 62, f"{counts[busiest]} on {busiest.day} {busiest:%b}", "busiest day"),
        (H - 24, f"{total:,}", "in the last year"),
    ):
        out.append(text(value, W - 166, y, 24, "b", "#FF8A5B" if label == "busiest day" else "#F3F6FB", "end"))
        out.append(text(label, W - 154, y, 20, "t", "#A9B6CC"))

    defs = "".join(f'<path id="{k}" d="{p}"/>' for k, p in text.used.items())
    css = ("@media (prefers-reduced-motion:no-preference){.s{animation:s 9s ease-in-out infinite}.c{animation:c 9s ease-in-out infinite}}"
           "@keyframes s{0%,62%,100%{transform:scaleY(1)}80%{transform:scaleY(.12)}}"
           "@keyframes c{0%,62%,100%{transform:translateY(0)}80%{transform:translateY(calc(var(--h)*.88))}}")
    title = f"{recent} contributions in the last {WEEKS} weeks, {total} in the last year"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">'
            f'<title>{title}</title><style>{css}</style><defs>{defs}</defs>'
            f'<rect width="{W}" height="{H}" rx="20" fill="#14213D"/>{"".join(out)}</svg>')


if __name__ == "__main__":
    svg = draw(*fetch(os.environ["USER_LOGIN"], os.environ["GITHUB_TOKEN"]))
    (ROOT / "assets/contributions.svg").write_text(svg)
