"""Second attempt: track how close we get, and nudge with noise when stuck."""
import random, string, sys
from search import render, tally

def dist(a, b): return sum(abs(a[c]-b[c]) for c in a)

def search(prefix, seed, steps):
    rng = random.Random(seed)
    guess = tally(prefix)
    best = (10**9, None)
    for i in range(steps):
        s = render(prefix, guess)
        actual = tally(s)
        d = dist(actual, guess)
        if d < best[0]: best = (d, s)
        if d == 0: return i, s
        diff = [c for c in string.ascii_lowercase if actual[c] != guess[c]]
        c = rng.choice(diff)
        guess[c] = actual[c]
        if rng.random() < 0.02:  # small kick
            c = rng.choice("aefghilnorstuvwx")
            guess[c] = max(0, guess[c] + rng.choice([-1, 1]))
    return None, best

if __name__ == "__main__":
    prefix = sys.argv[1]
    for seed in range(int(sys.argv[2])):
        r = search(prefix, seed, int(sys.argv[3]))
        print(seed, r, flush=True)
        if r[0] is not None: break
