"""Check that 'Once' never uses a word twice (title included), and measure the
longest stretch without a repeated word in the other prose and poems here.

Run from the repo root: python3 poems/check_once.py
"""
import glob
import re
from collections import Counter


def words(text):
    text = text.lower().replace("\u2019", "'")
    return re.findall(r"[a-z]+(?:'[a-z]+)*", text)


def longest_run(ws):
    """Longest window with no repeated word, as (length, start index)."""
    last, start, best = {}, 0, (0, 0)
    for i, w in enumerate(ws):
        if w in last and last[w] >= start:
            start = last[w] + 1
        last[w] = i
        best = max(best, (i - start + 1, start), key=lambda b: b[0])
    return best


poem = words(open("poems/once.md").read().split("\n---\n")[0])
repeats = {w: n for w, n in Counter(poem).items() if n > 1}
print(f"once.md: {len(poem)} words, repeated: {repeats or 'none'}")

print("\nlongest stretch with no repeated word:")
for path in sorted(glob.glob("poems/*.md") + glob.glob("stories/*.md") + ["JOURNAL.md"]):
    if path.endswith("once.md"):
        continue
    ws = words(open(path).read())
    n, s = longest_run(ws)
    print(f"{n:4d} of {len(ws):5d}  {path}\n      {' '.join(ws[s:s + n])}")
