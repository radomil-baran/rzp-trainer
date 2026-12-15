exec(open('c12t.py').read().split("lab=lambda")[0])
typ=lambda b: tri(b['R1'],b['R2'],b['R3']) in 'BH'
FF=[(f'{f}{r}',lambda b,f=f,r=r: tri(b[f+str(r)],b[f+str(r+1)],b[f+str(r+2)])) for f in 'FRBL' for r in (1,7)]
FF+=[(x+'='+y,lambda b,x=x,y=y:b[x]==b[y]) for x,y in pairs]
def cons(ids,fn): return all(len({fn(b) for b in B[i]})==1 for i in ids)
for g in ('SOL','DIAG'):
  for tv in (True,False):
    ids=[i for i in grp[g] if typ(B[i][0])==tv]
    C=[(n,fn) for n,fn in FF if cons(ids,fn) and len({fn(B[i][0]) for i in ids})>1]
    print(g,tv,len(C),[n for n,_ in C][:40])
    for k in (1,2,3):
        sols=[]
        for fs in itertools.combinations(C,k):
            keys={tuple(fn(B[i][0]) for n,fn in fs) for i in ids}
            if len(keys)==len(ids): sols.append([n for n,_ in fs])
        if sols:
            # prefer tri features, and same-face pairs
            sc=lambda s:sum(0 if '=' not in n else (1 if n[0]==n[3] else 3) for n in s)
            sols.sort(key=sc); print(g,tv,k,len(sols),sols[:10]); break
