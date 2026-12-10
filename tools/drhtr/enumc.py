import sys,re,json,pickle,collections
sys.path.insert(0,'/home/claude/cube')
from cube import *
src=open('/home/claude/htr/reduce.py').read()
exec(src[:src.index('PRES=')])
lj=open('/home/claude/rzp-trainer/logic.js').read()
LABS=json.loads(re.search(r'const LABS=(\[.*?\]);',lj).group(1))
LABC=re.search(r'const LABC="([A-Z]+)"',lj).group(1)
F8=[5040,720,120,24,6,2,1,1]
def pidx(p): return sum(sum(1 for j in range(i+1,8) if p[j]<p[i])*F8[i] for i in range(8))
# G96
G96=set(); fr=[C()]; G96.add(tuple(C().cp))
H=[state(m) for m in ['U2','D2','R2','L2','F2','B2']]
while fr:
    nf=[]
    for s in fr:
        for h in H:
            t=s*h; k=tuple(t.cp)
            if k not in G96: G96.add(k); nf.append(t)
    fr=nf
G96=[list(x) for x in G96]; print('G96',len(G96))
def ckey(s): return min(tuple(h[s.cp[i]] for i in range(8)) for h in G96)
def ekey(s): return tuple(i for i in range(8) if s.ep[i] in (1,3,5,7))
def key(s): return (ckey(s),ekey(s))
DRM=['U',"U'",'U2','D',"D'",'D2','R2','L2','F2','B2']
start=C(); seen={key(start):''}; fr=[(start,'')]
while fr:
    nf=[]
    for s,p in fr:
        for m in DRM:
            t=apply(s,m); k=key(t)
            if k not in seen: seen[k]=(p+' '+m).strip(); nf.append((t,seen[k]))
    fr=nf
print('cosets',len(seen))
TA={0,2,5,7}
def badc(s): return sum(1 for i in range(8) if (s.cp[i] in TA)!=(i in TA))
def bade(s): return sum(1 for i in (1,3,5,7) if s.ep[i] not in (1,3,5,7))*2
# symmetry classes
keys=list(seen); cls={}; reps=[]
for k in keys:
    if k in cls: continue
    p=seen[k]; orb=set()
    for sy in SYMS:
        mv=p.split()
        for n in sy: mv=app(mv,n)
        kk=key(state(' '.join(mv)))
        orb.add(kk)
    cid=len(reps); reps.append((k,p,len(orb)))
    for kk in orb: cls[kk]=cid
print('classes',len(reps))
out=[]
labs=collections.Counter()
for cid,(k,p,n) in enumerate(reps):
    s=state(p)
    # corner label invariance check over coset reps of the orbit not needed; use this rep
    lab=LABS[ord(LABC[pidx(s.cp)])-65]
    out.append(dict(id=cid,setup=p,n=n,clab=lab,bc=badc(s),be=bade(s),cp=s.cp,ep=s.ep))
    labs[(lab,bade(s))]+=1
pickle.dump(out,open('cases.pkl','wb'))
print(sorted(labs.items()))
