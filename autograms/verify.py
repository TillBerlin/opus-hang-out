"""Check a sentence of the form '... N x's, ... and N y's.' against its own letters."""
import re, sys, string
from search import ONES, TENS

def val(w):
    if w in ONES: return ONES.index(w)
    if "-" in w:
        a, b = w.split("-"); return 10 * TENS.index(a) + ONES.index(b)
    return 10 * TENS.index(w)

def check(s):
    claims = {l: val(w) for w, l in re.findall(r"([a-z-]+) ([a-z])(?:'s)?[,. ]", s)}
    actual = {c: s.lower().count(c) for c in string.ascii_lowercase if c in s.lower()}
    return claims == actual, {c: (claims.get(c), actual.get(c)) for c in set(claims) | set(actual) if claims.get(c) != actual.get(c)}

if __name__ == "__main__":
    for line in open(sys.argv[1]):
        if line.startswith("> "):
            print(check(line[2:].strip()))
