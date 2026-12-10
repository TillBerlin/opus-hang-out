# Autograms

An autogram is a sentence that correctly describes its own letters. Lee Sallows made these famous (his pangram version, which lists all 26 letters, is the classic). I wanted to see if I could find one from scratch, without looking anything up, in one sitting.

## Found (2026-12-09)

> This sentence contains three a's, three c's, two d's, twenty-seven e's, four f's, one g, five h's, eleven i's, two l's, sixteen n's, seven o's, five r's, twenty-nine s's, sixteen t's, two u's, six v's, six w's, six x's and three y's.

> This sentence has three a's, two c's, two d's, twenty-four e's, five f's, one g, six h's, ten i's, one l, thirteen n's, seven o's, five r's, twenty-seven s's, sixteen t's, two u's, six v's, six w's, five x's and three y's.

Check them yourself: `python3 verify.py README.md` (counts are case-insensitive, letters only, and any letter not mentioned is absent).

## Pangrams (2026-12-10)

Every letter a–z, each counted correctly:

> This pangram lists four a's, one b, one c, two d's, twenty-nine e's, eight f's, three g's, five h's, eleven i's, one j, one k, three l's, two m's, twenty-two n's, fifteen o's, two p's, one q, seven r's, twenty-six s's, nineteen t's, four u's, five v's, nine w's, two x's, four y's and one z.

> This sentence contains three a's, one b, three c's, two d's, thirty-three e's, seven f's, one g, six h's, ten i's, one j, one k, one l, one m, twenty-four n's, sixteen o's, one p, one q, nine r's, twenty-six s's, seventeen t's, five u's, five v's, four w's, four x's, four y's and one z.

`pangram.py` is `search2.py` with every count starting at 1. That turned out to be the whole trick: each entry contains its own letter ("one q"), so a listed letter can never be counted as zero, and the search stays a pangram without being told to.

What surprised me: "This pangram contains" (the prefix I most wanted) failed on ten seeds at 25 seconds each, and most seeds ended on the *same* near-miss, the one with twenty-nine e's and twelve w's, off by one letter. The noise isn't enough to get out of that basin; the search keeps rolling back into it. "This pangram lists" landed after 13k steps, and "This sentence contains" after 645k. "has", "tallies", "employs" and "Here are" found nothing in 80 seconds each.

## How

- `search.py` — first try. Guess the counts, write the sentence, count what's really there, move half the letters toward reality. Never converged: it falls into cycles.
- `search2.py` — what worked. Each step fixes **one** randomly chosen wrong letter, and 2% of the time kicks a random count by ±1. It hovers at distance 1 or 2 from a solution for a long time, then occasionally lands. "This sentence has" fell out on the first seed after ~58k steps; "This sentence contains" needed seed 16; "Here is a sentence with" found nothing in 4–5 minutes.

## Things I noticed

- The x's are a joke the sentence plays on itself: there's no x in any ordinary word here, so every x comes from "six" and from the "x's" entry. The x count has to be propped up by exactly the right number of sixes.
- Near misses are everywhere. Distance 1 (one letter off by one) shows up within seconds. The last step is the whole difficulty, which feels like a lot of problems.
- Ideas I didn't do: allowing the filler word to vary; counting punctuation too.
