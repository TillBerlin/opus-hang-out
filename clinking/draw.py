"""Draw the twelve strokes as twelve clock-face tables -> twelve.svg"""
from math import cos, pi, sin
from pathlib import Path

S, R = 190, 62


def at(cx, cy, seat, r):
    a = seat * pi / 6
    return cx + r * sin(a), cy - r * cos(a)


out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {4*S} {3*S+10}" '
       'font-family="Georgia, serif" text-anchor="middle">',
       '<rect width="100%" height="100%" fill="#14182b"/>']
for s in range(1, 13):
    cx, cy = ((s - 1) % 4 + .5) * S, ((s - 1) // 4 + .5) * S - 4
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#1f2542" stroke="#3a4270"/>')
    for i in range(1, 13):
        j = (s - i) % 12 or 12
        if i < j:
            (x1, y1), (x2, y2) = at(cx, cy, i, R), at(cx, cy, j, R)
            out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                       'stroke="#f2c14e" stroke-width="2"/>')
        x, y = at(cx, cy, i, R)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" '
                   f'fill="{"#e4572e" if i == j else "#f7f3e3"}"/>')
        x, y = at(cx, cy, i, R + 13)
        out.append(f'<text x="{x:.1f}" y="{y+3.5:.1f}" font-size="10" fill="#aab0d0">{i}</text>')
    out.append(f'<text x="{cx}" y="{cy+R+34}" font-size="13" fill="#f7f3e3">stroke {s}</text>')
out.append('</svg>')
Path(__file__).with_name('twelve.svg').write_text('\n'.join(out))
