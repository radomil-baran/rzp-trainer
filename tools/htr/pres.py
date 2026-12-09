import sys,json,pickle,itertools,collections
sys.path.insert(0,'/home/claude/cube')
from cube import *
import numpy as np
FACES='URFDLB'
N={'U':(0,1,0),'D':(0,-1,0),'R':(1,0,0),'L':(-1,0,0),'F':(0,0,1),'B':(0,0,-1)}
def pos3(f,i):
    r,c=divmod(i-1,3); a=c-1; b=r-1
    if f=='U': return (a,1.5,b)
    if f=='D': return (a,-1.5,-b)
    if f=='F': return (a,-b,1.5)
    if f=='B': return (-a,-b,-1.5)
    if f=='R': return (1.5,-b,-a)
    if f=='L': return (-1.5,-b,a)
NAMES=[f+str(i) for f in FACES for i in range(1,10)]
P={n:np.array(pos3(n[0],int(n[1:]))) for n in NAMES}
inv={tuple((2*P[n]).astype(int)):n for n in NAMES}
Y=np.array([[0,0,-1],[0,1,0],[1,0,0]]) # some 90deg about y
X2=np.diag([1,-1,-1]); M=np.diag([-1,1,1])
G=[np.eye(3,dtype=int)]
gens=[Y,X2,M]
seen={G[0].tobytes()}
i=0
while i<len(G):
    for g in gens:
        h=(g@G[i]).astype(int)
        if h.tobytes() not in seen: seen.add(h.tobytes()); G.append(h)
    i+=1
assert len(G)==16
PERMS=[{n:inv[tuple((2*(g@P[n])).astype(int))] for n in NAMES} for g in G]
def bits(c):
    f=facelets(c)
    for x in 'URFDLB': f[x+'5']=x
    return {n:(f[n]==n[0]) for n in NAMES}
PRE=['','U2','D2','U2 D2']
def presentations(setup):
    out=[]
    for p in PRE:
        b=bits(state(setup+' '+p))
        for pm in PERMS:
            nb={pm[n]:v for n,v in b.items()}
            out.append(nb)
    return out
def udpat(b):
    U=''.join('1' if b['U%d'%i] else '0' for i in range(1,10))
    D=''.join('1' if b[n] else '0' for n in ['D7','D8','D9','D4','D5','D6','D1','D2','D3'])
    return U+D
UR=['F1','F2','F3','R1','R2','R3','B1','B2','B3','L1','L2','L3']
DR=['F7','F8','F9','R7','R8','R9','B7','B8','B9','L7','L8','L9']
ER=['F4','F6','R4','R6','B4','B6','L4','L6']
ring=lambda b,R:''.join('s' if b[n] else 'o' for n in R)
