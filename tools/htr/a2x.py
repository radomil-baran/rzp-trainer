exec(open('/home/claude/htr/rec/a2sys.py').read().split("his={('SOL','SS','SS')")[0])
exec(open('/home/claude/htr/rec/a2sys.py').read().split("for a in [\"L2 R2 F2 L2 B2\"")[0].split("ex=[(\"L U2 B2 F2 D2 R L2\"")[0].split("cell=collections.defaultdict(list)\nfor cid in ids:")[0].split("def a2feat_b")[0])
Up=['F1','F2','F3','R1','R3','B1','B3','L1','L3']; Dp=['R2','B2','L2']
rel=[(x,y) for x,y in itertools.combinations(Up,2)]+[(x,y) for x,y in itertools.combinations(Dp,2)]
zc=[(r,) for r in rel]+[(r1,r2) for r1,r2 in itertools.combinations(rel,2)]
diag=[cid for cid in ids if all(headl(b,UR)==0 for b in PS[cid])]
want={586:('good','k1'),591:('good','k1'),579:('good','k2'),594:('good','k2')}
dh={('good','k1'):[5,6],('good','k2'):[6,6],('good','k3'):[8,8],('bad','k1'):[9,9],('bad','k2'):[9,9],('bad','k3'):[8,9]}
def zv(b,z,m):
    v=False
    for x,y in z: v^=(b[m(x)]==b[m(y)])
    return v
idm=lambda n:n; dm=lambda n:UtoD[n]
found=[]
for z in zc:
  for xp in rel:
    cell=collections.defaultdict(list); bad=False; lab={}
    for cid in diag:
        ks=set()
        for b in PS[cid]:
            zu=zv(b,z,idm); zd=zv(b,z,dm)
            dd=(b[xp[0]]==b[xp[1]])==(b[UtoD[xp[0]]]==b[UtoD[xp[1]]])
            ks.add((dd,zu+zd))
        if len(ks)!=1: bad=True;break
        k=ks.pop(); lab[cid]=k; cell[k].append(O[cid])
    if bad: continue
    for pol in (True,False):
        for km in ({2:'k2',0:'k1',1:'k3'},{0:'k2',2:'k1',1:'k3'}):
            res={(('good' if k[0]==pol else 'bad'),km[k[1]]):sorted(v) for k,v in cell.items()}
            if res=={k:sorted(v) for k,v in dh.items()}:
                if all((('good' if lab[c][0]==pol else 'bad'),km[lab[c][1]])==w for c,w in want.items()):
                    found.append((z,xp,pol,km[2]))
print(len(found)); 
for f_ in found[:15]: print(f_)
