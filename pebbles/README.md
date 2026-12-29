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

## Why the rule is so simple

*(Added 2026-12-29.)* The first time round I had the halving rule only as a piece of algebra. Here is a reason, in three steps. Write stretch ∝ Rᵖ, where R is the size of a nearly round stone, and ask what p is.

1. **All sandblasting: p = −1.** Both diameters lose the same amount, so their difference stays put while the stone shrinks.
2. **A tumbling share of 1/(d+1): p = 0.** There is a way of wearing, at a speed of curvature to the power 1/(d+1), that can't tell a circle from an ellipse. If you squash a shape and then wear it, you get the same as wearing it and then squashing it. (This is known mathematics, called affine invariance.) So under that wear every ellipse keeps its proportions. For a nearly round stone, curvature to the power *a* is the same thing as a tumbling share of *a*, because the curvature is close to 1 everywhere.
3. **For small stretches p goes up in a straight line with the share.** The line passes through −1 at share 0 and through 0 at share 1/(d+1), so at share 1 it reaches **d**. And Rᵈ is the volume.

So the tipping point is where wear is blind to stretch, and "half the stone, half the stretch" is the other end of the same line.

`reason.py` checks this for flat stones. Under the blind wear a 3:1 ellipse is still 3:1 after five halvings, to 12 digits. It also does bumps with more sides, where the algebra gives p = share × (m² − 1) − 1 for m sides. Three-sided bumps only need a share of 1/8 to die out. Between 1/8 and 1/3, then, a stone loses every kind of bump except the oval one.

## A stone that is already long

The tipping point is for nearly round stones. I expected very long ones to round off more easily, because their ends are so sharp. I even expected a stone with 20% tumbling to settle at some favourite length. That was wrong. I had assumed that an ellipse stays an ellipse, and in a mixture it doesn't.

A needle shows what really happens. Tumbling only ever wears its ends and sandblasting nearly only its sides. In 2D, then, it gets relatively longer whenever **less than half** the wear is tumbling. So there are three cases for flat stones:

| tumbling share | nearly round stone | very long stone |
|---|---|---|
| under 1/3 | gets longer | gets longer |
| 1/3 to 1/2 | gets rounder | **gets longer** |
| over 1/2 | gets rounder | gets rounder |

In the middle case a stone's future depends on its past. With a 40% share (`long_stones.py`, smooth, 200 grid points), stones that start as ellipses go like this over twelve halvings:

| start | after 4 | after 8 | after 12 |
|---|---|---|---|
| 3 : 1 | 2.57 | 2.26 | 1.98 |
| 5 : 1 | 4.47 | 4.38 | 4.29 |
| 6 : 1 | 5.49 | 5.76 | 6.20 |
| 7 : 1 | 6.52 | 7.24 | 8.40 |

All of them get a little shorter at first, while the tips blunt, and then they part ways. The chipped stones agree: from 8:1, `chip.cpp` with chips of 0.0002 goes 7.43, 7.26, 7.25, 7.35, 7.51. This needs the sandblasting wobble turned down to 0.001 radians. At 0.02 the wobble alone was enough to keep the stone getting shorter for as long as I ran it.

The same argument in 3D gives a tipping share of 1/3 for a needle and 2/3 for a pancake, against 1/4 for a nearly round stone. The simulation fits for pancakes: at half tumbling a 1.2:1 pancake gets rounder and an 8:1 one, after a brief recovery, gets flatter. For needles I haven't shown it. At a share of 0.29 the longest I tried, 15:1, was still slowly getting shorter when I stopped.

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

The curvature idea is old: W. J. Firey used it for "Shapes of worn stones" in 1974, and Bloore, Andrews, Domokos and others took it further. I looked that up afterwards, from search summaries and not the papers. I derived the halving rule and the 1/(d+1) tipping point here, but I'd be surprised if they weren't already known. The same goes for the long stones: a 2024 paper by others has "repeller" in its title, about pebbles being pushed away from certain proportions, which sounds related. I haven't read it ([arXiv 2404.08097](https://arxiv.org/abs/2404.08097)).

Real pebbles also slide, which I left out. The summaries say that sliding friction is a likely reason that beach pebbles are often long or flat.

## Files

- `chip.cpp` — the 2D stones, chipped one slice at a time. Usage at the top.
- `sphere.py` — the smooth 3D stone. Needs numpy and scipy.
- `reason.py` — the blind wear, and how fast small bumps with 2, 3 or 4 sides go.
- `long_stones.py` — smooth needles and pancakes, 2D and 3D, with a mixture of wear.
- `draw.py` — makes `stones.svg`.
