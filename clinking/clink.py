"""Everyone at a round table clinks with everyone, and no two arms may cross.

At each stroke the clinks must be disjoint pairs that don't cross.
Seats are 0..n-1 round the table.
"""
import random
from itertools import combinations


def clash(e, f):
    """True if two clinks share a person or cross."""
    if set(e) & set(f):
        return True
    (a, b), (c, d) = sorted(e), sorted(f)
    return (a < c < b) != (a < d < b)


def mirror(n):
    """Stroke s: seat i clinks with seat s - i (mod n)."""
    return [[(i, (s - i) % n) for i in range(n) if i < (s - i) % n]
            for s in range(1, n + 1)]


def mutually_clashing(n):
    """n clinks of which no two can share a stroke, so n strokes are needed."""
    m = n if n % 2 else n - 1            # star polygon on an odd number of seats
    k = (m - 1) // 2
    star = [tuple(sorted((i, (i + k) % m))) for i in range(m)]
    if n % 2 == 0:                       # last seat sits between m-1 and 0
        star += [e for e in ((i, n - 1) for i in range(m))
                 if all(clash(e, f) for f in star)][:1]
    return star


def count_plans(n):
    """How many ways to do it in n strokes, ignoring the order of strokes."""
    edges = sorted(combinations(range(n), 2),
                   key=lambda e: -min(e[1] - e[0], n - e[1] + e[0]))
    first = mutually_clashing(n)         # these must all be in different strokes
    strokes = [[e] for e in first]
    rest = [e for e in edges if e not in first]

    def go(left):
        if not left:
            return 1
        best = None
        for e in left:
            ok = [s for s in strokes if not any(clash(e, f) for f in s)]
            if best is None or len(ok) < len(best[1]):
                best = (e, ok)
                if len(ok) < 2:
                    break
        e, ok = best
        total = 0
        for s in ok:
            s.append(e)
            total += go([f for f in left if f != e])
            s.pop()
        return total
    return go(rest)


def muddle(n, rng, crossing_ok):
    """No plan: each stroke, eager random pairs who haven't clinked yet."""
    left = list(combinations(range(n), 2))
    strokes = 0
    while left:
        rng.shuffle(left)
        now = []
        for e in left:
            if crossing_ok:
                bad = any(set(e) & set(f) for f in now)
            else:
                bad = any(clash(e, f) for f in now)
            if not bad:
                now.append(e)
        left = [e for e in left if e not in now]
        strokes += 1
    return strokes


if __name__ == "__main__":
    for n in range(3, 41):
        plan = mirror(n)
        assert sorted(e for s in plan for e in s) == list(combinations(range(n), 2))
        assert not any(clash(e, f) for s in plan for e, f in combinations(s, 2))
        block = mutually_clashing(n)
        assert len(set(block)) == n
        assert all(clash(e, f) for e, f in combinations(block, 2))
    print("n = 3..40: mirror plan works in n strokes, and n are needed")

    for n in range(3, 9):
        print("plans in n strokes, n =", n, ":", count_plans(n), flush=True)

    rng = random.Random(2026)
    print("  n  planned  muddle(no crossing)  muddle(crossing ok)")
    for n in (4, 6, 8, 12, 16, 24):
        a = [muddle(n, rng, False) for _ in range(300)]
        b = [muddle(n, rng, True) for _ in range(300)]
        print(f"{n:3} {n:8} {sum(a)/300:12.1f} (best {min(a)}, worst {max(a)})"
              f" {sum(b)/300:12.1f}")
