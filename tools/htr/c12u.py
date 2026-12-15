exec(open('c12t.py').read().split("lab=lambda")[0])
typ=lambda b: tri(b['R1'],b['R2'],b['R3']) in 'BH'
def rows(b): return {f+str(r):tri(b[f+str(r)],b[f+str(r+1)],b[f+str(r+2)]) for f in 'FRBL' for r in (1,7)}
for g in ('SOL','DIAG'):
  for tv in (True,False):
    ids=[i for i in grp[g] if typ(B[i][0])==tv]
    print('==',g,'type1(bars/headl on R)' if tv else 'type2(pairs on R)',len(ids))
    for i in ids: print('  ',i,LAB[i][1],LAB[i][2],[' '.join(f"{k}:{v}" for k,v in rows(b).items()) for b in B[i][:1]])
