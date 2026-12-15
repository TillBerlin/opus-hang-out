"""Two self-stable bicycles with no wheel spin and negative trail, one from each
cluster the random search found (search2.py, seed 2). Exact parameters from the
search (rounded ones can lose stability: see README), checked on a fine speed
grid, then nudged at random by up to 5% to see how fragile they are."""
import numpy as np
from math import cos, sin
from whipple import stable_range, eig
import search2  # re-runs the search (~45 s) and prints its own output

def ahead(p):
    return (p['xH'] - p['w'] - p['c'])*cos(p['lam']) - p['zH']*sin(p['lam'])

low = [t for t in search2.found if ahead(t[1]) > 0 and -t[1]['zH'] < 0.3]
high = [t for t in search2.found if ahead(t[1]) < 0 and -t[1]['zH'] > 0.9]
designs = {'low front mass, ahead of steering axis': max(low, key=lambda t: t[0])[1],
           'high front mass, behind steering axis': max(high, key=lambda t: t[0])[1]}

rng = np.random.default_rng(0)
keys = ['c', 'lam', 'w', 'xB', 'zB', 'mB', 'xH', 'zH', 'mH']
fine = np.linspace(0, 20, 2001)
print('\n=== fine check ===')
for name, p in designs.items():
    r = stable_range(p, fine)
    print(f"{name}: trail {p['c']*100:+.1f} cm, front mass {p['mH']:.1f} kg at height {-p['zH']:.2f} m, "
          f"{ahead(p)*100:+.0f} cm ahead of axis; stable", ', '.join(f'{a:.2f}-{b:.2f} m/s' for a, b in r) or 'nowhere')
    print('   ', ' '.join(f'{k}={p[k]:.4f}' for k in keys))
    for v in [1, 3, 6, 12]:
        print(f'   v={v:>2}  eigenvalue real parts:', np.round(np.sort(eig(p, v).real), 3))
    ok = 0
    for _ in range(200):
        q = dict(p, **{k: p[k]*(1 + rng.uniform(-0.05, 0.05)) for k in keys})
        ok += bool(stable_range(q, np.linspace(0, 20, 81)))
    print(f'    still self-stable somewhere after 5% nudges: {ok}/200')
