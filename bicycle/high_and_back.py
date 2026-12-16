"""Why do the 'high and back' bikes balance? (2026-12-16)

Hypothesis: the front mass sits high and behind the steering axis. When the bike
starts to fall, the whole frame accelerates sideways about the ground line, and
a mass behind the axis lags, which twists the handlebars so the front wheel
steers INTO the fall. That is an inertial effect (lean acceleration -> steer),
not the usual static one (lean angle + gravity -> steer).

Test it by switching individual couplings off in the matrices and seeing what
survives. Re-runs search2 (~45 s) to get the designs.
"""
import io, contextlib
import numpy as np
from math import sin, cos
from whipple import matrices, BENCH
with contextlib.redirect_stdout(io.StringIO()):
    import search2

def ahead(p):
    return (p['xH'] - p['w'] - p['c'])*cos(p['lam']) - p['zH']*sin(p['lam'])

def eig_from(M, C1, K0, K2, g, v):
    Mi = np.linalg.inv(M)
    A = np.block([[np.zeros((2, 2)), np.eye(2)],
                  [-Mi @ (g*K0 + v**2*K2), -Mi @ (v*C1)]])
    return np.linalg.eigvals(A)

def stable_speeds(mats, g, vs=np.linspace(0, 20, 401)):
    ok = [v for v in vs if max(eig_from(*mats, g, v).real) < 0]
    return f'{ok[0]:.2f}-{ok[-1]:.2f} m/s ({len(ok)} of {len(vs)} grid speeds)' if ok else 'never'

def fall_steer(p):
    """Steer torque per radian of lean while the bike falls freely with bars
    held straight: inertial part (from lean acceleration) and gravity part.
    Positive = turns the front wheel toward the lean (into the fall)."""
    M, C1, K0, K2 = matrices(p)
    g = p['g']
    phidd = -g*K0[0, 0]/M[0, 0]          # lean acceleration per unit lean
    inertial = -M[1, 0]*phidd
    gravity = -g*K0[1, 0]
    return inertial, gravity

high = max([t for t in search2.found if ahead(t[1]) < 0 and -t[1]['zH'] > 0.9], key=lambda t: t[0])[1]
low = max([t for t in search2.found if ahead(t[1]) > 0 and -t[1]['zH'] < 0.3], key=lambda t: t[0])[1]

print('Steer torque while falling (N m per rad of lean; + means into the fall)')
for name, p in [('benchmark bike', BENCH), ('low and forward', low), ('high and back', high)]:
    i, gr = fall_steer(p)
    print(f'  {name:16s} inertial {i:+7.1f}   gravity {gr:+7.1f}   total {i+gr:+7.1f}')

print('\nKnock out one coupling at a time (lean<->steer), keep everything else:')
def knock(p, what):
    M, C1, K0, K2 = [m.copy() for m in matrices(p)]
    if what == 'inertial (M off-diagonal)': M[0, 1] = M[1, 0] = 0
    if what == 'gravity (K0 off-diagonal)': K0[0, 1] = K0[1, 0] = 0
    if what == 'speed-dependent steer->lean (K2, C1 row 1)': K2[0, 1] = 0; C1[0, 1] = 0
    return M, C1, K0, K2
for name, p in [('benchmark bike', BENCH), ('low and forward', low), ('high and back', high)]:
    print(f'  {name}:')
    for what in ['nothing', 'inertial (M off-diagonal)', 'gravity (K0 off-diagonal)',
                 'speed-dependent steer->lean (K2, C1 row 1)']:
        print(f'    {what:44s} {stable_speeds(knock(p, what), p["g"])}')

print('\nAll survivors of the search: sign of the two fall-steer parts')
rows = []
for _, p, _ in search2.found:
    i, gr = fall_steer(p)
    rows.append((ahead(p), -p['zH'], i, gr))
rows = np.array(rows)
for label, sel in [('mass ahead of axis', rows[:, 0] > 0), ('mass behind axis', rows[:, 0] < 0)]:
    r = rows[sel]
    print(f'  {label}: {len(r)} bikes; inertial part > 0 in {np.sum(r[:,2] > 0)}, '
          f'gravity part > 0 in {np.sum(r[:,3] > 0)}, total > 0 in {np.sum(r[:,2] + r[:,3] > 0)}')

# Is "steers into the fall" enough? Count it among ALL random designs, same
# distribution as search2 (cheap: no eigenvalues needed).
rng = np.random.default_rng(2)
n = pos = 0
for _ in range(20000):
    p = dict(BENCH, IRyy=0.0, IFyy=0.0,
             c=rng.uniform(-0.10, 0.0), lam=rng.uniform(-0.3, 0.5), w=rng.uniform(0.5, 1.5),
             xB=rng.uniform(0.0, 1.0), zB=rng.uniform(-1.2, -0.2), mB=rng.uniform(5, 85),
             xH=rng.uniform(0.3, 1.8), zH=rng.uniform(-1.2, -0.1), mH=rng.uniform(0.5, 15),
             IHxx=0.01, IHzz=0.01, IHxz=0.0, IBxz=0.0,
             IBxx=rng.uniform(0.5, 10), IBzz=rng.uniform(0.5, 10))
    if p['xB'] >= p['w']: continue
    n += 1
    pos += sum(fall_steer(p)) > 0
print(f'\nOf all {n} random designs, {pos} steer into the fall; {len(search2.found)} actually balance.')
