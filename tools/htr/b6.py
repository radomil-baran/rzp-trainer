import sys; sys.argv=['x','B6']
exec(open('hole.py').read().split("HIS={")[0])
HS={'SS|SS':(7,8,'s'),'SS|OO':(7,7,''),'SS|SO':(7,8,'s'),'SO|SS':(6,7,'o'),'SO|OO':(6,7,'s'),'SO|SO':(9,9,''),'SO|OS':(9,9,''),'OO|SS':(9,9,''),'OO|OO':(9,9,''),'OO|SO':(8,9,'s')}
sol=[cid for cid in ids if all(headl(b,UR)==4 for b in PS[cid])]
for cid in sorted(sol,key=lambda i:O[i]):
    print(cid,O[cid],'tw',TW[cid],{(ring(b,mU),ring(b,mD)) for b in PS[cid] if udpat(b)==SH[s]})
def key(b,i,j):
    ru,rd=ring(b,mU),ring(b,mD)
    X={'U':'S' if ru[i]=='B' else 'O','D':'S' if rd[i]=='B' else 'O'}
    Y={'U':'S' if ru[j]=='B' else 'O','D':'S' if rd[j]=='B' else 'O'}
    if X['U']!=X['D']:
        f='U' if X['U']=='S' else 'D'; o='D' if f=='U' else 'U'
        return 'SO|'+Y[f]+Y[o]
    return X['U']+X['D']+'|'+''.join(sorted(Y['U']+Y['D'],key='SO'.index))
for i in range(3):
    for j in range(3):
        if i==j: continue
        cell=collections.defaultdict(set)
        for cid in sol:
            for b in PS[cid]:
                if udpat(b)==SH[s]: cell[key(b,i,j)].add(cid)
        ok=all(sorted(O[c] for c in cell.get(k,[]))==[a,b_] for k,(a,b_,t) in HS.items())
        print(i,j,ok)
def key2(b):
    ru,rd=ring(b,mU),ring(b,mD)
    X={'U':'S' if ru[0]=='B' else 'O','D':'S' if rd[0]=='B' else 'O'}
    Y={'U':'S' if ru[1]==ru[2] else 'O','D':'S' if rd[1]==rd[2] else 'O'}
    if X['U']!=X['D']:
        f='U' if X['U']=='S' else 'D'; o='D' if f=='U' else 'U'
        return 'SO|'+Y[f]+Y[o]
    return X['U']+X['D']+'|'+''.join(sorted(Y['U']+Y['D'],key='SO'.index))
cell=collections.defaultdict(set)
for cid in sol:
    for b in PS[cid]:
        if udpat(b)==SH[s]: cell[key2(b)].add(cid)
for k in sorted(cell): print(k,sorted((O[c],c,TW[c]) for c in cell[k]),HS.get(k))
st=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
good=[]
for x_,y_ in itertools.combinations(st,2):
    ok=True
    for k,v in cell.items():
        v=sorted(v); vals=[{b[x_]==b[y_] for b in PS[c] if udpat(b)==SH[s] and key2(b)==k} for c in v]
        if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: ok=False;break
    if ok: good.append((x_,y_))
print(good)
tabs,rc=build(False)
sl={}; 
for cid in sol:
    bs=[b for b in PS[cid] if udpat(b)==SH[s]]
    ks={(key2(b),'=' if b['R2']==b['R8'] else '≠') for b in bs}; assert len(ks)==1
    k,a=ks.pop(); sl.setdefault(k,[]).append({'n':f'R2 {a} R8','c':[cid]})
    rc[str(cid)]=[f"SOL {k.replace('|','/')} · R2 {a} R8",'system']
for v in sl.values(): v.sort(key=lambda e:(O[e['c'][0]],e['n']))
P='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(P))
R['shapes']['B6']={'full':True,'sys':'b6','tables':[{'t':'SOL','rows':['SS','SO','OO'],'cols':['SS','OO','SO','OS'],'cells':sl},{'t':'DIAG','rows':['good','bad'],'cols':['k1','k2','k3'],'cells':tabs['DIAG']}]}
R['rc'].update(rc); json.dump(R,open(P,'w'),ensure_ascii=False,separators=(',',':')); print('written B6',{k:[(O[e['c'][0]],e['n']) for e in v] for k,v in sl.items()})
