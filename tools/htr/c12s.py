import os,sys,itertools,collections; os.chdir('/home/claude/htr/rec'); sys.path.insert(0,'.')
exec(open('c12.py').read().split("print('AUF'")[0])
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
T=lambda b,F,r:tri(b[F+str(r)],b[F+str(r+1)],b[F+str(r+2)])
PRED={'B':'B','H':'H','P':'P','p':'p','pair':'Pp','BH':'BH'}
feats=[]
for F in 'FRBL':
    for pn,ps in PRED.items(): feats.append((F,pn,ps))
# edge-edge comparisons within layer
E=[('F2','R2'),('F2','L2'),('F2','B2'),('R2','L2'),('R2','B2'),('L2','B2')]
def lay(b,f,r):
    if f[0]=='E': x,y=f[1]; dx=lambda n:n[0]+str(int(n[1])+r-1); return b[dx(x)]==b[dx(y)]
    return T(b,f[0],r) in f[2]
allf=feats+[('E',e) for e in E]
TWm=TW
def test(ids,fs,ordered=False):
    cell=collections.defaultdict(set)
    for i in ids:
        ks=set()
        for b in B[i]:
            u=tuple(lay(b,f,1) for f in fs); d=tuple(lay(b,f,7) for f in fs)
            ks.add((u,d) if ordered else tuple(sorted([u,d])))
        if len(ks)!=1: return None
        cell[ks.pop()].add(i)
    if all(len(v)==2 and TWm[min(v)]==max(v) for v in cell.values()): return len(cell)
    return None
for g in ('SOL','DIAG'):
    ids=grp[g]; print(g,len(ids))
    for k in (1,2,3):
        sols=[fs for fs in itertools.combinations(allf,k) if test(ids,fs)]
        if sols: print(k,len(sols)); [print('  ',[f[:2] for f in s]) for s in sols[:15]]; break
def rings(i):
    return {tuple(sorted([''.join(T(b,F,1) for F in 'FRBL'),''.join(T(b,F,7) for F in 'FRBL')])) for b in B[i]}
for i in sorted(B):
    if i<TW[i]: print(i,TW[i],LAB[i][:2],rings(i),rings(TW[i]))
