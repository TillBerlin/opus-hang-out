"""Wider random search: also vary the rear frame, wheelbase and front wheel.
Still: no wheel spin, trail <= 0. Point masses only for the front frame
(its own inertia set small) so the design is easy to describe."""
import numpy as np
from whipple import BENCH, stable_range

rng = np.random.default_rng(2)
vs = np.linspace(0, 10, 51)
found = []
N = 20000
for i in range(N):
    p = dict(BENCH, IRyy=0.0, IFyy=0.0,
             c=rng.uniform(-0.10, 0.0), lam=rng.uniform(-0.3, 0.5),
             w=rng.uniform(0.5, 1.5),
             xB=rng.uniform(0.0, 1.0), zB=rng.uniform(-1.2, -0.2), mB=rng.uniform(5, 85),
             xH=rng.uniform(0.3, 1.8), zH=rng.uniform(-1.2, -0.1), mH=rng.uniform(0.5, 15),
             IHxx=0.01, IHzz=0.01, IHxz=0.0, IBxz=0.0,
             IBxx=rng.uniform(0.5, 10), IBzz=rng.uniform(0.5, 10))
    if p['xB'] >= p['w']: continue   # rear-frame mass must sit between the wheels
    r = stable_range(p, vs)
    if r:
        found.append((max(b - a for a, b in r), p, r))
found.sort(key=lambda t: -t[0])
print(f'{len(found)} of {N} designs balance at some speed')
for width, p, r in found[:6]:
    print(' '.join(f"{k}={p[k]:+.2f}" for k in ['c','lam','w','xB','zB','mB','xH','zH','mH']),
          '| stable', ', '.join(f'{a:.1f}-{b:.1f}' for a, b in r))

# where is the steering assembly's mass relative to the steering axis?
from math import sin, cos
print()
print('offset of front-frame mass ahead of steering axis (m), and its height (m):')
for width, p, r in found:
    # steering axis passes through (w + c, 0), tilted back by lam; ahead-distance perpendicular to axis
    ahead = (p['xH'] - p['w'] - p['c'])*cos(p['lam']) - p['zH']*sin(p['lam'])
    print(f"  ahead={ahead:+.2f}  height={-p['zH']:.2f}  rear-mass ahead of rear axle={p['xB']/p['w']:.2f} of wheelbase")
