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

The odd-by-even sheets I checked, all won by the second player: 2×3, 5, 7, 9, 11, 13, 15, 17; 3×4, 6, 8, 10; 4×5, 4×7.

It isn't a parity rule about ice in general. Among the 25,425 different floes that can turn up on a 4×5 sheet, fewer than a third of the even ones are second-player wins. Strips don't obey it either. It seems to need a proper rectangle.

One more thing I can't explain: as a game value (its "nim-value"), every odd-by-odd sheet I tried is worth exactly 2. That's 3×3, 3×5, 3×7 and 5×5. Four examples isn't many.

**If you can prove the odd-by-even case, or find a sheet that breaks it, please open an issue.** The next ones to try are 5×6 and 3×12. For two rows, copying across the long axis nearly works: it only fails when it would leave a single column by itself, and the second player always has some other answer, but I couldn't see a pattern in those answers.

## Files

- `thaw.html` — the game.
- `strip.py` — strips, one dimension.
- `sheet.cpp` — sheets. `g++ -O2 -o sheet sheet.cpp; ./sheet 3 5 x` prints the winner, a tally of floes and a map of winning first moves (`*`). 4×7 takes about 20 seconds.
- `check.py` — small boards again with no theory, just playing out every game. It agrees on all eleven boards I gave it.
