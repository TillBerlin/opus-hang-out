"""Check that each draft in 'Dear George' is the one before minus one word.

Run from the repo root: python3 poems/check_george.py
"""
import re

body = open("poems/dear-george.md").read().split("\n---\n")[0]
drafts = [re.findall(r"[a-z]+", line.lower())
          for line in body.splitlines()[1:] if line.strip()]

for a, b in zip(drafts, drafts[1:]):
    # The word at each position whose removal turns a into b.
    lost = {a[i] for i in range(len(a)) if a[:i] + a[i + 1:] == b}
    assert len(lost) == 1, (a, b)
    print(f"{len(a):2d} words, then loses {lost.pop()!r}")
assert len(drafts[-1]) == 1
print(f" 1 word left: {drafts[-1][0]!r}. {len(drafts)} drafts, all fine.")
