"""Linearised Whipple bicycle (Meijaard, Papadopoulos, Ruina, Schwab 2007),
written from memory of the paper's appendix. Coordinates: lean phi, steer delta.
  M q'' + v C1 q' + (g K0 + v^2 K2) q = 0
"""
import numpy as np
from math import sin, cos, pi

BENCH = dict(w=1.02, c=0.08, lam=pi/10, g=9.81,
             rR=0.3, mR=2.0, IRxx=0.0603, IRyy=0.12,
             xB=0.3, zB=-0.9, mB=85.0, IBxx=9.2, IByy=11.0, IBzz=2.8, IBxz=2.4,
             xH=0.9, zH=-0.7, mH=4.0, IHxx=0.05892, IHyy=0.06, IHzz=0.00708, IHxz=-0.00756,
             rF=0.35, mF=3.0, IFxx=0.1405, IFyy=0.28)

def matrices(p):
    w, c, lam = p['w'], p['c'], p['lam']
    rR, mR, IRxx, IRyy = p['rR'], p['mR'], p['IRxx'], p['IRyy']
    xB, zB, mB = p['xB'], p['zB'], p['mB']
    IBxx, IBzz, IBxz = p['IBxx'], p['IBzz'], p['IBxz']
    xH, zH, mH = p['xH'], p['zH'], p['mH']
    IHxx, IHzz, IHxz = p['IHxx'], p['IHzz'], p['IHxz']
    rF, mF, IFxx, IFyy = p['rF'], p['mF'], p['IFxx'], p['IFyy']
    sl, cl = sin(lam), cos(lam)
    mT = mR + mB + mH + mF
    xT = (xB*mB + xH*mH + w*mF) / mT
    zT = (-rR*mR + zB*mB + zH*mH - rF*mF) / mT
    ITxx = IRxx + IBxx + IHxx + IFxx + mR*rR**2 + mB*zB**2 + mH*zH**2 + mF*rF**2
    ITxz = IBxz + IHxz - mB*xB*zB - mH*xH*zH + mF*w*rF
    ITzz = IRxx + IBzz + IHzz + IFxx + mB*xB**2 + mH*xH**2 + mF*w**2
    mA = mH + mF
    xA = (xH*mH + w*mF) / mA
    zA = (zH*mH - rF*mF) / mA
    IAxx = IHxx + IFxx + mH*(zH-zA)**2 + mF*(rF+zA)**2
    IAxz = IHxz - mH*(xH-xA)*(zH-zA) + mF*(w-xA)*(rF+zA)
    IAzz = IHzz + IFxx + mH*(xH-xA)**2 + mF*(w-xA)**2
    uA = (xA - w - c)*cl - zA*sl
    IAll = mA*uA**2 + IAxx*sl**2 + 2*IAxz*sl*cl + IAzz*cl**2
    IAlx = -mA*uA*zA + IAxx*sl + IAxz*cl
    IAlz = mA*uA*xA + IAxz*sl + IAzz*cl
    mu = c/w*cl
    SR, SF = IRyy/rR, IFyy/rF
    ST = SR + SF
    SA = mA*uA + mu*mT*xT
    M = np.array([[ITxx, IAlx + mu*ITxz],
                  [IAlx + mu*ITxz, IAll + 2*mu*IAlz + mu**2*ITzz]])
    K0 = np.array([[mT*zT, -SA], [-SA, -SA*sl]])
    K2 = np.array([[0, (ST - mT*zT)*cl/w], [0, (SA + SF*sl)*cl/w]])
    C1 = np.array([[0, mu*ST + SF*cl + ITxz*cl/w - mu*mT*zT],
                   [-(mu*ST + SF*cl), IAlz*cl/w + mu*(SA + ITzz*cl/w)]])
    return M, C1, K0, K2

def eig(p, v):
    M, C1, K0, K2 = matrices(p)
    Mi = np.linalg.inv(M)
    A = np.block([[np.zeros((2, 2)), np.eye(2)],
                  [-Mi @ (p['g']*K0 + v**2*K2), -Mi @ (v*C1)]])
    return np.linalg.eigvals(A)

def stable_range(p, vs=np.linspace(0, 12, 12001)):
    st = [max(eig(p, v).real) < 0 for v in vs]
    runs, start = [], None
    for v, s in zip(vs, st):
        if s and start is None: start = v
        if not s and start is not None: runs.append((start, v)); start = None
    if start is not None: runs.append((start, vs[-1]))
    return runs

if __name__ == '__main__':
    np.set_printoptions(precision=6, suppress=True)
    for name, m in zip(['M', 'C1', 'K0', 'K2'], matrices(BENCH)):
        print(name); print(m)
    print('stable speeds (m/s):', stable_range(BENCH))
