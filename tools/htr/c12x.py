exec(open('c12t.py').read().split("lab=lambda")[0])
typ=lambda b: tri(b['R1'],b['R2'],b['R3']) in 'BH'
UL={f+str(k):f+str(k) for f in 'FRBL' for k in (1,2,3)}
DL={}
for f,g_ in [('F','F'),('B','B'),('R','L'),('L','R')]:
    for k in (1,2,3): DL[f+str(k)]=g_+str(10-k)
names=list(UL)
LF=[]
for f in 'FRBL': LF.append((f+'row',lambda b,m,f=f: tri(b[m[f+'1']],b[m[f+'2']],b[m[f+'3']])))
for x,y in itertools.combinations(names,2): LF.append((x+'='+y,lambda b,m,x=x,y=y:b[m[x]]==b[m[y]]))
def key(i,fs,b):
    u=tuple(fn(b,UL) for _,fn in fs); d=tuple(fn(b,DL) for _,fn in fs)
    return tuple(sorted([u,d]))
def ok(ids,fs):
    cells={}
    for i in ids:
        ks={key(i,fs,b) for b in B[i]}
        if len(ks)!=1: return False
        k=ks.pop()
        if k in cells: return False
        cells[k]=i
    return True
res={}
for g in ('SOL','DIAG'):
  for tv in (True,False):
    ids=[i for i in grp[g] if typ(B[i][0])==tv]
    found=None
    for k in (1,2,3):
        sols=[[n for n,_ in fs] for fs in itertools.combinations(LF,k) if ok(ids,fs)]
        if sols:
            sc=lambda s:sum(0 if 'row' in n else 1 for n in s)
            sols.sort(key=sc); print(g,'bars' if tv else 'pairs',k,len(sols),sols[:15]); break
    else: print(g,tv,'none')
print('--- common, no type split')
G=[grp['SOL'],grp['DIAG']]
for k in (2,3):
    sols=[[n for n,_ in fs] for fs in itertools.combinations(LF,k) if all(ok(ids,fs) for ids in G)]
    if sols:
        sc=lambda s:sum(0 if 'row' in n else (1 if n[1]=='2' and n[4]=='2' else 2) for n in s)
        sols.sort(key=sc); print(k,len(sols),sols[:20]); break
print('--- common with type split')
G4=[[i for i in grp[g] if typ(B[i][0])==tv] for g in ('SOL','DIAG') for tv in (True,False)]
for k in (2,3):
    sols=[[n for n,_ in fs] for fs in itertools.combinations(LF,k) if all(ok(ids,fs) for ids in G4)]
    if sols:
        sc=lambda s:sum(0 if 'row' in n else (1 if n[1]=='2' and n[4]=='2' else 2) for n in s)
        sols.sort(key=sc); print(k,len(sols),sols[:20]); break
