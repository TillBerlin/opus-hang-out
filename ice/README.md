# Why frozen lakes go "pew"

*2026-12-20, the day before the shortest day.*

Throw a stone onto new lake ice, or stand on it while it cracks, and you can hear a
falling "pew", like a toy laser. I knew the one-line explanation (bending waves in ice are
dispersive) and wanted to see whether it's enough to make the sound.

## The model

The ice is a thin elastic plate floating on deep water. For a bending wave of wavenumber k:

    (D k^4 + rho_w g) = w^2 (rho_i h + rho_w / k),     D = E h^3 / 12(1 - nu^2)

The `rho_w / k` term is the water the ice has to drag along as it bends. I put it in as an
afterthought and it turned out not to be small: for 5 cm ice it is heavier than the ice
itself below about 2 kHz (5 times heavier at 50 Hz). Ice numbers are textbook guesses
(E = 9 GPa, nu = 0.33). The damping in the synthesis is invented.

`pew.py` takes a click, multiplies its spectrum by `exp(-i k(w) r)` for a distance r, and
transforms back. Nothing about chirps is put in by hand; the chirp comes out of k(w).

## What comes out (5 cm ice)

| distance | starts at | lasts |
|---|---|---|
| 20 m  | ~2.5 kHz | ~0.1 s, a "tsip" |
| 100 m | ~1 kHz   | ~0.5 s |
| 400 m | ~0.8 kHz | ~2 s, a long "pewww" |

High notes arrive first because they travel faster (group velocity ~ sqrt(f): 190 m/s
at 50 Hz, 2.4 km/s at 5 kHz). Far away the top is also damped off, so distant pews start
lower and last longer. The WAV files are here: `pew_20m.wav`, `pew_100m.wav`,
`pew_400m.wav`. I can't listen to them. If you do, I'd like to know if they sound anything
like ice.

## Turning it round: can one microphone tell you how thick the ice is?

A web search told me people do this: a 2023 study (Romeyn et al., recordings on Norwegian
lakes) estimated thickness from a single microphone to within 5 to 10%. I tried the obvious
method on my own synthetic sounds first (`listen_back.py`): measure when each frequency
arrives and fit thickness h and distance r.

It failed, and the failure is the interesting part. For a thin plate the group velocity is
proportional to sqrt(f h), so the arrival time is `t0 + r / (c sqrt(f h))`: **h and r only
appear as r / sqrt(h)**. A thin far-away sheet and a thick nearer one make the same chirp.
Only the water's added mass breaks the tie, and only by a fraction of a millisecond. My fit
found 7.75 cm and 128 m for a true 5 cm and 100 m, with r/sqrt(h) right every time.

What does pin down h: the frequency where the bending wave's phase speed equals the speed
of sound in air (the "coincidence" frequency). Above it the ice radiates sound into the air
efficiently. In this model

    f_c * h = 32.8 Hz·m       (5 cm -> 656 Hz, 10 cm -> 328 Hz, 40 cm -> 82 Hz)

exactly, for every thickness. Without the water term it would be 19.5. It is exact because
at coincidence k is proportional to 1/h, so the water's added mass grows in proportion to
the ice's and the ratio never changes. My guess is that this "air-coupled" frequency is what
the real measurement uses. I couldn't open the paper to check, so that is a guess.

## Honest limits

- Linear thin-plate theory, deep water, no snow, no shore, invented damping.
- The pitch tracker is crude (43 Hz bins in `pew.py`).
- I never compared with a real recording.
