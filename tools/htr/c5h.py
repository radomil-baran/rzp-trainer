exec(open('c5f.py').read().split("print('=== fit')")[0])
B1={i:Bs[(i,HOLD)] for i in sig}
OC={c['id']:c['o'] for c in cases}
hsU=lambda b:'s' if b['R1']==b['R2'] else 'o'
hsD=lambda b:'s' if b['L9']==b['L8'] else 'o'
def typ(b,L):
    if L=='U': bb=b['B2']==b['B3']; pp=b['L1']==b['L2']
    else: bb=b['B8']==b['B7']; pp=b['R9']==b['R8']
    return {(True,True):'s',(False,False):'H',(True,False):'perp',(False,True):'par'}[(bb,pp)]
CL=['s','H','perp','par']
cells=collections.defaultdict(set); bad=[]
for i in B1:
    ks=set()
    for b in B1[i]:
        u,d=typ(b,'U'),typ(b,'D'); hu,hd=hsU(b),hsD(b)
        t={'ss':'s/s','oo':'op/op'}.get(hu+hd if hu==hd else '','s/op')
        if hu==hd: k=(t,)+tuple(sorted([u,d],key=CL.index))
        else: k=(t,u,d) if hu=='s' else (t,d,u)
        ks.add(k)
    if len(ks)!=1: bad.append((i,ks))
    for k in ks: cells[k].add(i)
print('ambiguous',len(bad),bad[:3])
for k in sorted(cells): print(k,sorted((OC[i],i,TWm[i]) for i in cells[k]))
import itertools
ALL=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
def keyof(b):
    u,d=typ(b,'U'),typ(b,'D'); hu,hd=hsU(b),hsD(b)
    t={'ss':'s/s','oo':'op/op'}.get(hu+hd if hu==hd else '','s/op')
    if hu==hd: return (t,)+tuple(sorted([u,d],key=CL.index))
    return (t,u,d) if hu=='s' else (t,d,u)
hits=[]
for x,y in itertools.combinations(ALL,2):
    good=True
    for k,v in cells.items():
        sub=collections.defaultdict(list)
        for i in v:
            vals={b[x]==b[y] for b in B1[i] if keyof(b)==k}
            if len(vals)!=1: good=False;break
            sub[vals.pop()].append(i)
        if not good: break
        if not all(len(s)==2 and TWm[s[0]]==s[1] for s in sub.values()): good=False;break
    if good: hits.append((x,y))
print('extra',hits)
print('=== final')
fin=collections.defaultdict(list)
for k,v in cells.items():
    for i in v:
        e,={B1[i][j]['F1']==B1[i][j]['F3'] for j in range(len(B1[i])) if keyof(B1[i][j])==k}
        fin[k+('front corners '+('match' if e else 'differ'),)].append(i)
for x,y in [('R2','L8'),('R2','R8'),('L2','L8'),('F2','F8'),('B2','B8')]:
    ok=True
    for k,v in fin.items():
        vals=[{b[x]==b[y] for b in B1[i] if keyof(b)==k[:3]} for i in v]
        if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: ok=False;break
    print('auf',x,y,ok)
for k in sorted(fin): print(k,sorted((OC[i],i) for i in fin[k]))
tabs={'s/s':{},'s/op':{},'op/op':{}}; rc={}; rows={'s/s':[],'s/op':[],'op/op':[]}
for k,v in fin.items():
    t,a,b_,fc=k; r_=a+'|'+b_; col='2' if 'match' in fc else '1'
    if r_ not in rows[t]: rows[t].append(r_)
    for i in sorted(v,key=lambda i:OC[i]):
        bb=[b for b in B1[i] if keyof(b)==k[:3]][0]
        au='s' if bb['R2']!=bb['L8'] else 'o'
        tabs[t].setdefault(r_+'|'+col,[]).append({'n':'auf '+au,'c':[i]})
        rc[str(i)]=[f"half-strips {t} · {a}/{b_} · {col} · auf {au}",'system']
for t in tabs:
    for v in tabs[t].values(): assert len(v)==2 and v[0]['n']!=v[1]['n']
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(Pj))
out=[]
for t in ('s/s','s/op','op/op'):
    rs=sorted(rows[t]); cells2={k.rsplit('|',1)[0].replace('|',' / ')+'|'+k.rsplit('|',1)[1]:v for k,v in tabs[t].items()}
    out.append({'t':t,'rows':[r.replace('|',' / ') for r in rs],'cols':['1','2'],'cells':cells2})
    print(t,{k:[(OC[e['c'][0]],e['n']) for e in v] for k,v in cells2.items()})
R['shapes']['C5']={'full':True,'sys':'c5','tables':out}; R['rc'].update(rc)
json.dump(R,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written')
