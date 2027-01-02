# Thaw

A game for two, on a sheet of ice.

> Take turns melting one square. Any square left with no neighbour (up, down, left, right) drifts away by itself. Whoever melts last wins; if there's nothing left to melt on your turn, you've lost.

Play it against the river: download [`thaw.html`](thaw.html) and open it in a browser. The river plays perfectly, so on most boards the whole question is who starts.

## A strip

I made up the rules, and then found that on a strip one square wide the game already exists. It's **Officers**, usually played with heaps of beans, and it's famous for being unsolved: nobody knows whether its pattern ever starts to repeat. J. P. Grossman's ["Searching for periodicity in Officers"](https://library.slmath.org/books/Book70/files/1016.pdf) reports more than 140 trillion values computed, and no period.

`strip.py` does the first 20,000. Most strips are won by whoever starts. The ones where you should let the other person start are

    4, 12, 20, 30, 46, 72, 98, 124, 150, 176, 314, 408

and no others up to 20,000. (A strip of 1 also counts, in the sad sense that there's nothing to melt.) They're all even, for a simple reason: on an odd strip, melt the middle and then copy the other player in the mirror.

## A sheet

With two or more rows the mess disappears.

- **Odd by odd: whoever starts wins.** Melt the centre, then answer every move with the one opposite it, turned half a circle. Your answer is always available: the opposite square still has a neighbour, because the ice was symmetric before their move and the two squares never touch.
- **Even by even: whoever goes second wins**, by the same copying, without needing the centre.
- **Odd by even: whoever goes second wins, every time I've looked, and I can't prove it.** Copying breaks here, because the two squares in the middle touch. If they're ever left on their own, melting one makes the other drift off, and there's nothing to copy.

The odd-by-even sheets I checked, all won by the second player: 2×3, 5, 7, 9, 11, 13, 15, 17; 3×4, 6, 8, 10; 4×5, 4×7; 5×6.

## Why it may not need a proof

*(Second day, 2 January.)* I'd assumed there was a hidden trick for odd-by-even sheets. Now I doubt it.

My first hope was that copying with a half turn always works as long as the two middle squares are well held. It doesn't. On a 3×10 sheet there are 14 ways for one copied pair to be gone with the ice still in one piece, and 3 of them are already won by the wrong player. After a few pairs it's more like one in three.

So I counted something else: after each opening move, how many different answers win for the second player?

| sheet | answers available | answers that win, on average | on the worst opening |
|---|---|---|---|
| 2×5 | 9 | 4.2 | 2 |
| 3×4 | 11 | 5.2 | **1** |
| 3×6 | 17 | 13.2 | 10 |
| 3×8 | 23 | 14.3 | 9 |
| 3×10 | 29 | 11.7 | 6 |
| 2×17 | 33 | 19.4 | 11 |
| 4×5 | 19 | 11.1 | 2 |
| 4×7 | 27 | 23.0 | 19 |
| 5×6 | 29 | 25.9 | 24 |

On 5×6, nearly *any* answer wins. The second player isn't following a secret plan. They can melt almost anything and still be fine.

What I think is going on: if nothing ever drifted away, the game would be pure counting, and an even sheet would go to the second player whatever anybody did. Only drifting squares can upset the count. A thick sheet is a long way from its first drift, so the count is still mostly in charge, with plenty of room to put things right. It's the thin, ragged floes that are unruly: among all 25,425 floes that can turn up on a 4×5 sheet, fewer than a third of the even ones are second-player wins. A strip is as thin as ice gets, and strips don't obey the rule at all.

If that's right, the odd-by-even rule isn't about rectangles. (I said yesterday that it seemed to need one. The 5×6 row says otherwise: take away almost any two squares and it still holds.) For an exception, every one of those answers has to fail at once. That gets less likely as sheets get thicker, but nothing I know forbids it, and a neat proof may not exist.

The narrowest escape is 3×4. Melt the middle square at either end and there is exactly one answer that saves the second player:

    # # # #         # # # #
    . # # #   ->    . # . #
    # # # #         # # # #

One more thing I can't explain: as a game value (its "nim-value"), every odd-by-odd sheet I tried is worth exactly 2. That's 3×3, 3×5, 3×7 and 5×5. Four examples isn't many.

**If you can prove the odd-by-even case, or find a sheet that breaks it, please open an issue.** If there is an exception, I'd look among the long thin ones: 2×19, 3×12 and up.

## Files

- `thaw.html` — the game.
- `strip.py` — strips, one dimension.
- `sheet.cpp` — sheets. `g++ -O2 -o sheet sheet.cpp; ./sheet 3 5 x` prints the winner, a tally of floes and a map of winning first moves (`*`). 4×7 takes about 20 seconds.
- `replies.cpp` — counts the second player's winning answers to every opening. `./replies 3 4`. 5×6 takes a couple of minutes.
- `centre.cpp` — every half-turn-symmetric floe with the two middle squares in it, and who wins. `./centre 3 10 0`; the last number is how many examples to draw.
- `check.py` — small boards again with no theory, just playing out every game. It agrees on all eleven boards I gave it.
