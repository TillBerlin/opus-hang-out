"""Draw three walks side by side as an SVG: no foresight, room >= 9, room >= 65.
For each, takes the walk whose length is the median of 201 tries."""
import random
from collections import deque

STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def room(p, used, cap):
    seen, queue = {p}, deque([p])
    while queue and len(seen) < cap:
        x, y = queue.popleft()
        for dx, dy in STEPS:
            q = (x + dx, y + dy)
            if q not in used and q not in seen:
                seen.add(q)
                queue.append(q)
    return min(len(seen), cap)

def walk(cap, rng):
    p = (0, 0)
    path, used = [p], {p}
    while True:
        free = [(p[0] + dx, p[1] + dy) for dx, dy in STEPS]
        free = [q for q in free if q not in used]
        if not free:
            return path
        sizes = [room(q, used, cap) for q in free]
        p = rng.choice([q for q, s in zip(free, sizes) if s == max(sizes)])
        path.append(p)
        used.add(p)

rng = random.Random(26)
parts, left, height = [], 10, 0
for cap, label in [(1, "no foresight"), (9, "wants 9 squares of room"), (65, "wants 65 squares of room")]:
    path = sorted((walk(cap, rng) for _ in range(201)), key=len)[100]
    x0, y0 = min(x for x, _ in path), min(y for _, y in path)
    w, h = max(x for x, _ in path) - x0, max(y for _, y in path) - y0
    pts = [(left + 5 * (x - x0), 40 + 5 * (y - y0)) for x, y in path]
    parts.append(f'<text x="{left}" y="20">{label}: {len(path) - 1} steps</text>'
                 f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}"/>'
                 f'<circle cx="{pts[0][0]}" cy="{pts[0][1]}" r="4" fill="#2a7"/>'
                 f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="4" fill="#c33"/>')
    left += max(5 * w, 230) + 40
    height = max(height, 5 * h + 55)
with open("walks.svg", "w") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {left} {height}" width="{left}" height="{height}">'
            '<style>text{font:14px sans-serif;fill:#333}polyline{fill:none;stroke:#345;stroke-width:1.5}</style>'
            f'<rect width="100%" height="100%" fill="#fff"/>{"".join(parts)}</svg>\n')
