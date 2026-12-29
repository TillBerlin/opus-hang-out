"""Smooth stones with a fixed share of tumbling. Two checks:

 1. If the wear speed is K^(1/(d+1)) (K = curvature), an ellipse should keep its proportions exactly.
 2. A small bump with m sides should shrink, relative to a flat (2D) stone, as R^(share*(m^2-1) - 1).

The stone is kept at constant size (area pi) and time is counted in halvings of
the area it would have lost. Shape = support function h on n angles, Fourier
derivatives. Each kind of wear gets its share of the *area removed*, as in chip.cpp:
speed = share*K/(2 pi) + (1-share)/perimeter.
"""
import numpy as np
from scipy.integrate import solve_ivp

def tools(n):
    t = 2 * np.pi * np.arange(n) / n
    m = np.fft.rfftfreq(n, 1 / n)
    rad = lambda h: h + np.fft.irfft(-m**2 * np.fft.rfft(h), n)   # radius of curvature
    return t, rad

def evolve(h0, speed, halvings, rad, out):
    n = len(h0); dt = 2 * np.pi / n
    def f(t, h):
        r = np.maximum(rad(h), 1e-6)
        v = speed(r, dt)
        A, dA = .5 * np.sum(h * r) * dt, np.sum(v * r) * dt       # area, area lost per unit time
        return np.log(2) * (-v * A / dA + h / 2)
    return solve_ivp(f, (0, halvings), h0, method="LSODA", t_eval=out, rtol=1e-8, atol=1e-10).y.T

def ellipse(t, k): return np.sqrt(k * np.cos(t)**2 + np.sin(t)**2 / k)
def mix(a): return lambda r, dt: a / r / (2 * np.pi) + (1 - a) / (np.sum(r) * dt)
def length(h): return h[0] / h[len(h) // 4]

if __name__ == "__main__":
    t, rad = tools(128)
    print("1. speed K^(1/3), ellipse 3:1, five halvings:")
    y = evolve(ellipse(t, 3), lambda r, dt: r**(-1 / 3), 5, rad, [0, 1, 3, 5])
    print("   length", [round(length(h), 5) for h in y],
          " worst distance from the ellipse %.1e" % abs(y[-1] - ellipse(t, 3)).max())
    print("2. exponent of a small m-sided bump, measured / predicted:")
    for m in (2, 3, 4):
        for a in (1, 1 / 3, .2, .1):
            y = evolve(1 + 1e-4 * np.cos(m * t), mix(a), 1, rad, [0, 1])
            c = [np.fft.rfft(h)[m].real / np.fft.rfft(h)[0].real for h in y]
            print(f"   m={m} share={a:.3f}  {-2*np.log2(c[1]/c[0]):7.3f} / {a*(m*m-1)-1:7.3f}")
