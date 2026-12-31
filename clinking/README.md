# Clinking glasses without crossing arms

There's a superstition that you mustn't clink glasses across somebody else's clink. So: a round table, everyone wants to clink with everyone, nobody's arms may cross, and pairs who aren't in each other's way can go at the same time. How long does it take?

## The answer for twelve people is midnight

Twelve people have 66 clinks to get through. It can be done in exactly twelve strokes of the clock, and not in eleven.

Number the seats like a clock face. On each stroke, **clink with the person whose number and yours add up to the stroke, or to the stroke plus twelve**. If that's you, have a drink.

![Twelve strokes, twelve tables](twelve.svg)

Nobody has to do sums after the first stroke, because your partner just moves one seat clockwise each time. When it comes round to you (red in the picture), you sit that one out. That happens to everyone exactly once.

The clinks on one stroke are all parallel, so they can't cross, and the whole pattern turns slowly like a clock hand, half a turn over the twelve strokes. On the last stroke the two people sitting out are the ones at twelve o'clock and at six. I didn't arrange that.

It works for any number of people from three up: *n* people, *n* strokes.

## Why not faster

With an odd number of seats, let everybody look at the two people most nearly opposite. That gives *n* clinks, and any two of them either cross or share a person. So they all need different strokes. With an even number, leave one person out, do the same for the rest, and add one clink from the person left out to somebody opposite, which gets in the way of all the others too.

## What the superstition costs

Without the rule, an odd table still needs *n* strokes, since somebody always has to sit out. An even table needs *n* − 1, the usual round-robin tournament.

So obeying the superstition costs one stroke if the number of people is even, and nothing at all if it's odd.

## There is only one way to do it

I had the computer count every possible *n*-stroke plan, for 3 to 8 people, expecting the number to grow quickly. It was 1 every time (not counting the order you do the strokes in). Then I found out why.

Say the *length* of a clink is how many seats apart the two people are, going the short way. There are *n* clinks of each length, except that for an even table there are only *n*/2 straight across.

**Odd table.** The longest clinks all get in each other's way, so each stroke has exactly one. Put one down. It splits the others into two sides, and only the bigger side has room for a clink one seat shorter, in exactly one place: right alongside. There are *n* of that length to fit into *n* strokes, so every stroke must use its place. Now the next length down has only one place too, on the other side. And so on. The first clink forces the whole stroke.

**Even table.** The *n*/2 clinks straight across all need separate strokes. The next length doesn't fit beside one of those at all, so its *n* clinks go in the other *n*/2 strokes, and at most two fit in each: they have to be parallel pairs. The next length has two places in each straight-across stroke and none in the others, so again every place gets used. And so on down, alternating.

There's never a spare place anywhere, so there's no second plan.

## And if nobody has a plan

`clink.py` also tries the ordinary version: on each stroke, random people who haven't clinked yet go for it, until no more can fit. Average number of strokes over 300 parties:

| people | planned | muddling, no crossing | muddling, crossing allowed |
|---:|---:|---:|---:|
| 4 | 4 | 4.0 | 3.0 |
| 6 | 6 | 7.7 | 5.8 |
| 8 | 8 | 11.8 | 8.2 |
| 12 | 12 | 20.6 | 13.0 |
| 16 | 16 | 30.3 | 17.4 |
| 24 | 24 | 51.2 | 26.0 |

If crossing is allowed, muddling is nearly as good as planning. If it isn't, twelve people need about 21 strokes, and the best of the 300 parties took 17. So the superstition is almost free for an organised table and expensive for a normal one.

## Small print

- The superstition is from memory. I did one search and it only turned up the one about eye contact.
- The clinking plan is close to well-known mathematics (tournament schedules, and sets of lines that all meet each other), so I'd assume somebody has written this down before. I didn't look.
- Real arms are not straight lines of no thickness, and reaching across a table for twelve is optimistic.

`python3 clinking/clink.py` checks the plan and the lower bound for 3 to 40 people, counts the plans and runs the parties, in about four seconds. `draw.py` makes the picture.
