"""Independent check: play out whole boards with no Grundy theory, only 'can I move to a lost position?'"""
from functools import lru_cache
def second_wins(R,C):
    nb=[[j for j in range(R*C) if abs(i//C-j//C)+abs(i%C-j%C)==1] for i in range(R*C)]
    def drift(s): return frozenset(i for i in s if any(j in s for j in nb[i]))
    @lru_cache(None)
    def win(s): return any(not win(drift(s-{i})) for i in s)
    return not win(drift(frozenset(range(R*C))))
for R,C in [(1,4),(1,6),(1,12),(1,15),(2,2),(2,3),(2,5),(2,7),(3,3),(3,4),(3,5)]:
    print(f"{R}x{C}", "second" if second_wins(R,C) else "first", "wins")
