"""Random search: a bicycle with no wheel spin and zero or negative trail
that still balances itself at some speed? Only the steering assembly
(front frame H) and the steering axis are varied; rear frame stays as is."""
import numpy as np
from whipple import BENCH, stable_range

rng = np.random.default_rng(1)
vs = np.linspace(0, 10, 201)
found = []
for i in range(4000):
    p = dict(BENCH, IRyy=0.0, IFyy=0.0,
             c=rng.uniform(-0.10, 0.0),
             lam=rng.uniform(-0.3, 0.5),
             xH=rng.uniform(0.6, 1.4), zH=rng.uniform(-1.2, -0.3),
             mH=rng.uniform(1, 15))
    r = stable_range(p, vs)
    if r:
        width = max(b - a for a, b in r)
        found.append((width, p, r))
found.sort(key=lambda t: -t[0])
print(f'{len(found)} of 4000 random designs balance at some speed')
for width, p, r in found[:5]:
    print(f"c={p['c']:+.3f} lam={p['lam']:+.2f} xH={p['xH']:.2f} zH={p['zH']:.2f} mH={p['mH']:.1f}",
          ' stable', ', '.join(f'{a:.2f}-{b:.2f}' for a, b in r))
