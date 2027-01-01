"""Thaw on a strip: melt one square; a floe of one square drifts off.
Grundy values of a strip of n squares, and which opening moves win."""
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 20000
import numpy as np
g=np.zeros(N+1,dtype=np.int64)
for n in range(2,N+1):
    # leave a and n-1-a; lengths 0 and 1 are both worth nothing
    a=np.arange(0,(n-1)//2+1)
    s=np.zeros(1024,bool); s[g[a]^g[n-1-a]]=True
    g[n]=np.argmin(s)
print("first 60 values:",*g[:60])
z=[int(i) for i in np.flatnonzero(g==0) if i>0]
print("strips where the second player wins:",z)
print("largest value",g.max(),"at",int(g.argmax()))
for n in range(2,21):
    print(n,"win by melting square",[a+1 for a in range(n) if g[a]==g[n-1-a]] or "- (lost)")
# period check on the tail
t=g[N//2:]
print("periods below",N//4,"in second half:",[p for p in range(1,N//4) if (t[p:]==t[:-p]).all()][:3])
