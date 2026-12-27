"""Rebuild every sentence of 'The miller's cheese' from its meaning, using the
rules in the solution, and check that the puzzle page says the same.
Also check that the crime uses no root that the twelve examples don't show."""
import re
from pathlib import Path

HERE = Path(__file__).parent
ROOT = dict(goat="tobu", dog="ummo", cheese="keth", door="karin", child="milu",
            miller="orvan", house="horu", I="na",
            eat="pan", sleep="sholi", open="ture", chase="veson", take="mek")
ENDING = dict(saw="ka", traced="ti", told="shi")
VOICED = dict(ka="ga", ti="di", shi="zhi")


def noun(text):
    """'miller's goats' -> orvanra totobu"""
    out = []
    for w in text.split():
        if w == "my":
            out.append("nara")
        elif w.endswith("'s"):
            out.append(ROOT[w[:-2]] + "ra")
        else:
            many = w in ("goats", "doors", "children")
            r = ROOT[{"children": "child"}.get(w, w.rstrip("s") if many else w)]
            out.append(r[:2] + r if many else r)
    return " ".join(out)


def say(who, verb, how, what=None, where=None, no=False):
    end = ENDING[how]
    if ROOT[verb].endswith("n"):
        end = VOICED[end]
    parts = [noun(where) + "lo"] if where else []
    parts += [noun(what)] if what else []
    parts += [noun(who), ("ma" if no else "") + ROOT[verb] + end]
    s = " ".join(parts)
    return s[0].upper() + s[1:] + "."


examples = [
    say("goat", "eat", "saw", "cheese"), say("dog", "chase", "saw", "goat"),
    say("goat", "chase", "traced", "dog"), say("child", "open", "told", "door"),
    say("goat", "open", "traced", "door"), say("I", "sleep", "traced"),
    say("my child", "sleep", "saw"), say("I", "eat", "saw", "cheese", no=True),
    say("miller", "sleep", "told", where="house"),
    say("dog", "take", "traced", "miller's cheese"),
    say("goats", "eat", "traced", "cheese", no=True),
    say("I", "open", "saw", "doors"),
]
warm_a = say("children", "chase", "told", "miller's dog")
warm_b = say("children", "sleep", "saw", no=True)
warm_c = say("miller's goat", "take", "traced", "doors")
crime = {
    "The miller": [say("goat", "eat", "traced", "my cheese")],
    "The baker": [say("goat", "eat", "told", "miller's cheese")],
    "The shepherd": [say("my goat", "sleep", "saw", where="my house"),
                     say("child", "open", "saw", "miller's door")],
    "The child": [say("I", "sleep", "traced"), say("I", "open", "told", "miller's door")],
    "The ferryman": [say("I", "sleep", "saw"), say("child", "open", "told", "miller's door"),
                     say("goat", "eat", "told", "cheese")],
}

puzzle = (HERE / "village-01.md").read_text()
solution = (HERE / "village-01-solution.md").read_text()

table = re.findall(r"^\| \d+ \| (.*?) \|", puzzle, re.M)
assert table == examples, [(a, b) for a, b in zip(table, examples) if a != b]
assert f"*{warm_a}*" in puzzle
assert f"*{warm_b}*" in solution and f"*{warm_c}*" in solution
for who, lines in crime.items():
    found = re.search(rf"^- \*\*{who}[:,].*", puzzle, re.M).group()
    assert found.endswith(": " + " ".join(lines)) or found.endswith(":** " + " ".join(lines)), found

seen = " ".join(examples).lower()
used = " ".join([warm_a, warm_b, warm_c] + sum(crime.values(), [])).lower()
missing = [r for r in ROOT.values() if r in used and r not in seen]
assert not missing, missing
assert "zhi" not in seen and "zhi" in used
print("all sentences follow the rules; every root in the questions appears in the examples")
