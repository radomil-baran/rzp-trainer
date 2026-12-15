exec(open('c3.py').read().split("S='C3'")[0])
import numpy as np, itertools
S='C5'
OC={c['id']:c['o'] for c in cases}
TWm={int(k):v for k,v in json.load(open('/home/claude/rzp-trainer/data/htr_rec.json'))['tw'].items()}
# collect presentations per case with pattern counts
Bs=collections.defaultdict(list); pc=collections.Counter()
for c in [c for c in cases if c['s']==S]:
    for sy in SYMS:
        if 'm' in sy: continue
        for p in ['','U2','D2','U2 D2']:
            b=PR.bits(state(tr(c['setup'],sy)+' '+p)); pat=PR.udpat(b); pc[pat]+=1; Bs[(c['id'],pat)].append(b)
HOLD=[p for p in pc if p.startswith('000011101')][0]; print('hold',HOLD,pc.most_common(3))
# find rotation mapping U layer stickers to D layer stickers preserving hold pattern
names=PR.NAMES
def gmap(g): return {n:PR.inv[tuple((2*(g@PR.P[n])).astype(int))] for n in names}
U_=[f+str(i) for f in 'UFRBL' for i in range(1,10) if not (f=='U' and i==5)]
cands=[]
for g in PR.G:
    if round(np.linalg.det(g))<0: continue
    m=gmap(g)
    if all(m[n][0]=='D' for n in names if n[0]=='U'):
        # check pattern: U sticker n pattern == D image pattern
        t=dict(zip([f'U{i}' for i in range(1,10)]+['D7','D8','D9','D4','D5','D6','D1','D2','D3'],HOLD))
        if all(t[n]==t[m[n]] for n in [f'U{i}' for i in range(1,10)]): cands.append(m)
print('U->D maps',len(cands))
M={f+str(i):f+str(i+6) for f in 'FRBL' for i in (1,2,3)}
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
def ringL(b,m): return ''.join(tri(b[m(F+'1')],b[m(F+'2')],b[m(F+'3')]) for F in 'FRBL')
sig={}
for c in [c for c in cases if c['s']==S]:
    sig[c['id']]={(ringL(b,lambda n:n),ringL(b,lambda n:M[n])) for b in Bs[(c['id'],HOLD)]}
for i in sorted(sig,key=lambda i:OC[i])[:40]: print(i,OC[i],TWm[i],sorted(sig[i]))
print('=== fit')
one={i:next(iter(v)) for i,v in sig.items()}
assert all(len(v)==1 for v in sig.values())
hs=lambda r:'s' if r[1] in 'BP' else 'op'
par={}
def f(x):
    par.setdefault(x,x)
    while par[x]!=x: x=par[x]
    return x
for i,(u,d) in one.items():
    j=TWm[i]; u2,d2=one[j]
    par[f(('U',u))]=f(('U',u2)); par[f(('D',d))]=f(('D',d2))
comps=sorted({f(('U',u)) for u,d in one.values()}|{f(('D',d)) for u,d in one.values()})
print('components',len(comps))

for x in comps: print(x, sorted(k for k in par if f(k)==x))
