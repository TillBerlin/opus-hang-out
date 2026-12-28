"""The same question for a real, 3D stone, in the limit of very fine chips.

A smooth spheroid whose surface retreats at speed  roll*K*R^2 + (1-roll),
where K is the Gauss curvature and R the radius of a ball of equal volume
(so both kinds of wear are equally strong on a ball). Works with the support
function h(theta): the principal radii are h''+h and h' cot(theta)+h.
Prints the stretch (length/width - 1) each time the volume halves.
"""
import numpy as np
from scipy.integrate import solve_ivp

n = 80
th = (np.arange(n) + .5) * np.pi / n
dt = th[1] - th[0]

def radii(h):
    e = np.concatenate([[h[0]], h, [h[-1]]])          # mirror at the poles
    d1 = (e[2:] - e[:-2]) / (2 * dt)
    d2 = (e[2:] - 2 * h + e[:-2]) / dt**2
    return d2 + h, d1 / np.tan(th) + h

def volume(h):
    a, b = radii(h)
    return 2 * np.pi / 3 * np.sum(h * a * b * np.sin(th)) * dt

def run(aspect, roll, halvings=4):
    h0 = np.sqrt((aspect * np.cos(th))**2 + np.sin(th)**2)
    V0 = volume(h0)
    def f(t, h):
        a, b = radii(h)
        R2 = (3 * volume(h) / (4 * np.pi))**(2 / 3)
        return -(roll * R2 / (a * b) + 1 - roll)
    ev = [lambda t, h, k=k: volume(h) - V0 / 2**k for k in range(1, halvings + 1)]
    ev[-1].terminal = True
    s = solve_ivp(f, (0, 10), h0, method="LSODA", events=ev, rtol=1e-8, atol=1e-10)
    hs = [h0] + [y[0] for y in s.y_events if len(y)]
    return [h[0] / h[n // 2] - 1 for h in hs]

for aspect, roll in [(1.05, 1), (1.05, .5), (1.05, .25), (1.05, .1), (1.5, 1), (3, 1), (1 / 1.5, 1)]:
    print(f"aspect {aspect:.3g} roll {roll}: ", " ".join(f"{x:8.4f}" for x in run(aspect, roll)))
