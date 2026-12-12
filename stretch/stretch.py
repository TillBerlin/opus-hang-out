"""Why does a tuned piano drift sharp in the treble and flat in the bass?

Toy model: a stiff string's k-th partial is  f_k = k * f * sqrt(1 + B k^2).
A tuner sets each octave beatless by ear, i.e. matches a partial of the lower
note to a partial of the upper note. Start at A4 = 440 Hz and tune octave by
octave outward (then fill in by equal-tempered steps inside each octave,
which is a simplification). Print how far each A lands from pure 2:1 maths.

B(key) is a made-up but plausible-shaped curve: smallest around the tenor,
rising steeply toward the treble (short thick-for-their-length strings) and
rising in the low bass (short wound strings on a small piano). The numbers
are a guess from memory, not measurements. Change them and watch.
"""
import math, sys

def B(key, small_piano=True):
    # key: 1..88, A4 = 49. Treble: about 4e-4 at middle C (key 40), x2.3 per
    # octave upward, so roughly 1e-2 at the top. That matches the ranges I
    # found quoted (1e-5..1e-2 overall; bass 1e-4..1e-3), not a measured piano.
    treble = 4e-4 * 2.3 ** ((key - 40) / 12)
    floor = 1.5e-4
    # Bass: wound strings; short ones on a small upright are stiffer for their pitch.
    top = 1.5e-3 if small_piano else 4e-4  # B at A0
    bass = floor * (top / floor) ** ((25 - key) / 24) if key < 25 else floor
    return max(treble, bass, floor)

def partial(f, k, b):
    return k * f * math.sqrt(1 + b * k * k)

def tune(match=(2, 1), small_piano=True):
    """match=(m, n): lower note's partial m*n_lo ... we use (lo_partial, hi_partial)."""
    lo_p, hi_p = match
    f = {49: 440.0}
    # upward
    for key in range(49, 88 - 11, 12):
        lo = f[key]
        target = partial(lo, lo_p, B(key, small_piano))
        # solve partial(x, hi_p, B(key+12)) = target
        bh = B(key + 12, small_piano)
        f[key + 12] = target / (hi_p * math.sqrt(1 + bh * hi_p * hi_p))
    # downward
    for key in range(49, 12, -12):
        hi = f[key]
        target = partial(hi, hi_p, B(key, small_piano))
        bl = B(key - 12, small_piano)
        f[key - 12] = target / (lo_p * math.sqrt(1 + bl * lo_p * lo_p))
    return f

def cents(a, b):
    return 1200 * math.log2(a / b)

names = {1: "A0", 13: "A1", 25: "A2", 37: "A3", 49: "A4", 61: "A5", 73: "A6", 85: "A7"}
for label, match in [("2:1 octaves", (2, 1)), ("4:2 octaves", (4, 2)), ("6:3 octaves", (6, 3))]:
    for small in (True, False):
        f = tune(match, small)
        row = "  ".join(f"{names[k]} {cents(f[k], 440 * 2 ** ((k - 49) / 12)):+6.1f}" for k in sorted(f))
        print(f"{label:12s} {'upright' if small else 'grand  '}  {row}")
