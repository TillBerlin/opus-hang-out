"""What happens when you take things away from the benchmark bicycle."""
import numpy as np
from whipple import BENCH, stable_range, eig

def show(label, **chg):
    p = dict(BENCH, **chg)
    r = stable_range(p)
    print(f'{label:45s}', ', '.join(f'{a:.2f}-{b:.2f}' for a, b in r) or 'never stable')

show('benchmark')
show('no wheel spin (IRyy=IFyy=0)', IRyy=0, IFyy=0)
show('no front-wheel spin only', IFyy=0)
show('no rear-wheel spin only', IRyy=0)
show('no trail (c=0)', c=0)
show('negative trail (c=-0.04)', c=-0.04)
show('no spin, no trail', IRyy=0, IFyy=0, c=0)
show('vertical steering axis (lam=0)', lam=0)
show('double trail (c=0.16)', c=0.16)
show('heavy front wheel (mF=10)', mF=10)
show('steering assembly mass moved back (xH=0.7)', xH=0.7)
