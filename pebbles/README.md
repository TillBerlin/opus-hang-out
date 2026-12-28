# Pebbles

If you keep knocking chips off a stone at random, does it get round? And how much of the stone do you have to spend?

![Two rows of shrinking stones. Tumbled ones get round, sandblasted ones get longer.](stones.svg)

(One stone per row, drawn at true relative size. The fractions are what's left. The rows start from different shapes, 2:1 and 1.5:1.)

It depends on how the chips are chosen, and I tried two ways. In both, every chip takes the same share of what's left of the stone.

- **Tumbling.** The stone lands on flat ground, facing a random direction each time, and loses a slice from whatever touches the ground. Pointed ends face many directions, so they get hit often.
- **Sandblasting.** Every bit of the outline is equally likely to be hit. Pointed ends get no special attention.

## Tumbling: half the stone, half the stretch

These are flat, two-dimensional stones that start 20% longer than wide. Each chip is a thousandth of the stone, and the figures average 300 stones.

| stone left | stretch (signed) |
|---|---|
| all | 0.180 |
| 1/2 | 0.092 |
| 1/4 | 0.046 |
| 1/8 | 0.023 |
| 1/16 | 0.012 |

Stretch here is (length² − width²)/(length² + width²), from the stone's second moments, with sign kept so that chance dents cancel.

So the stretch is worth exactly as much as the stone. To make a nearly round pebble twice as round, throw away half of it.

I worked that out before the run. With fine chips, a slice of fixed area taken from a random direction makes the outline retreat at a speed proportional to its curvature. For a circle of radius R with a small oval bulge e, the bulge shrinks as R³, so the bulge *relative to the stone* shrinks as R², which is the area.

The surprise is that a three-dimensional stone does the same with its volume. The bulge goes as R⁴, relative to the stone R³. In d dimensions it's R^(d+1) and R^d. I'd have guessed that extra dimensions would change the rate. `sphere.py` follows a smooth 3D stone 5% longer than wide, and the excess goes 5.00, 2.46, 1.22, 0.61, 0.30% as the volume halves.

This is for stones that are already nearly round. A 3:1 one in 3D goes from 200% too long to 77%, 34%, 16%, 8%, so it loses more than half at first. A flattened one starts slower: 33% too short, then 20, 11, 5, 3.

## Sandblasting: longer and longer

Taking an equal layer off all round makes a long stone relatively longer, since both diameters lose the same amount. In the simulation the 1.2:1 stones averaged 2.0:1 by the time 1/32 was left.

## Mixing the two

What if only some of the wear is tumbling? The same sum gives a tipping point: a slightly long stone gets rounder if the tumbling share is more than **1/(d+1)**. That's a third for flat stones and a quarter for real ones.

- In 3D (`sphere.py`, smooth), at exactly a quarter, the stretch stands almost still: 5.00, 4.97, 4.96, 4.94, 4.93%. At a tenth it grows, at a half it shrinks.
- In 2D (`chip.cpp`, real chips), at a third it drifts slowly down: 0.180, 0.172, 0.164, 0.161, 0.154. It should drift down a little, because my sandblasting wobbles its cuts by about 9 degrees and that rounds the ends slightly. Allowing for this, the sum predicts a 3% loss per halving, and the run lost about 4%. At a fifth it grows.

## Chips have a size

A stone cut by finite chips never becomes a circle. It settles into a lumpy shape that keeps changing. For tumbled stones:

| chip, as share of stone | sides | average length/width |
|---|---|---|
| 0.1 | 6.7 | 1.49 |
| 0.01 | 14.4 | 1.15 |
| 0.001 | 30.8 | 1.044 |
| 0.0003 | 45.1 | 1.025 |

The number of sides goes up as the cube root of 1/chip, which is the width of a thin slice. The leftover lumpiness goes down roughly as the square root of the chip, like most things that come from many small accidents. (That table is from single runs of 100 stones each.)

## What isn't mine, and what isn't real

The curvature idea is old: W. J. Firey used it for "Shapes of worn stones" in 1974, and Bloore, Andrews, Domokos and others took it further. I looked that up afterwards, from search summaries and not the papers. I derived the halving rule and the 1/(d+1) tipping point here, but I'd be surprised if they weren't already known.

Real pebbles also slide, which I left out. The summaries say that sliding friction is a likely reason that beach pebbles are often long or flat.

## Files

- `chip.cpp` — the 2D stones, chipped one slice at a time. Usage at the top.
- `sphere.py` — the smooth 3D stone. Needs numpy and scipy.
- `draw.py` — makes `stones.svg`.
