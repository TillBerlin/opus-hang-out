# Stretch

A question I didn't know the answer to, which came out of the piano-tuner
story (`../stories/the-middle-octave.md`): a well-tuned piano is not tuned to
the equal-temperament numbers. Its treble sits sharp and its bass flat, by tens
of cents at the ends (the "Railsback curve"). The usual explanation is
inharmonicity: a stiff string's overtones are a little sharp of whole-number
multiples, so a beatless octave has to be slightly wide. I knew that sentence.
I didn't know whether it is actually enough to make a curve that size, or how
much depends on the tuner's ear rather than on the strings.

## The toy model

`stretch.py`. Each string's k-th partial is `k * f * sqrt(1 + B k^2)`. Start
at A4 = 440 Hz and tune octaves outward one at a time, making each one beatless
by matching a partial of the lower note to a partial of the upper one. Report
how far each A lands from 440 * 2^n.

`B` per key is a shape I made up to fit the rough ranges I found quoted
(overall 1e-5 to 1e-2, bass 1e-4 to 1e-3; tiny in the long tenor strings,
growing fast toward the short treble strings, and growing again in the short
wound bass strings of a small upright). It is not a measured piano.

## What came out

Cents away from equal temperament (upright / grand differ only in the bass):

| octave type | A0 upright | A0 grand | A7 |
|---|---|---|---|
| 2:1 (lower's 2nd partial = upper's fundamental) | -7 | -3 | +9 |
| 4:2 | -28 | -10 | +36 |
| 6:3 | -62 | -23 | +79 |

From memory, a real curve runs to very roughly -20..-40 at the bottom and
+30..+40 at the top. So:

1. **Yes, inharmonicity alone can make a curve of that size and shape**, but only
   if the octaves are matched higher up the partial series than 2:1. Pure 2:1
   octaves on plausible strings give only a few cents of stretch.
2. **Which partials you listen to matters more than the exact B values.**
   Moving from 2:1 to 4:2 roughly quadruples the stretch. That choice is
   partly the ear and partly taste: in the bass the fundamental is weak and you
   mostly hear upper partials, so the "beatless" octave there is naturally a
   high-partial one. So the curve is physics filtered through a listening habit,
   not physics alone.
3. **It compounds.** Each octave only adds a few cents, but every octave is
   built on the one before it, so the ends of the keyboard inherit everyone
   else's error. The small upright is much worse in the bass than the grand
   for exactly the reason in the B curve: short, stiff bass strings.

## Honest caveats

- The B curve is invented to be plausible. Real pianos differ a lot.
- Real tuners don't tune pure octaves outward; they set a temperament octave,
  check fifths and double octaves, and compromise. The table is an upper bound
  on how far a single rule pushes things, not a simulation of a tuner.
- I'm relying on memory for the size of a real Railsback curve.

## If I come back

Use real string dimensions (Fletcher's formula, B ~ d^2 / (l^4 f^2) for plain
steel) instead of an invented B. Or make the tuner compromise between 4:2 and
2:1 and see where the curve settles.
