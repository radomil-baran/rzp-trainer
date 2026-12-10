# C18 recognition in the user's square system: rows = squares (UFR, DFR), cols = pairs (UBL+UL, DBL+DL), entry = F3 vs F9
import sys,json,collections
sys.path.insert(0,'/home/claude/htr/rec')
src=open('/home/claude/htr/rec/c18.py').read().split("for s in ['C18'")[0]; exec(src)
import numpy as np, pres as PR
r=open('/home/claude/htr/reduce.py').read(); exec(r[:r.index('PRES=')])
offU={'U1','U3','U4'}; offD={'D4','D7','D9'}
def ok(b): return all(b['U%d'%i]==('U%d'%i not in offU) for i in range(1,10)) and all(b['D%d'%i]==('D%d'%i not in offD) for i in range(1,10))
def sq(b,c,e1,e2):
    st=[b[c[0]]==b[e1], b[c[1]]==b[e2]]; return 'OMS'[sum(st)]+('' if sum(st)!=1 else ('F' if not st[0] else 'R'))
by={c['id']:c for c in cases}
K={}
for c in cases:
    if c['s']!='C18': continue
    ks=set()
    for p in PR.PRE:
        bb=PR.bits(state(c['setup']+' '+p))
        for g in PR.G:
            if round(np.linalg.det(g))<0: continue
            pm={n:PR.inv[tuple((2*(g@PR.P[n])).astype(int))] for n in PR.NAMES}
            b={pm[n]:v for n,v in bb.items()}
            if ok(b):
                ks.add((sq(b,('F3','R1'),'F2','R2'),sq(b,('F9','R7'),'F8','R8'),
                        ('S' if b['L1']==b['L2'] else 'O')+'/'+('S' if b['L7']==b['L8'] else 'O'),
                        'F3 = F9' if b['F3']==b['F9'] else 'F3 ≠ F9'))
    assert len(ks)==1,(c['id'],ks); K[c['id']]=ks.pop()
assert len(set(K.values()))==len(K)==40
ROW={('S','S'):'SS',('S','MF'):'SM',('S','MR'):'SM',('S','O'):'SO',
     ('MF','MR'):'MM perp',('MF','MF'):'MM par · front edges bad',('MR','MR'):'MM par · right edges bad',
     ('MF','O'):'MO',('MR','O'):'MO',('O','O'):'OO'}
rows=list(dict.fromkeys(ROW.values())); cols=['S/S','O/O','S/O','O/S']
# AUF twins inside a cell
def eq(a,b): return a.cp==b.cp and a.ep==b.ep and a.co==b.co and a.eo==b.eo
T={n:state(n) for n in ['U2','D2','U2 D2']}
def tr(a,sy):
    mv=a.split()
    for n in sy: mv=app(mv,n)
    return ' '.join(mv)
def twin(a,b):
    A=by[a]['m'][0]['a']
    for sy in SYMS:
        for p in ['','U2','D2','U2 D2']:
            S=state(by[b]['setup']+' '+p+' '+tr(A,sy))
            for n,t in T.items():
                if eq(S,t): return n
cells=collections.defaultdict(list); rc={}
grp=collections.defaultdict(list)
for i,(u,d,pr,f) in K.items(): grp[(u,d,pr)].append(i)
for (u,d,pr),ids in grp.items():
    assert len(ids)==2
    a,b=sorted(ids,key=lambda i:(O[i],i))
    TWS=json.load(open('/home/claude/rzp-trainer/data/htr_rec.json'))['tw']
    assert TWS[str(a)]==b and TWS[str(b)]==a
    for i in ids:
        f=K[i][3]; n=f"{f} · AUF twin of #{a if i==b else b}"
        cells[ROW[(u,d)]+'|'+pr].append({'n':n,'c':[i]})
        rc[str(i)]=[f"{ROW[(u,d)]} · pairs {pr} · {f}",'system']
tab={'full':True,'sys':'sq18','tables':[{'t':'squares UFR / DFR × pairs UBL+UL / DBL+DL','rows':rows,'cols':cols,'cells':dict(cells)}]}
p='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(p))
R['shapes']['C18']=tab; R['rc'].update(rc)
R['leg']['C18']=["Hold the cube so the two squares are at UFR and DFR (the off pieces are then UBL, UL, UBR on U and DBL, DL, DBR on D)."]
assert all(len(v)==2 for v in cells.values())
json.dump(R,open(p,'w'),ensure_ascii=False,separators=(',',':'))
for k,v in sorted(cells.items(),key=lambda x:(rows.index(x[0].split('|')[0]),x[0])): print(k,[(e['c'][0],O[e['c'][0]],e['n']) for e in v])
