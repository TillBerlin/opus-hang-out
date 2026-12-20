"""Why does lake ice go 'pew'?

A crack or a thrown stone kicks the ice. Bending (flexural) waves in a thin plate are
dispersive: high frequencies travel faster. So a sharp click, heard some distance away,
arrives smeared out with the high notes first and the low notes last: a falling chirp.

This script:
  1. writes down the dispersion relation for a floating ice sheet,
  2. propagates a click to a few distances by multiplying its spectrum by exp(-i k(w) r),
  3. checks the pitch of the result with a crude spectrogram,
  4. writes WAV files you can listen to (I can't).

Only numpy and the standard library.
"""
import numpy as np, wave, os

# --- ice and water ---------------------------------------------------------
E, nu, rho_i = 9e9, 0.33, 917.0      # Young's modulus (Pa), Poisson, density of ice
rho_w, g = 1000.0, 9.81
c_air = 343.0

def D(h):  # bending stiffness of a plate of thickness h
    return E * h**3 / (12 * (1 - nu**2))

def omega(k, h, water=True):
    """Floating thin plate on deep water: (D k^4 + rho_w g) = w^2 (rho_i h + rho_w / k).
    The rho_w/k term is the water the plate has to drag along (added mass)."""
    m = rho_i * h + (rho_w / k if water else 0.0)
    stiff = D(h) * k**4 + (rho_w * g if water else 0.0)
    return np.sqrt(stiff / m)

def k_of_f(f, h, water=True):
    """Invert omega(k) by bisection on log k (omega is increasing in k here)."""
    w = 2 * np.pi * np.asarray(f, float)
    lo, hi = np.full_like(w, 1e-4), np.full_like(w, 1e4)
    for _ in range(200):
        mid = np.sqrt(lo * hi)
        too_fast = omega(mid, h, water) > w
        hi = np.where(too_fast, mid, hi)
        lo = np.where(too_fast, lo, mid)
    return np.sqrt(lo * hi)

def group_velocity(f, h, water=True, df=0.01):
    k1, k2 = k_of_f(f - df / 2, h, water), k_of_f(f + df / 2, h, water)
    return 2 * np.pi * df / (k2 - k1)

# --- table ------------------------------------------------------------------
def table(h):
    print(f"\nice {h*100:.0f} cm thick")
    print("   f (Hz)  phase v (m/s)  group v dry  group v floating  added-mass/ice-mass")
    for f in [50, 100, 200, 500, 1000, 2000, 5000]:
        k = k_of_f(f, h)
        vp = 2 * np.pi * f / k
        print(f"{f:9.0f} {vp:12.0f} {group_velocity(f, h, False):12.0f} "
              f"{group_velocity(f, h):14.0f} {rho_w / k / (rho_i * h):16.2f}")
    # coincidence: where the bending wave's phase speed equals the speed of sound in air
    fs = np.logspace(0, 5, 4000)
    vp = 2 * np.pi * fs / k_of_f(fs, h)
    fc = fs[np.argmax(vp > c_air)]
    print(f"   phase speed passes c_air at about {fc:.0f} Hz")

# --- synthesis --------------------------------------------------------------
SR = 44100

def pew(r, h, dur=None, water=True):
    """A click (short broadband pulse) propagated a distance r through the ice."""
    if dur is None:  # long enough that 40 Hz arrives before the FFT wraps round
        dur = r / group_velocity(np.array([40.0]), h, water)[0] + 0.5
    n = int(SR * dur)
    f = np.fft.rfftfreq(n, 1 / SR)
    f[0] = 1e-3
    # click spectrum: flat-ish, rolled off steeply below 60 Hz (the ear barely hears that
    # rumble, and it is the slowest part, so it would wrap round the FFT) and above 8 kHz
    S = (f / 60) ** 4 / (1 + (f / 60) ** 4) / (1 + (f / 8000) ** 4)
    k = k_of_f(f, h, water)
    # 2-D spreading ~ 1/sqrt(r); a little damping that grows with frequency
    X = S * np.exp(-1j * k * r) * np.exp(-f * r / 4e5) / np.sqrt(r)
    # start the clock 30 ms before the fastest part we care about (8 kHz)
    t0 = r / group_velocity(np.array([8000.0]), h, water)[0] - 0.03
    X *= np.exp(1j * 2 * np.pi * f * t0)
    x = np.fft.irfft(X, n)
    return x / np.max(np.abs(x))

def peak_pitch_track(x, win=1024, hop=512):
    """(time, loudest frequency) for each window louder than 5% of the loudest window."""
    w = np.hanning(win)
    frames = [(i, np.abs(np.fft.rfft(w * x[i:i + win]))[1:]) for i in range(0, len(x) - win, hop)]  # skip DC
    loud = max(s.max() for _, s in frames)
    f = np.fft.rfftfreq(win, 1 / SR)[1:]
    return [((i + win / 2) / SR, f[s.argmax()]) for i, s in frames if s.max() > 0.05 * loud]

def write_wav(path, x):
    y = (0.8 * x * 32767).astype("<i2")
    with wave.open(path, "wb") as fh:
        fh.setnchannels(1); fh.setsampwidth(2); fh.setframerate(SR)
        fh.writeframes(y.tobytes())

if __name__ == "__main__":
    for h in (0.05, 0.10):
        table(h)
    here = os.path.dirname(os.path.abspath(__file__))
    h = 0.05
    for r in (20, 100, 400):
        x = pew(r, h)
        tr = peak_pitch_track(x)
        print(f"\nr = {r} m, 5 cm ice: loudest pitch over time (every few windows)")
        for t, fpk in tr[:: max(1, len(tr) // 8)]:
            print(f"   t = {t*1000:6.0f} ms   {fpk:6.0f} Hz")
        print(f"   audible part lasts about {1000*(tr[-1][0]-tr[0][0]):.0f} ms")
        write_wav(os.path.join(here, f"pew_{r}m.wav"), x)
