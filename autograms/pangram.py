"""Pangram autograms: every letter a-z listed, each with its true count.

Same noisy one-letter-at-a-time search as search2.py. The only change is the
start: every count begins at 1. Because each entry contains its own letter
("one j", "two k's"), tally() can never return 0 for a listed letter, so once
everything starts at 1 the search stays a pangram by itself.
"""
import random, string, sys, time
from search import render, tally

def search(prefix, seed, seconds):
    rng = random.Random(seed)
    guess = {c: max(1, n) for c, n in tally(prefix).items()}
    best, end, i = (10**9, None), time.time() + seconds, 0
    while time.time() < end:
        i += 1
        s = render(prefix, guess)
        actual = tally(s)
        diff = [c for c in string.ascii_lowercase if actual[c] != guess[c]]
        if not diff: return i, s
        d = sum(abs(actual[c] - guess[c]) for c in diff)
        if d < best[0]: best = (d, s)
        c = rng.choice(diff)
        guess[c] = actual[c]
        if rng.random() < 0.02:
            c = rng.choice("acdefghilnorstuvwxy")
            guess[c] = max(1, guess[c] + rng.choice([-1, 1]))
    return None, best

if __name__ == "__main__":
    prefix, seeds, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    for seed in range(seeds):
        r = search(prefix, seed, secs)
        print(seed, r, flush=True)
        if r[0] is not None: break
