exec(open('c4bt.py').read().split("items=[")[0])
import itertools
B1={i:Bs[(i,HOLD)] for i in one}
DM={f+str(i):f+str(i+6) for f in 'FRBL' for i in (1,2,3)}
hsU=lambda b:'s' if b['R1']==b['R2'] else 'o'
hsD=lambda b:'s' if b['R7']==b['R8'] else 'o'
grp=collections.defaultdict(list)
for i in one:
    v={(hsU(b),hsD(b)) for b in B1[i]}; assert len(v)==1; u,d=v.pop()
    grp[''.join(sorted(u+d))].append(i)
print({k:len(v) for k,v in grp.items()})
print('twins same group',all(any(TWm[i] in v for _ in [0]) for v in grp.values() for i in v))
ST=[f+str(i) for f in 'FRBL' for i in (1,2,3)]
PAIRS=list(itertools.combinations(ST,2))
def lay(b,L,feats):
    m=(lambda n:n) if L=='U' else (lambda n:DM[n])
    return tuple(b[m(x)]==b[m(y)] for x,y in feats)
def test(feats):
    for gk,ids in grp.items():
        cell=collections.defaultdict(set)
        for i in ids:
            ks=set()
            for b in B1[i]:
                u,d=lay(b,'U',feats),lay(b,'D',feats); hu,hd=hsU(b),hsD(b)
                if hu==hd: k=tuple(sorted([u,d]))
                else: k=(u,d) if hu=='s' else (d,u)
                ks.add(k)
            if len(ks)!=1: return False
            cell[ks.pop()].add(i)
        if not all(len(v)==2 and TWm[min(v)]==max(v) for v in cell.values()): return False
    return True
hits1=[p for p in PAIRS if test([p])]
print('single',hits1)
hits2=[]
for a,b_ in itertools.combinations(PAIRS,2):
    if test([a,b_]): hits2.append((a,b_))
print('double',len(hits2),hits2[:30])
want=[('B2','B3'),('L1','L2'),('B3','L1'),('F1','F3'),('B2','L2'),('F2','L2'),('F2','B2')]
print([h for h in hits2 if h[0] in want and h[1] in want])
print([h for h in hits2 if ('B3','L1') in h or ('B2','B3') in h or ('L1','L2') in h])
print('=== build')
def typ(b,L):
    m=(lambda n:n) if L=='U' else (lambda n:DM[n])
    bb=b[m('B2')]==b[m('B3')]; ll=b[m('L1')]==b[m('L2')]
    return {(True,True):'S',(False,False):'O',(True,False):'back',(False,True):'left'}[(bb,ll)]
TO=['S','back','left','O']
cells=collections.defaultdict(list)
for gk,ids in grp.items():
    for i in ids:
        b=B1[i][0]; u,d=typ(b,'U'),typ(b,'D'); hu,hd=hsU(b),hsD(b)
        if hu==hd: k=tuple(sorted([u,d],key=TO.index))
        else: k=(u,d) if hu=='s' else (d,u)
        cells[({'ss':'s/s','os':'s/op','oo':'op/op'}[gk],)+k].append(i)
for x,y in [('R2','R8'),('F2','F8'),('B2','B8'),('L2','L8'),('R1','R7'),('F3','F9')]:
    ok=all(len({b[x]==b[y] for b in B1[i]})==1 for v in cells.values() for i in v) and all(len({B1[i][0][x]==B1[i][0][y] for i in v})==2 for v in cells.values())
    print('auf',x,y,ok)
for k in sorted(cells): print(k,sorted((OC[i],i) for i in cells[k]))
NM={'S':'s','O':'H','back':'perp','left':'par'}
CL=['s','H','perp','par']
tabs={'s/s':{},'s/op':{},'op/op':{}}; rc={}
for k,v in cells.items():
    t,a,b_=k; r_,c_=NM[a],NM[b_]
    if t!='s/op': r_,c_=sorted([r_,c_],key=CL.index)
    for i in sorted(v,key=lambda i:OC[i]):
        au='s' if B1[i][0]['R2']==B1[i][0]['R8'] else 'o'
        tabs[t].setdefault(r_+'|'+c_,[]).append({'n':'auf '+au,'c':[i]}); rc[str(i)]=[f"half-strips {t} · {r_}/{c_} · auf {au}",'system']
for t in tabs: print(t,{k:[(OC[e['c'][0]],e['n']) for e in v] for k,v in tabs[t].items()})
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(Pj))
R['shapes']['C4']={'full':True,'sys':'c4','tables':[{'t':t,'pre':'half-strips ','rows':CL,'cols':CL,'cells':tabs[t],'full':t=='s/op'} for t in ('s/s','s/op','op/op')]}
R['rc'].update(rc); R['leg']['C4']=['podobnie jak D2/D7, najpierw półpaski od "desek" jako SS, so, oo, a potem kształty po przekątnej do pasków: sol, H, perp, par, przyrównujemy półpaski do przeciwległego rogu. auf krawędzie z półpasków.']
json.dump(R,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written')
