import sys,itertools,struct
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cube import *
MV=[f+s for f in 'UDRLFB' for s in ('',"'",'2')]
COMB={c:i for i,c in enumerate(itertools.combinations(range(12),4))}
INVC={i:c for c,i in COMB.items()}
def coc(co):
    v=0
    for i in range(7): v=v*3+co[i]
    return v
def cod(v):
    co=[]
    for i in range(7): co.append(v%3); v//=3
    co=co[::-1]; co.append((-sum(co))%3); return co
def eoc(eo):
    v=0
    for i in range(11): v=v*2+eo[i]
    return v
def eod(v):
    eo=[(v>>(10-i))&1 for i in range(11)]; eo.append(sum(eo)%2); return eo
def Ec(ep): return COMB[tuple(i for i in range(12) if ep[i]>=8)]
def Ed(i):
    pos=INVC[i]; ep=[0]*12; e=8; o=0
    for p in range(12):
        if p in pos: ep[p]=e; e+=1
        else: ep[p]=o; o+=1
    return ep
MCO=[[coc((C(None,cod(v))*M[m]).co) for m in MV] for v in range(2187)]
MEO=[[eoc((C(None,None,None,eod(v))*M[m]).eo) for m in MV] for v in range(2048)]
ME=[[Ec((C(None,None,Ed(v))*M[m]).ep) for m in MV] for v in range(495)]
with open('tables.bin','wb') as f:
    for T in (MCO,MEO,ME):
        for row in T: f.write(struct.pack('18H',*row))
print('E0',COMB[(8,9,10,11)])
# sanity: compose check
import random
s=' '.join(random.choice(MV) for _ in range(20)); X=state(s)
co=0;eo=0;e=COMB[(8,9,10,11)]
for m in s.split():
    j=MV.index(m); co=MCO[co][j]; eo=MEO[eo][j]; e=ME[e][j]
print(co==coc(X.co), eo==eoc(X.eo), e==Ec(X.ep))
