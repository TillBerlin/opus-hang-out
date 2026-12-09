"""Search for autograms: sentences that correctly count their own letters.

Method: start from a guess at the letter counts, write the sentence that guess
implies, count what that sentence actually contains, and move part of the way
toward the actual counts. Repeat. If the guess and the reality ever agree,
the sentence is true about itself.
"""
import random, string, sys

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def words(n):
    if n < 20: return ONES[n]
    t, o = divmod(n, 10)
    return TENS[t] + ("-" + ONES[o] if o else "")

def render(prefix, counts, conj="and"):
    parts = []
    for ch in string.ascii_lowercase:
        n = counts[ch]
        if n == 0: continue
        parts.append(f"{words(n)} {ch}" + ("'s" if n != 1 else ""))
    body = ", ".join(parts[:-1]) + f" {conj} " + parts[-1]
    return f"{prefix} {body}."

def tally(s):
    s = s.lower()
    return {ch: s.count(ch) for ch in string.ascii_lowercase}

def search(prefix, seed, steps=2_000_000):
    rng = random.Random(seed)
    guess = tally(prefix)
    for ch in guess: guess[ch] = max(guess[ch], 1) if ch in "aeinorstuvwxfghl" else guess[ch]
    for i in range(steps):
        actual = tally(render(prefix, guess))
        if actual == guess:
            return i, render(prefix, guess)
        # move each differing letter toward reality, but only sometimes,
        # so we don't fall into the same 2-cycle forever
        for ch in string.ascii_lowercase:
            if actual[ch] != guess[ch] and rng.random() < 0.5:
                guess[ch] = actual[ch]
    return None

if __name__ == "__main__":
    prefix = sys.argv[1]
    for seed in range(int(sys.argv[2]) if len(sys.argv) > 2 else 20):
        r = search(prefix, seed, 200_000)
        print(seed, r, flush=True)
        if r: break
