exec(open('/home/claude/htr/rec/a2s.py').read().split("his={('SS','SS')")[0])
s='A2'
ids=[c['id'] for c in cases if c['s']==s]
cid0=ids[0]
for pm in symUD(s):
    nb={pm[n]:v for n,v in PS[cid0][0].items()}
    if udpat(nb)==SH[s]: sw=pm;break
UtoD={u:sw[u] for u in UR}
def v2(b,cd,L):
    m=(lambda n:n) if L=='U' else (lambda n:UtoD[n])
    if cd[0]=='abs': return b[m(cd[1])]
    return b[m(cd[1])]==b[m(cd[2])]
TW=pickle.load(open('twins.pkl','rb'))
def table(xc,yc,diag):
    cell=collections.defaultdict(list)
    for cid in ids:
        if not all(headl(b,UR)==(0 if diag else 4) for b in PS[cid]): continue
        ks=set()
        for b in PS[cid]:
            xu,xd,yu,yd=v2(b,xc,'U'),v2(b,xc,'D'),v2(b,yc,'U'),v2(b,yc,'D')
            T=lambda v:'1' if v else '0'
            row=''.join(sorted(T(xu)+T(xd)))
            col=(T(yu)+T(yd)) if (xu and not xd) else ((T(yd)+T(yu)) if (xd and not xu) else ''.join(sorted(T(yu)+T(yd))))
            ks.add((row,col))
        cell[tuple(sorted(ks))].append((O[cid],cid,TW[cid]))
    return cell
for k,v in sorted(table(('eq','F1','F2'),('eq','R2','B2'),False).items()): print(k,sorted(v))
his={('SS','SS'):[7,8],('SS','OO'):[8,9],('SS','SO'):[8,8],
     ('SO','SS'):[6,7],('SO','OO'):[6,7],('SO','SO'):[9,9],('SO','OS'):[9,9],
     ('OO','SS'):[9,9],('OO','OO'):[7,7],('OO','SO'):[8,9]}
hisn={k:sorted(v) for k,v in his.items()}
def ymk(e1,e2,ref):
    def f(b,L):
        m=(lambda n:n) if L=='U' else (lambda n:UtoD[n])
        a=b[m(e1)]==b[m(ref)]; c=b[m(e2)]==b[m(ref)] if e2 else a
        if a!=c: return 'X'
        return 'S' if a else 'O'
    return f
cands=[]
for ref in ['F1','F3','R1','R3','B1','B3','L1','L3','F2']:
    for e1,e2 in [('R2','L2'),('R2',None),('L2',None),('B2',None),('R2','B2'),('L2','B2')]:
        cands.append((e1,e2,ref))
for (e1,e2,ref) in cands:
    yf=ymk(e1,e2,ref)
    cell=collections.defaultdict(list); bad=False
    for cid in ids:
        if not all(headl(b,UR)==4 for b in PS[cid]): continue
        ks=set()
        for b in PS[cid]:
            xu='S' if v2(b,('eq','F1','F2'),'U') else 'O'; xd='S' if v2(b,('eq','F1','F2'),'D') else 'O'
            yu,yd=yf(b,'U'),yf(b,'D')
            if 'X' in (yu,yd): bad=True;break
            row=''.join(sorted(xu+xd,key='SO'.index))
            if xu!=xd: col=(yu+yd) if xu=='S' else (yd+yu)
            else: col=''.join(sorted(yu+yd,key='SO'.index))
            ks.add((row,col))
        if bad or len(ks)!=1: bad=True;break
        cell[ks.pop()].append(O[cid])
    if bad: continue
    res={k:sorted(v) for k,v in cell.items()}
    print(e1,e2,ref,'MATCH' if res==hisn else res)
print('=== DIAG search')
dhis={('d','k1'):[5,6],('d','k2'):[6,6],('d','k3'):[8,8],('z','k1'):[9,9],('z','k2'):[9,9],('z','k3'):[8,9]}
dhisn={k:sorted(v) for k,v in dhis.items()}
diag=[cid for cid in ids if all(headl(b,UR)==0 for b in PS[cid])]
pairsU=list(itertools.combinations(UR,2))
found=[]
for zx,zy in pairsU:
    for cx in UR:
        for cy in UR:
            for pol in (0,1):
                cell=collections.defaultdict(list); bad=False
                for cid in diag:
                    ks=set()
                    for b in PS[cid]:
                        zu=b[zx]==b[zy]; zd=b[UtoD[zx]]==b[UtoD[zy]]
                        k={0:'k1',2:'k2',1:'k3'}[zu+zd]
                        dd=(b[cx]==b[UtoD[cy]])^pol
                        ks.add(('d' if dd else 'z',k))
                    if len(ks)!=1: bad=True;break
                    cell[ks.pop()].append(O[cid])
                if bad: continue
                if {k:sorted(v) for k,v in cell.items()}==dhisn: found.append((zx,zy,cx,cy,pol))
print(len(found),found[:10])
print('=== DIAG search 2')
K=['F1','F2','F3','R1','R2','R3','L1','L2','L3','B1','B2','B3']
ep=list(itertools.combinations(K,2))
zc=[(a,) for a in ep]+[(a,b_) for a,b_ in itertools.combinations(ep,2)]
pres_d={cid:PS[cid] for cid in diag}
def zval(b,z,m):
    v=False
    for (x,y) in z:
        v^=(b[m(x)]==b[m(y)])
    return v
idm=lambda n:n; dm=lambda n:UtoD[n]
found=[]
for z in zc:
    zz=[ (x,) if False else x for x in z]
    for cx in K:
        for cy in K:
            cell=collections.defaultdict(list); bad=False
            for cid in diag:
                ks=set()
                for b in pres_d[cid]:
                    zu=zval(b,z,idm); zd=zval(b,z,dm)
                    k={0:'k1',2:'k2',1:'k3'}[zu+zd]
                    dd=(b[cx]==b[UtoD[cy]])
                    ks.add((dd,k))
                if len(ks)!=1: bad=True;break
                cell[ks.pop()].append(O[cid])
            if bad: continue
            for pol in (True,False):
                res={('d' if k[0]==pol else 'z',k[1]):sorted(v) for k,v in cell.items()}
                if res==dhisn: found.append((z,cx,cy,pol))
print(len(found)); print(found[:12])
