"""Draw a random walk on an Ammann–Beenker tiling using only the standard library.

Run  python3 walk.py  to regenerate the light and dark banners.
Try  python3 walk.py --seed 1245 --steps 52 --output sample  for a second trajectory.

This is an illustration of a simple walk with uniform neighbor selection.
The seed was chosen for the composition. No research data are used.
"""
import argparse
import math
import random
from collections import deque
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"
WIDTH, HEIGHT = 1440, 408
SCALE = 48
CENTER = (1124, 204)
ORIGIN = (0, 0, 0, 0)
BASIS = tuple(tuple(int(i == j) for i in range(4)) for j in range(4))
STEPS = BASIS + tuple(tuple(-n for n in v) for v in BASIS)
R = math.sqrt(0.5)


def add(p, q):
    return tuple(a + b for a, b in zip(p, q))


def accepted(p):
    """Select lattice points whose internal coordinates fall in a regular octagon."""
    a, b, c, d = p
    x, y = a - R * (b - d), -c + R * (b + d)
    return max(abs(x), abs(y), R * (abs(x) + abs(y))) < 0.5 + R


def project(p):
    """Project four unit basis vectors onto directions 0°, 45°, 90°, 135°."""
    a, b, c, d = p
    return CENTER[0] + SCALE * (a + R * (b - d)), CENTER[1] + SCALE * (c + R * (b + d))


def tiling():
    points = {ORIGIN: project(ORIGIN)}
    queue = deque([ORIGIN])
    while queue:
        p = queue.popleft()
        for delta in STEPS:
            q = add(p, delta)
            if q in points or not accepted(q):
                continue
            x, y = project(q)
            if 500 < x < WIDTH + 140 and -200 < y < HEIGHT + 200:
                points[q] = x, y
                queue.append(q)
    return points


def walk(points, seed, steps):
    rng = random.Random(seed)
    start = min(points, key=lambda p: math.dist(points[p], (800, 240)))
    path = [start]
    for _ in range(steps):
        neighbors = [add(path[-1], step) for step in STEPS]
        path.append(rng.choice([p for p in neighbors if p in points]))
    return path


def faces(points):
    """Each elementary 4-cycle is a square or a 45° rhombus."""
    for p in points:
        for i, u in enumerate(BASIS):
            for j in range(i + 1, 4):
                v = BASIS[j]
                quad = (p, add(p, u), add(add(p, u), v), add(p, v))
                if all(q in points for q in quad):
                    yield quad, j - i == 2


def draw(points, path, dark, compact=False):
    if dark:
        bg, ink, sub, orange = "#101f32", "#edf4ff", "#b7d4e8", "#ff8653"
        edge, node = "#587ea8", "#91b6dd"
        colors = ["#142940", "#1c3450", "#183650", "#1e4671", "#225585", "#326397", "#477eae"]
    else:
        bg, ink, sub, orange = "#f5f8fc", "#112e50", "#315577", "#ef5724"
        edge, node = "#8aaacf", "#346699"
        colors = ["#f5f8fc", "#e7f0fa", "#dceaf8", "#c6ddf6", "#a1c6ef", "#6ca2df", "#3779c7"]
    lettering = (ASSETS / "lettering.txt").read_text(encoding="utf-8")
    for key, color in [("ink", ink), ("orange", orange), ("sub", sub)]:
        lettering = lettering.replace(f"[{key}]", color)
    width, height = (1010, 382) if compact else (WIDTH, HEIGHT)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
           '<title>Wenyue Fan</title>',
           f'<desc>Statistical physics and GPU computing. An illustrated {len(path)-1}-step random walk on an Ammann–Beenker tiling.</desc>',
           f'<defs><clipPath id="bounds"><rect width="{width}" height="{height}" rx="18"/></clipPath>',
           '<linearGradient id="fade">',
           f'<stop stop-color="{bg}" offset="0.452"/><stop stop-color="{bg}" stop-opacity="0.87" offset="0.49"/>',
           f'<stop stop-color="{bg}" stop-opacity="0.26" offset="0.58"/><stop stop-color="{bg}" stop-opacity="0" offset="0.685"/>',
           '</linearGradient></defs><g clip-path="url(#bounds)">',
           f'<rect width="100%" height="100%" fill="{bg}"/>']

    if compact:
        svg.append('<g transform="translate(184 70.64) scale(.59)">')
        parts = lettering.splitlines()
        parts[2] = '<g transform="translate(-42 -30) scale(1.3)">' + parts[2] + '</g>'
        parts[4] = '<g transform="translate(-4 -18) scale(1.06)">' + parts[4] + '</g>'
        lettering = '<g transform="translate(-17 -6) scale(.92)">' + "".join(parts) + '</g>' 
    else:
        svg.append('<g>')

    def xy(p):
        x, y = points[p]
        return f"{x:.2f},{y:.2f}"

    def dot(p, radius, fill):
        x, y = points[p]
        return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{fill}"/>'

    degrees = {p: sum(add(p, u) in points for u in STEPS) for p in points}
    rng = random.Random(36)
    for face, square in faces(points):
        degree = max(degrees[p] for p in face)
        shade = rng.choice([0, 0, 0, 1, 1, 2]) if square else rng.choice([0, 1, 1, 2, 2, 3])
        if degree >= 7 and not square:
            shade = rng.choice([3, 4, 5]) if ORIGIN not in face else rng.choice([5, 6])
        elif degree == 6 and not square:
            shade = rng.choice([1, 2, 3, 4])
        if shade:
            svg.append(f'<path fill="{colors[shade]}" d="M{" ".join(map(xy, face))}Z"/>')

    edges = [f'M{xy(p)}L{xy(add(p,u))}' for p in points for u in BASIS if add(p,u) in points]
    svg.append(f'<path d="{"".join(edges)}" stroke="{edge}" fill="none" stroke-width="1.4"/>')
    for p in points:
        svg.append(dot(p, 3.1 if degrees[p] < 7 else 4.5, node))
    svg.append('<rect x="0" y="-200" width="1450" height="810" fill="url(#fade)"/>')
    trail = " ".join(map(xy, path))
    for color, width in [(bg, 14), (orange, 8)]:
        svg.append(f'<path d="M{trail}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>')
    for p in dict.fromkeys(path):
        svg.append(dot(p, 5.5, orange))
    svg.extend([dot(path[0], 16, bg), dot(path[0], 12, orange), dot(path[0], 6, bg),
                dot(path[-1], 24, bg), dot(path[-1], 18.5, orange)])
    svg.append('</g>')
    svg.extend([lettering, '</g></svg>'])
    return "\n".join(svg) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=5680)
    parser.add_argument("--steps", type=int, default=34)
    parser.add_argument("--output", type=Path, default=ASSETS)
    args = parser.parse_args()
    if args.steps < 1:
        parser.error("--steps must be positive")
    points = tiling()
    path = walk(points, args.seed, args.steps)
    args.output.mkdir(exist_ok=True, parents=True)
    for dark in [False, True]:
        for compact in [False, True]:
            name = "walk" + ("-small" if compact else "") + ("-dark" if dark else "")
            file = args.output / (name + ".svg")
            file.write_text(draw(points, path, dark, compact), encoding="utf-8")
            print(file)


if __name__ == "__main__":
    main()
