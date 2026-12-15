exec(open('c6f.py').read().split("print('=== fit')")[0])
import itertools
OC={c['id']:c['o'] for c in cases}
B1={i:Bs[(i,HOLD)] for i in sig}
DM={f+str(i):f+str(i+6) for f in 'FRBL' for i in (1,2,3)}
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
def ringL(b,L):
    m=(lambda n:n) if L=='U' else (lambda n:DM[n])
    return ''.join(tri(b[m(F+'1')],b[m(F+'2')],b[m(F+'3')]) for F in 'FRBL')
def key(b,mode):
    u,d=ringL(b,'U'),ringL(b,'D')
    grp='SOL' if u[1] in 'BH' else 'DIAG'
    if mode=='RL': lu,ld=(u[1],u[3]),(d[1],d[3])
    elif mode=='R': lu,ld=(u[1],),(d[1],)
    elif mode=='RLs':  # R row of both layers and L row of both layers as faces
        return (grp,u[1]+d[1],u[3]+d[3])
    return (grp,)+tuple(sorted([lu,ld]))
for mode in ('RL','RLs'):
    cell=collections.defaultdict(set); bad=0
    for i in B1:
        ks={key(b,mode) for b in B1[i]}
        if len(ks)>1: bad+=1
        for k in ks: cell[k].add(i)
    print(mode,'inconsistent',bad,'cells',len(cell),collections.Counter(len(v) for v in cell.values()))
    for k in sorted(cell): print('  ',k,sorted((OC[i],i,TWm[i]) for i in cell[k]))
print('=== second level')
MAPS={'BP':set('BP'),'Bp':set('Bp')}
ALL=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
for mn,gs in MAPS.items():
    def key2(b):
        u,d=ringL(b,'U'),ringL(b,'D')
        grp='SOL' if u[1] in 'BH' else 'DIAG'
        a=[(u[1],u[3],u[0] in gs),(d[1],d[3],d[0] in gs)]
        return (grp,)+tuple(sorted(a))
    cell=collections.defaultdict(set); bad=0
    for i in B1:
        ks={key2(b) for b in B1[i]}
        if len(ks)>1: bad+=1
        for k in ks: cell[k].add(i)
    print(mn,'inconsistent',bad,'cells',len(cell),collections.Counter(len(v) for v in cell.values()))
    if bad==0 and max(len(v) for v in cell.values())<=2:
        fin=[]
        for x,y in itertools.combinations(ALL,2):
            ok=True
            for k,v in cell.items():
                if len(v)<2: continue
                vals=[{b[x]==b[y] for b in B1[i]} for i in v]
                if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: ok=False;break
            if ok: fin.append((x,y))
        print('  final checks',fin[:20])
        for k in sorted(cell): print('  ',k,sorted((OC[i],i,TWm[i]) for i in cell[k]))
print('=== F rows')
def rlk(u,d):
    a=tuple(sorted([(u[1],u[3]),(d[1],d[3])]))
    if u[1] in 'BH':
        return {(('B','B'),('B','B')):'R/L bars',(('H','H'),('H','H')):'R/L headlights'}.get(a,'R/L mixed')
    return 'R/L pairs '+('same' if a[0]==a[1] else 'crossed')
for mode in ('ordered','sorted'):
    cell=collections.defaultdict(set); bad=[]
    for i in B1:
        ks=set()
        for b in B1[i]:
            u,d=ringL(b,'U'),ringL(b,'D'); f=(u[0],d[0]) if mode=='ordered' else tuple(sorted([u[0],d[0]]))
            ks.add(('SOL' if u[1] in 'BH' else 'DIAG',rlk(u,d),f))
        if len(ks)>1: bad.append(i)
        for k in ks: cell[k].add(i)
    print(mode,'inconsistent',len(bad),'collisions',[ (k,v) for k,v in cell.items() if len(v)>1])
    if mode=='sorted':
        for k in sorted(cell): print('  ',k,[(OC[i],i) for i in cell[k]])
print('=== DIAG design')
def dkey(b):
    u,d=ringL(b,'U'),ringL(b,'D')
    typ='bars' if u[0] in 'BH' else 'pairs'
    same= u[0]==d[0]
    return (rlk(u,d),typ,'same' if same else 'mixed')
dg=[i for i in B1 if ringL(B1[i][0],'U')[1] not in 'BH']
cell=collections.defaultdict(set); bad=[]
for i in dg:
    ks={dkey(b) for b in B1[i]}
    if len(ks)>1: bad.append(i)
    for k in ks: cell[k].add(i)
print('inconsistent',bad)
for k in sorted(cell): print(k,[(OC[i],i) for i in cell[k]])
fin=[]
for x,y in itertools.combinations(ALL,2):
    ok=True
    for k,v in cell.items():
        if len(v)<2: continue
        vals=[{b[x]==b[y] for b in B1[i]} for i in v]
        if any(len(q)!=1 for q in vals) or len(v)!=len({frozenset(q) for q in vals}): ok=False;break
    if ok: fin.append((x,y))
print('extra',fin[:30])
print('=== SOL extra')
sl=[i for i in B1 if i not in dg]
def skey(b):
    u,d=ringL(b,'U'),ringL(b,'D'); return (rlk(u,d),tuple(sorted([u[0],d[0]])))
cs=collections.defaultdict(set)
for i in sl:
    for k in {skey(b) for b in B1[i]}: cs[k].add(i)
for x,y in itertools.combinations(ALL,2):
    ok=True
    for k,v in cs.items():
        if len(v)<2: continue
        vals=[{b[x]==b[y] for b in B1[i] if skey(b)==k} for i in v]
        if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: ok=False;break
    if ok: print(x,y,end='; ')
print()
for x,y in [('F2','L2'),('R2','B2'),('F2','R2')]:
    print(x,y,[(k,[(OC[i],{b[x]==b[y] for b in B1[i] if skey(b)==k}) for i in v]) for k,v in cs.items() if len(v)>1])
print('=== write')
FN={'B':'bar','H':'headl','P':'pair L','p':'pair R'}
def fcol(a,b_):
    if a in 'BH': return {'BB':'bar/bar','HH':'headl/headl'}.get(a+b_,'bar/headl')
    return {'PP':'pair L / L','pp':'pair R / R'}.get(a+b_,'pair L / R')
tabs={'SOL':{},'DIAG':{}}; rc={}
for i in B1:
    b=B1[i][0]; u,d=ringL(b,'U'),ringL(b,'D')
    if i in dg:
        r_,typ,sm=dkey(b); c_=('F bars ' if typ=='bars' else 'F pairs ')+sm; t='DIAG'
        need=len(cell[dkey(b)])>1
    else:
        r_=rlk(u,d); c_=fcol(*sorted([u[0],d[0]])); t='SOL'
        need=len(cs[skey(b)])>1
    n=('UF, UR solved to each other' if b['F2']==b['R2'] else 'UF, UR not') if need else ''
    tabs[t].setdefault(r_+'|'+c_,[]).append({'n':n,'c':[i]}); rc[str(i)]=[f"{t} · {r_} · F {c_}"+(' · '+n if n else ''),'system']
for t in tabs:
    for v in tabs[t].values(): v.sort(key=lambda e:(OC[e['c'][0]],e['n']))
print({t:{k:[(OC[e['c'][0]],e['n']) for e in v] for k,v in tabs[t].items()} for t in tabs})
import json
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; Rj=json.load(open(Pj))
Rj['shapes']['C6']={'full':True,'sys':'c6','tables':[
 {'t':'SOL (strips)','rows':['R/L bars','R/L headlights','R/L mixed'],'cols':['bar/bar','bar/headl','headl/headl','pair L / L','pair L / R','pair R / R'],'cells':tabs['SOL']},
 {'t':'DIAG (strips)','rows':['R/L pairs same','R/L pairs crossed'],'cols':['F bars same','F bars mixed','F pairs same','F pairs mixed'],'cells':tabs['DIAG']}]}
Rj['rc'].update(rc); json.dump(Rj,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written',len(rc))
