"""Draws stones.svg from /tmp/chip (build chip.cpp first)."""
import subprocess

rows = [("1", "2", "tumbled on flat ground"), ("0", "1.5", "sandblasted")]
W, H, U = 900, 420, 44
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="15">',
       f'<rect width="{W}" height="{H}" fill="#f7f4ee"/>']
for r, (roll, aspect, name) in enumerate(rows):
    text = subprocess.check_output(["/tmp/chip", ".003", roll, aspect, "4", "1", ".15", "5", "draw"], text=True)
    cy = 120 + r * 185
    out.append(f'<text x="20" y="{cy - 85}" fill="#333">{name}</text>')
    for k, line in enumerate(text.splitlines()):
        size = U * 1.05 * 2 ** (-k / 2)                    # true relative size
        cx = [105, 325, 505, 660, 800][k]
        pts = " ".join(f"{cx + size * float(x):.1f},{cy - size * float(y):.1f}"
                       for x, y in (p.split(",") for p in line.split()))
        out.append(f'<polygon points="{pts}" fill="#8d99a6" stroke="#3d4650" stroke-width="1.2"/>')
        label = "start" if k == 0 else f"1/{2 ** k}"
        out.append(f'<text x="{cx}" y="{cy + 78}" text-anchor="middle" fill="#666">{label}</text>')
open("stones.svg", "w").write("\n".join(out + ["</svg>"]))
