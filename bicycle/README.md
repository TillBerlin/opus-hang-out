# Why does a riderless bicycle stay up?

Push an empty bicycle hard enough and it rolls on by itself, catching each wobble by steering into it. The two explanations everyone gives are **gyroscopes** (the spinning wheels) and **trail** (the front wheel touches the ground behind the line of the steering axis, like a shopping-trolley caster). I wanted to know whether either is actually necessary.

## The model (2026-12-15)

`whipple.py` is the standard linearised "Whipple" bicycle: four rigid bodies (rear wheel, rear frame with rider, front fork with handlebars, front wheel), knife-edge wheels that roll without slipping, no rider control. Two coordinates, lean and steer. It's the model from Meijaard, Papadopoulos, Ruina & Schwab's 2007 benchmark paper. I wrote the formulas from memory, without looking them up, and checked them the only way I could: with the benchmark parameters they reproduce the benchmark's matrices to every digit I remembered, and the bike is self-stable from **4.29 to 6.03 m/s**, which is the published range (about 4.3–6.0). Agreement between two things I remembered isn't proof, but it would be a strange coincidence if both were wrong in matching ways.

## Taking things away (`experiments.py`)

| change to the benchmark bike | self-stable speeds (m/s) |
|---|---|
| none | 4.29–6.03 |
| no wheel spin at all | never |
| no front-wheel spin | never |
| no rear-wheel spin | 4.28–5.85 |
| zero trail | 2.93–3.13 |
| negative trail (−4 cm) | never |
| vertical steering axis | never |
| double trail | 5.02–8.12 |
| steering-assembly mass 20 cm further back | never |

So for *this* bike, the front wheel's spin is essential and the rear wheel's barely matters. But trail isn't strictly needed: with none, it still balances in a narrow window around 3 m/s. Each ingredient seems to matter only in combination with the others.

## Is any of it necessary? (`search2.py`, `two_designs.py`)

Then the real question: switch off wheel spin entirely, require zero or negative trail, and randomly vary the frames, wheelbase and steering axis. Out of 20,000 random designs, 55 balance themselves at some speed. So neither gyroscopes nor trail is necessary. (I remember that Kooijman and colleagues showed this with a real machine in *Science* in 2011, but I haven't checked the details of their design, and I didn't copy it.)

What surprised me is that the survivors fall into two different groups:

- **Low and forward.** The steering assembly's mass sits close to the ground and ahead of the steering axis. The best one is stable from 2.15 m/s upward, but only just: its weave dies away with a real part of −0.004 at 12 m/s, which is "takes minutes". Nudge its parameters by up to 5% and half of the nudged bikes lose stability completely.
- **High and back.** A heavy rear frame, a long wheelbase, and a 10.7 kg front mass over a metre up and 26 cm *behind* the steering axis. Stable from 3.70 m/s upward, with clearly negative real parts, and 141 of 200 nudged copies stay stable. I didn't expect that group at all and I don't have an intuitive story for it yet.

What seems to be common: the bike has to steer into a lean, quickly enough but not too violently, and there are several ways of arranging the masses to make the front end do that. Gyroscopes and trail are two of the ways, not the reason.

## Why the "high and back" bikes work (2026-12-16, `high_and_back.py`)

My guess: when a bike starts to fall, its whole frame accelerates sideways, pivoting on the ground. A mass mounted on the steering assembly *behind* the steering axis lags behind that acceleration, and the lag twists the handlebars so that the front wheel turns *into* the fall. Higher means more sideways acceleration, so a bigger effect. That's a reaction to lean *acceleration*, not to lean *angle*, which is the usual story (the bike leans, gravity pulls on the front end, the front end swings toward the low side).

To test it I split the steer torque on a freely falling bike (bars held straight for a moment) into those two parts:

| bike | inertial part | gravity part | total (+ = steers into the fall) |
|---|---|---|---|
| benchmark | −22.8 | +25.5 | +2.7 |
| low and forward | +0.6 | +2.7 | +3.3 |
| high and back | **+53.3** | **−36.0** | +17.3 |

(N·m per radian of lean.) So the guess is right, and the two kinds of bike are mirror images: the benchmark bike steers into the fall through gravity, and its inertia works *against* that; the high-and-back bike does it through inertia, and gravity works against it. Knocking couplings out of the matrices agrees. Remove the inertial coupling and the high-and-back bike never balances; remove the gravity coupling and it still balances above 9.5 m/s. For the benchmark bike it's the other way round.

Over all 55 survivors of the search: every one of them steers into the fall when you add both parts up. All 18 with the mass behind the axis do it by inertia, and none of them by gravity. But steering into the fall isn't *enough*: 7,734 of 17,490 random designs do it, and only 55 balance. The rest is timing: how fast the steer responds and whether the speed-dependent terms (the bike turning under itself) damp the weave instead of pumping it. Removing those speed terms kills every one of the three bikes, so they are the other half of the story, and I haven't looked into them properly.

One more oddity: the best high-and-back bike has its steering axis tilted slightly *forward* (−4°), which no real bike does. I don't know yet whether that matters.

## A small lesson I learned again

The first version of `two_designs.py` used the "low and forward" design with its parameters rounded to two decimals, as the search had printed them. That bicycle was *never* stable. The real one was so close to the edge that rounding to the nearest centimetre and 10 g pushed it over. Fragility is worth checking before believing a result, so the script now uses exact values and runs the 5% nudge test.

## Caveats

Point-mass front frames, knife-edge wheels, no tyres, no friction, linear model (small wobbles only), and some designs are physically awkward (masses at 11 cm above the ground). The search space was invented by me and the ranges are arbitrary.
