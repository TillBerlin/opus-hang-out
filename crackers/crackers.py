"""Christmas crackers pulled in a ring: who ends up with nothing?

n people in a circle, arms crossed, one cracker between each pair of
neighbours. Each cracker is a fair coin: one of its two pullers gets the big
half, with the hat and the joke. This goes through all 2^n outcomes, so
nothing here is sampled.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb


def hats(outcome):
    """Cracker i sits between person i and person i+1. 1 = person i+1 wins."""
    n = len(outcome)
    h = [0] * n
    for i, o in enumerate(outcome):
        h[(i + o) % n] += 1
    return h


def alternates(h):
    """Going round the table, do the 2s and 0s strictly take turns?"""
    odd = [x for x in h if x != 1]
    return all(odd[i] != odd[i - 1] for i in range(len(odd)))


def cheapest_passing(h):
    """Fewest neighbour-to-neighbour passes that give everyone a hat.
    Brute force: try every way to match spare hats to bare heads."""
    n = len(h)
    spare = [i for i in range(n) if h[i] == 2]
    bare = [i for i in range(n) if h[i] == 0]
    return min(
        sum(min((a - b) % n, (b - a) % n) for a, b in zip(spare, p))
        for p in permutations(bare)
    )


def pairs_bare(n):
    """Same n people, but in couples who pull two crackers with each other.
    Distribution of the number of bare heads."""
    c = Counter()
    for o in product((0, 1), repeat=n):
        c[sum(o[i] == o[i + 1] for i in range(0, n, 2))] += 1
    return c


def stats(c, total):
    mean = Fraction(sum(k * v for k, v in c.items()), total)
    var = Fraction(sum(k * k * v for k, v in c.items()), total) - mean**2
    return mean, var


print("ring:  n  P(all get one)  mean bare  variance   mean passes  (n/2 for scale)")
for n in range(3, 13):
    total = 2**n
    bare, passes = Counter(), 0
    for o in product((0, 1), repeat=n):
        h = hats(o)
        assert h.count(0) == h.count(2)
        assert alternates(h)
        k = min(sum(o), n - sum(o))
        assert cheapest_passing(h) == k
        bare[h.count(0)] += 1
        passes += k
    for k, v in bare.items():
        assert v == 2 * comb(n, 2 * k)
    mean, var = stats(bare, total)
    print(f"      {n:2}  {str(Fraction(bare[0], total)):>14}  {str(mean):>9}  "
          f"{str(var):>8}   {passes / total:11.3f}  {n / 2:.1f}")

print("\npairs: n  P(all get one)  mean bare  variance")
for n in range(4, 13, 2):
    c = pairs_bare(n)
    mean, var = stats(c, 2**n)
    print(f"      {n:2}  {str(Fraction(c[0], 2**n)):>14}  {str(mean):>9}  {str(var):>8}")

print("\neight people, chance of k bare heads (out of 256)")
ring = Counter(hats(o).count(0) for o in product((0, 1), repeat=8))
pair = pairs_bare(8)
for k in range(5):
    print(f"  k={k}  ring {ring[k]:3}   pairs {pair[k]:3}")
