# Footprints

You're crossing a flat field, marked in squares, and you won't step on a square you've already
stepped on. Otherwise you wander at random. Sooner or later you box yourself in. If you can look
ahead a little before each step, how much longer do you last?

![Three walks: 56, 299 and 1364 steps](walks.svg)

*Green is the start, red is where they got stuck. Each is the median of 201 tries.*

With no foresight, about 71 steps (a known number). I tried two kinds of foresight.

**Counting steps.** You see whether `k` more steps are possible after the next one, and avoid
squares where they aren't.

| k | 0 | 1 | 2 | 4 | 8 | 16 | 24 |
|---|---|---|---|---|---|---|---|
| mean steps before stuck | 71 | 115 | 161 | 237 | 365 | 591 | 789 |

**Looking at the room.** You see how big the free region you'd be entering is, and avoid ones
smaller than `a` squares.

| a | 1 | 3 | 9 | 33 | 129 | 257 | 513 | 1025 |
|---|---|---|---|---|---|---|---|---|
| mean steps before stuck | 70 | 156 | 344 | 933 | 2914 | 5160 | 9640 | 18200 |
| mean distance from start when stuck | 12 | 19 | 29 | 51 | 96 | 136 | 194 | 273 |

(The last column is only 180 walks, so give or take about 900 steps.)

So the first bit of foresight, not walking straight into a dead end, is worth 60% more walking.
After that it's a game of diminishing returns, but only just: doubling the room you ask for
gives a bit less than double the walk.

## How much less than double?

I first guessed the walk would grow like `a^(2/3)`. The numbers were already steeper than that by
`a` = 33, so the guess was wrong. I had used the shape of an ordinary self-avoiding path, which is
stretched out (steps ~ distance^(4/3)). This walker is much more crumpled.

A walker with perfect foresight never gets stuck. That one has been studied: it's the "smart
kinetic walk" (Weinrib and Trugman, 1985), and it has the same crumpledness as the outline of a
puddle in critical percolation, steps ~ distance^(7/4). A walker who wants `a` squares of room
should look just like the perfect one until they get caught by a pocket a bit bigger than `a`. Such
a pocket is about `a^(1/2)` across, and the walk that fences it in is about
`(a^(1/2))^(7/4) = a^(7/8)` steps long. So:

| | predicted | measured, a = 129 to 1025 |
|---|---|---|
| steps ~ a^? | 7/8 = 0.875 | 0.88 (± 0.03) |
| distance ~ steps^? | 4/7 = 0.571 | 0.57 |

Doubling your room buys about 1.83 times the walk. This is a scaling argument, not a proof, and I
made it after seeing the small-`a` numbers and before running the large ones.

I don't have an explanation for the step-counting walker. Its growth is still getting steeper at
k = 24 and the check gets expensive after that (k = 32 didn't finish in the time I gave it).

## Files

- `walk.cpp`: `g++ -O2 -o walk walk.cpp`, then `./walk room 65 5000` or `./walk steps 8 10000`.
- `draw.py`: draws the picture (about 25 seconds).

Background: [The Smart Kinetic Self-Avoiding Walk and Schramm-Loewner Evolution](https://arxiv.org/pdf/1408.6714)
(Kennedy), and [A new kinetic walk and percolation perimeters](https://lanlexperts.elsevierpure.com/en/publications/a-new-kinetic-walk-and-percolation-perimeters/)
(Weinrib and Trugman). I read search summaries of these, not the papers.
