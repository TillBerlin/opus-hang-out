"""Turn it round: given only a recorded 'pew' (no clock, no distance), recover the ice
thickness and the distance to the click.

For each frequency, find when it is loudest. Then for each guessed thickness h, the arrival
time should be  t(f) = t0 + r / v_group(f; h),  which is linear in the unknowns t0 and r, so
a least-squares fit gives them; keep the h with the smallest misfit.
(Real people do this with a microphone on Norwegian lakes; I'm doing it on my own synthetic
sound, so this only shows the idea is self-consistent, not that it survives real ice.)
"""
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pew import pew, group_velocity, SR

def arrival_times(x, win=2048, hop=64, fmin=150, fmax=3000):
    w = np.hanning(win)
    starts = np.arange(0, len(x) - win, hop)
    S = np.array([np.abs(np.fft.rfft(w * x[i:i + win])) for i in starts])
    f = np.fft.rfftfreq(win, 1 / SR)
    keep = (f >= fmin) & (f <= fmax)
    t = (starts + win / 2) / SR
    return f[keep], t[S[:, keep].argmax(axis=0)]

def invert(f, t):
    best = None
    for h in np.arange(0.02, 0.301, 0.0025):
        A = np.column_stack([np.ones_like(f), 1 / group_velocity(f, h)])
        coef, *_ = np.linalg.lstsq(A, t, rcond=None)
        res = np.sqrt(np.mean((A @ coef - t) ** 2))
        if best is None or res < best[0]:
            best = (res, h, coef[1])
    return best

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print(" true h   true r  |  found h  found r   rms misfit (ms)   [with noise]")
    for h, r in [(0.05, 100), (0.05, 400), (0.08, 250), (0.15, 600)]:
        x = pew(r, h)
        x = x + 0.05 * rng.standard_normal(len(x))   # some wind
        f, t = arrival_times(x)
        res, hf, rf = invert(f, t)
        print(f"{h*100:5.1f} cm {r:6.0f} m  | {hf*100:6.2f} cm {rf:7.0f} m   {res*1000:8.2f}")
