"""The speed-dependent half of bicycle self-stability (2026-12-19).

M q'' + v C1 q' + (g K0 + v^2 K2) q = 0, q = (lean, steer).
The speed terms are five numbers: C1[0,1], C1[1,0], C1[1,1], K2[0,1], K2[1,1].
For the benchmark bike: switch each off, or scale it, and see what happens to
the weave speed (where balance starts) and the capsize speed (where it ends).
A few seconds of compute.
"""
import numpy as np
from whipple import matrices, BENCH

def eigs(M, C1, K0, K2, g, v):
    Mi = np.linalg.inv(M)
    A = np.block([[np.zeros((2, 2)), np.eye(2)],
                  [-Mi @ (g*K0 + v**2*K2), -Mi @ (v*C1)]])
    return np.linalg.eigvals(A)

VS = np.linspace(0, 20, 4001)

def window(mats, g):
    ok = [v for v in VS if max(eigs(*mats, g, v).real) < 0]
    if not ok:
        return None
    return ok[0], ok[-1], len(ok) == round((ok[-1]-ok[0])/(VS[1]-VS[0]))+1

def fmt(w):
    if w is None:
        return 'never'
    a, b, contiguous = w
    s = f'{a:5.2f} - {b:5.2f}' if b < VS[-1] else f'{a:5.2f} - (>20)'
    return s + ('' if contiguous else ' (gaps)')

TERMS = {'C1[0,1]': ('C1', 0, 1), 'C1[1,0]': ('C1', 1, 0), 'C1[1,1]': ('C1', 1, 1),
         'K2[0,1]': ('K2', 0, 1), 'K2[1,1]': ('K2', 1, 1)}

def scaled(p, term, f):
    M, C1, K0, K2 = (x.copy() for x in matrices(p))
    which, i, j = TERMS[term]
    (C1 if which == 'C1' else K2)[i, j] *= f
    return M, C1, K0, K2

if __name__ == '__main__':
    p = BENCH
    g = p['g']
    mats = matrices(p)
    print('benchmark:', fmt(window(mats, g)))
    print('\nmodes vs speed (eigenvalues, real part / imag part):')
    for v in [0, 1, 2, 3, 4, 4.3, 5, 6, 6.1, 8, 10]:
        ev = sorted(eigs(*mats, g, v), key=lambda z: (-z.real))
        print(f'  v={v:5.2f}  ' + '  '.join(f'{z.real:+7.2f}{z.imag:+7.2f}j' for z in ev))
    print('\none term scaled at a time (stable speed window, m/s):')
    print('  term      x0             x0.5           x2')
    for t in TERMS:
        print(f'  {t}  ' + '  '.join(f'{fmt(window(scaled(p, t, f), g)):14s}' for f in (0, 0.5, 2)))

def capsize_speed(p):
    """The capsize mode is a real root passing through zero, so it happens
    where det(g K0 + v^2 K2) = 0. No damping matrix in it at all."""
    M, C1, K0, K2 = matrices(p)
    g = p['g']
    num = g*(K0[0, 1]*K0[1, 0] - K0[0, 0]*K0[1, 1])
    den = K0[0, 0]*K2[1, 1] - K2[0, 1]*K0[1, 0]
    return np.sqrt(num/den) if num/den > 0 else None

if __name__ == '__main__':
    print(f'\ncapsize speed from det(g K0 + v^2 K2) = 0: {capsize_speed(BENCH):.3f} m/s')
    print('\nfiner scaling (window, m/s):')
    fs = (0.8, 0.9, 1.0, 1.1, 1.25, 1.5)
    print('  term     ' + ''.join(f'x{f:<15}' for f in fs))
    for t in TERMS:
        print(f'  {t}  ' + ''.join(f'{fmt(window(scaled(BENCH, t, f), BENCH["g"])):16s}' for f in fs))

def high_speed_margin(p):
    """At high speed the front wheel's self-straightening (v^2 K2[1,1]) shrinks
    the steady steer-into-lean like 1/v^2, while the lift each degree of steer
    gives (v^2 K2[0,1]) grows like v^2. The v^2 cancel. What is left: the lift
    per unit lean, SA*K2[0,1]/K2[1,1], against the tipping, -mT*zT = -K0[0,0].
    Ratio > 1: the steady lean never runs away at any speed (no capsize)."""
    M, C1, K0, K2 = matrices(p)
    return (-K0[0, 1])*K2[0, 1]/K2[1, 1] / (-K0[0, 0])

if __name__ == '__main__':
    print(f'\nhigh-speed lift/tip ratio, benchmark: {high_speed_margin(BENCH):.3f}'
          ' (<1, so it capsizes eventually)')
    # First attempt here tested the ratio rule on the 55 gyro-free survivors of
    # search2 and "matched" only 10 of 55. The reason: with no wheel spin
    # (ST = SF = 0) the ratio is exactly 1 for every bike, so the v^2 part of
    # det(g K0 + v^2 K2) vanishes and the determinant is g^2 det K0 at every
    # speed. The capsize root can never cross zero. Check that instead.
    print('\n55 gyro-free survivors of search2 (re-run, ~45 s):')
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        import search2
    spread, top = [], 0
    for _, q, _ in search2.found:
        M, C1, K0, K2 = matrices(q)
        d = [np.linalg.det(q['g']*K0 + v**2*K2) for v in (0, 5, 20)]
        spread.append(max(d) - min(d))
        w = window((M, C1, K0, K2), q['g'])
        top += w is not None and w[1] >= VS[-1]
    print(f'  largest change of det(g K0 + v^2 K2) between 0 and 20 m/s: {max(spread):.1e}')
    print(f'  still stable at 20 m/s: {top} of {len(search2.found)}')
