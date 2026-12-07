import json
import math
import os
import random
import sys
import urllib.request

STEP, CELL, LEFT, TOP, PX = 13, 10, 30, 28, 3
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
THEMES = {
    "goblin.svg": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
    "goblin-dark.svg": ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
}
COLORS = {"G": "#a3c239", "E": "#ffe14d", "K": "#2b1d10", "W": "#ffffff", "B": "#8a5328", "S": "#c2925a"}
BODY = [
    "...GGGGG....",
    "G.GGGGGGG.G.",
    "GGGGGGGGGGG.",
    ".GGGEKGEKG..",
    "..GGGGGGGGG.",
    "..GGWKKKWG..",
    "...GGGGGG...",
    "..BBBBBBB...",
    ".GBBBBBBBGG.",
    "...BBBBB....",
]
LEGS = [
    ["...G...G....", "..KK...KK..."],
    ["....G.G.....", "....KKKK...."],
]
SACK = [
    "..SS..",
    "..KK..",
    ".SSSS.",
    "SSSSSS",
    "SSSSSS",
    ".SSSS.",
]
QUERY = "query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{weeks{contributionDays{weekday contributionLevel}}}}}}"


def fetch(login, token):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def sprite(rows, x=0, y=0):
    return "".join(
        f'<rect x="{x + c * PX}" y="{y + r * PX}" width="{PX}" height="{PX}" fill="{COLORS[ch]}"/>'
        for r, row in enumerate(rows)
        for c, ch in enumerate(row)
        if ch != "."
    )


def animate(tag, attribute, values, times, duration, extra=""):
    return (
        f'<{tag} attributeName="{attribute}" values="{";".join(values)}" '
        f'keyTimes="{";".join(f"{t:.4f}" for t in times)}" dur="{duration:.2f}s" repeatCount="indefinite" {extra}/>'
    )


def render(payload, palette):
    if "errors" in payload:
        raise SystemExit(payload["errors"])
    weeks = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    cells = [
        (w, day["weekday"], LEVELS.index(day["contributionLevel"]))
        for w, week in enumerate(weeks)
        for day in week["contributionDays"]
    ]
    empty = [c for c in cells if not c[2]]
    coins = random.Random(7).sample(empty, min(16, len(empty)))
    targets = sorted([c for c in cells if c[2]] + coins, key=lambda c: (c[0], c[1] if c[0] % 2 == 0 else -c[1]))
    width, height = LEFT * 2 + len(weeks) * STEP, TOP + 7 * STEP + 8

    def stand(x, y):
        return x - 33, y - 21

    middle = TOP + 3 * STEP
    path = [stand(-30, middle)]
    path += [stand(LEFT + w * STEP + CELL / 2, TOP + d * STEP + CELL / 2) for w, d, _ in targets]
    path.append(stand(width + 70, middle))

    walked = [0.0]
    for a, b in zip(path, path[1:]):
        walked.append(walked[-1] + math.dist(a, b))
    duration = min(40.0, max(10.0, walked[-1] / 60))
    times = [0.92 * distance / walked[-1] for distance in walked]
    grabbed = {(w, d): t for (w, d, _), t in zip(targets, times[1:-1])}

    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">']
    for w, d, level in cells:
        rect = f'<rect class="day" x="{LEFT + w * STEP}" y="{TOP + d * STEP}" width="{CELL}" height="{CELL}" rx="2" fill="{palette[level]}"'
        if level:
            fade = animate("animate", "fill", [palette[level], palette[0]], [0, grabbed[w, d]], duration, 'calcMode="discrete"')
            svg.append(f'{rect} data-stolen="1">{fade}</rect>')
        else:
            svg.append(f"{rect}/>")

    for w, d, _ in coins:
        vanish = animate("animate", "opacity", ["1", "0"], [0, grabbed[w, d]], duration, 'calcMode="discrete"')
        svg.append(
            f'<circle class="coin" cx="{LEFT + w * STEP + CELL / 2}" cy="{TOP + d * STEP + CELL / 2}" r="4" '
            f'fill="#f5c542" stroke="#9a6b00" stroke-width="1.5">{vanish}</circle>'
        )

    count = max(1, len(targets))
    sizes = [f"{0.6 + 1.2 * i / count:.3f}" for i in range(len(targets) + 1)]
    grow = animate("animateTransform", "transform", sizes, [0, *times[1:-1]], duration, 'type="scale" calcMode="discrete"')
    move = animate(
        "animateTransform",
        "transform",
        [f"{x:.1f},{y:.1f}" for x, y in [*path, path[-1]]],
        [*times, 1],
        duration,
        'type="translate"',
    )
    steps = "".join(
        f"<g>{sprite(legs, 0, len(BODY) * PX)}"
        f'{animate("animate", "visibility", values, [0, 0.5], 0.35, "calcMode=\"discrete\"")}</g>'
        for legs, values in zip(LEGS, (["visible", "hidden"], ["hidden", "visible"]))
    )
    svg.append(
        f'<g transform="translate(-60,0)">{move}'
        f'<g transform="translate(7,27)"><g>{grow}{sprite(SACK, -6 * PX, -6 * PX)}</g></g>'
        f"{sprite(BODY)}{steps}</g></svg>"
    )
    return "".join(svg)


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as file:
            payload = json.load(file)
    else:
        payload = fetch(os.environ["GITHUB_REPOSITORY_OWNER"], os.environ["GITHUB_TOKEN"])
    for name, palette in THEMES.items():
        svg = render(payload, palette)
        with open(name, "w", encoding="utf-8", newline="\n") as file:
            file.write(svg)


if __name__ == "__main__":
    main()
