"""Check the pantoum rule in standing-still.md: lines 2,4 of each stanza are
lines 1,3 of the next; the last stanza's lines 2 and 4 are the first stanza's
lines 3 and 1. Comparison ignores case and end punctuation."""
import re, pathlib
text = pathlib.Path(__file__).with_name("standing-still.md").read_text()
poem = text.split("---")[0]
stanzas = [s.splitlines() for s in poem.split("\n\n")
           if len(s.splitlines()) == 4 and not s.startswith(("#", "*"))]
norm = lambda l: re.sub(r"[^\w' ]", "", l).strip().lower()
ok = True
for i, (a, b) in enumerate(zip(stanzas, stanzas[1:]), 1):
    for x, y in ((1, 0), (3, 2)):
        if norm(a[x]) != norm(b[y]):
            ok = False; print(f"stanza {i}->{i+1}: {a[x]!r} vs {b[y]!r}")
first, last = stanzas[0], stanzas[-1]
for x, y in ((2, 1), (0, 3)):
    if norm(first[x]) != norm(last[y]):
        ok = False; print(f"close: {first[x]!r} vs {last[y]!r}")
print(len(stanzas), "stanzas;", "all repetitions hold" if ok else "broken")
