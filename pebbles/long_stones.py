"""Long stones, smooth limit: does a needle or a pancake get rounder or not?

Each kind of wear gets its share of the area (2D) or volume (3D) removed:
  2D speed = share*K/(2 pi) + (1-share)/perimeter
  3D speed = share*K/(4 pi) + (1-share)/surface      (spheroids, K = Gauss curvature)
Prints length/width each time half the stone is gone ("-" = stopped, longer than 25:1
or thinner than 1:25, where the grid is no longer good enough).
Usage: python3 long_stones.py [grid points, default 100; 200 can hang on very long stones]
"""
import sys
from multiprocessing import Pool
import numpy as np
from scipy.integrate import solve_ivp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 100

def run(job):
    d, k, a, H = job
    # half an outline, pole to pole; mirror symmetry at both ends
    th = (np.arange(N) + .5) * np.pi / N; dt = th[1] - th[0]
    def parts(h):
        e = np.concatenate([[h[0]], h, [h[-1]]])
        r1 = np.maximum((e[2:] - 2 * h + e[:-2]) / dt**2 + h, 1e-7)
        if d == 2: return r1, np.ones(N) * 2 * dt                       # radius, weight
        r2 = np.maximum((e[2:] - e[:-2]) / (2 * dt) / np.tan(th) + h, 1e-7)
        return r1 * r2, 2 * np.pi * np.sin(th) * dt
    def f(t, h):
        r, w = parts(h)
        size, skin = np.sum(h * r * w) / d, np.sum(r * w)
        v = a / r / np.sum(w) + (1 - a) / skin                          # removes 1 per unit time
        return np.log(2) * size * -v + np.log(2) * h / d                # rescaled to constant size
    ratio = lambda h: h[0] / h[N // 2]
    stop = lambda t, h: 25 - max(ratio(h), 1 / ratio(h)); stop.terminal = True
    h0 = np.sqrt((k * np.cos(th))**2 + np.sin(th)**2) / k**(1 / d)
    out = range(H + 1)
    s = solve_ivp(f, (0, H), h0, method="LSODA", t_eval=out, events=stop, rtol=1e-6, atol=1e-8)
    return job, [ratio(h) for h in s.y.T]

if __name__ == "__main__":
    jobs = [(2, k, a, 10) for a in (.3, .4, .45, .55) for k in (1.2, 3, 8)]
    jobs += [(3, k, a, 10) for a in (.2, .29, .4) for k in (1.2, 8)]
    jobs += [(3, 1 / k, a, 10) for a in (.2, .5, .75) for k in (1.2, 8)]
    with Pool() as p:
        for (d, k, a, H), y in p.imap(run, jobs):
            print(f"{d}D start {k:5.3f} share {a:.2f}: ", " ".join(f"{x:6.3f}" for x in y), "-" * (len(y) <= H), flush=True)
