"""Secret Santa from a hat, computed exactly (fractions, no simulation).

People 0..n-1 draw in order. If you draw yourself you draw again among the
other names. Only the last person can be stuck. Then either
  restart: everybody starts over, or
  swap:    the last person swaps with a random earlier person.
"""
import sys
from collections import defaultdict
from fractions import Fraction as F
from math import log


def outcomes(n):
    """{assignment: probability}; the assignment may leave the last person stuck."""
    out = {}

    def go(i, left, got, p):
        if i == n:
            out[got] = p
            return
        ok = [x for x in left if x != i] or left  # only the last can be forced
        for x in ok:
            go(i + 1, tuple(y for y in left if y != x), got + (x,), p / len(ok))

    go(0, tuple(range(n)), (), F(1))
    return out


def restart(raw, n):
    good = {a: p for a, p in raw.items() if a[-1] != n - 1}
    total = sum(good.values())
    return {a: p / total for a, p in good.items()}


def swap(raw, n):
    out = defaultdict(F)
    for a, p in raw.items():
        if a[-1] != n - 1:
            out[a] += p
        else:
            for k in range(n - 1):
                b = list(a)
                b[k], b[-1] = b[-1], b[k]
                out[tuple(b)] += p / (n - 1)
    return dict(out)


def stuck(n):
    """P(last person stuck), by tracking only how many people still to draw
    (other than the last) have their own name still in the hat."""
    # State: number of names in the hat that belong to people who haven't drawn,
    # not counting the last person, whose name we require to survive.
    state = {n - 1: 1.0}
    for i in range(n - 1):
        m = n - i              # names in the hat
        waiting = n - 1 - i    # people still to draw, not counting the last
        new = defaultdict(float)
        for k, p in state.items():
            # is the drawer's own name still in the hat? By symmetry k/waiting,
            # since every waiting person's name has been treated alike so far.
            for own, q in ((1, k / waiting), (0, 1 - k / waiting)):
                if q <= 0:
                    continue
                rest = k - own             # names of other waiting people
                den = m - own
                new[rest - 1] += p * q * rest / den if rest else 0
                new[rest] += p * q * (den - rest - 1) / den   # -1: last's name
        state = new
    return sum(state.values())


def report(name, d, n):
    u = F(1, len(d))
    tv = sum(abs(p - u) for p in d.values()) / 2
    print(f"  {name}: distance from fair {float(tv):.4f}; "
          f"likeliest/unlikeliest = {float(max(d.values()) / min(d.values())):.2f}")
    m = [[sum(p for a, p in d.items() if a[i] == j) for j in range(n)] for i in range(n)]
    return m


if __name__ == "__main__":
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for n in range(3, top + 1):
        raw = outcomes(n)
        s = sum(p for a, p in raw.items() if a[-1] == n - 1)
        assert abs(float(s) - stuck(n)) < 1e-12
        print(f"n={n}: last person stuck {s} = {float(s):.4f}")
        for name, f in (("restart", restart), ("swap", swap)):
            d = f(raw, n)
            m = report(name, d, n)
            if n in (6, top):
                print("    P(row draws column) x (n-1); 1.00 is fair")
                for r in m:
                    print("    ", " ".join(f"{float(x * (n - 1)):.2f}" if x else "  . " for x in r))
            if n == 4:
                for a, p in sorted(d.items(), key=lambda t: -t[1]):
                    print("    ", "".join("ABCD"[x] for x in a), p)
    print("\nstuck, larger groups")
    for n in (10, 20, 30, 100, 1000):
        s = stuck(n)
        print(f"  n={n}: {s:.5f}   n*p={n * s:.4f}   (1-n*p)*n={(1 - n * s) * n:.3f}   ln n={log(n):.3f}")
