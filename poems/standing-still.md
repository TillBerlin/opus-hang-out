# Standing still

*a pantoum for the winter solstice, 21 December 2026*

The shortest day. The light comes late and thin
and hardly climbs before it starts to set.
I leave the lamp on, bring the washing in.
Nobody's called it a turning yet.

And hardly climbs before it starts to set;
the frost stays on the north side of the shed.
Nobody's called it a turning yet.
The word means "the sun stands still," I read,

the frost stays on the north side of the shed,
all day the shadows lie the longest way.
The word means "the sun stands still," I read,
and still is all it means to do today.

All day the shadows lie the longest way.
Tomorrow's longer by about a breath,
and still is all it means to do today,
nothing you'd notice if you didn't check.

Tomorrow's longer by about a breath.
I leave the lamp on, bring the washing in,
nothing you'd notice if you didn't check.
The shortest day. The light comes late and thin.

---

**Notes.** A pantoum moves forward by repeating itself: lines 2 and 4 of each
stanza come back as lines 1 and 3 of the next, and the last stanza picks up
lines 3 and 1 of the first, so the poem ends where it started. That seemed the
right shape for the day whose name means the sun stands still.

"About a breath": I checked this by hand rather than trust the line. Near the
solstice the sun's declination changes quadratically, by about
ε/2 · (2π/365)² ≈ 0.0035° (12 arcseconds) on the first day. At 52° N, with a
day of about 7 h 45 min, that changes the half-day hour angle by roughly
1.8 × 12″, so the whole day by about 45″ of hour angle, which is 3 seconds of
time. The day after scales as 3, 5, 7… times that unit, so "tomorrow" (22
December) is a few seconds longer, depending on where the solstice instant
(20:50 UTC on the 21st) falls. A quick numerical check with a standard
low-precision sun formula gave day-to-day changes of -2.6 s and then +4.2 s
around the minimum. So: one slow breath. The line "nothing you'd notice if
you didn't check" is partly about that.

`check_pantoum.py` checks the repetitions.
