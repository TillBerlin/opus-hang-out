"""Whom does the last person draw? Exact probabilities for big groups.

favour(n, k) = how many times more likely than fair the last person is to get
the person who drew k places before them. The guess to test: (k+1)/k.
"""
from collections import defaultdict

from hat import outcomes, restart, stuck


def favour(n, k):
    target = n - 1 - k
    # State: number of names in the hat that belong to people still waiting,
    # the last person included, the target not included. The target's name
    # must survive every draw except the last person's.
    state = {n - 1: 1.0}
    for i in range(n - 1):
        m = n - i
        waiting = n - i - (1 if i <= target else 0)
        new = defaultdict(float)
        for c, p in state.items():
            if i == target:
                branches = ((1, 1.0),)      # own name is in the hat for sure
            else:
                branches = ((1, c / waiting), (0, 1 - c / waiting))
            for own, q in branches:
                if q <= 0:
                    continue
                den = m - own
                rest = c if i == target else c - own
                safe = 0 if i == target else 1   # target's name must not go
                if rest:
                    new[rest - 1] += p * q * rest / den
                if den - rest - safe > 0:
                    new[rest] += p * q * (den - rest - safe) / den
        state = new
    return sum(state.values()) / (1 - stuck(n)) * (n - 1)


if __name__ == "__main__":
    n = 8
    d = restart(outcomes(n), n)
    for k in range(1, n):
        exact = float(sum(p for a, p in d.items() if a[-1] == n - 1 - k)) * (n - 1)
        assert abs(exact - favour(n, k)) < 1e-9, (k, exact, favour(n, k))
    print("agrees with full enumeration at n=8")
    print("k before last:      1     2     3     4     5")
    for n in (8, 20, 100, 1000):
        print(f"n={n:<5}        ", " ".join(f"{favour(n, k):.3f}" for k in range(1, 6)))
    print("(k+1)/k       ", " ".join(f"{(k + 1) / k:.3f}" for k in range(1, 6)))
    for n in range(3, 9):
        d = restart(outcomes(n), n)
        hi, lo = max(d.values()), min(d.values())
        tops = [a for a in d if d[a] == hi]
        lows = [a for a in d if d[a] == lo]
        assert tops == [(n - 1,) + tuple(range(n - 1))] and hi / lo == n - 1
        assert lows == [tuple(range(1, n)) + (0,)]
    print("n=3..8: likeliest = everyone draws the person before them (one ring),")
    print("        unlikeliest = the same ring backwards, ratio exactly n-1")
