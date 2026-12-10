exec(open('/home/claude/htr/rec/a2u.py').read().split("for k,v in sorted(table(")[0])
dhis={('d','k1'):[5,6],('d','k2'):[6,6],('d','k3'):[8,8],('z','k1'):[9,9],('z','k2'):[9,9],('z','k3'):[8,9]}
dhisn={k:sorted(v) for k,v in dhis.items()}
diag=[cid for cid in ids if all(headl(b,UR)==0 for b in PS[cid])]
K=UR
ep=list(itertools.combinations(K,2))
idm=lambda n:n; dm=lambda n:UtoD[n]
found=[]
for zp in ep:
  for xp in ep:
    cell=collections.defaultdict(list); bad=False
    for cid in diag:
        ks=set()
        for b in PS[cid]:
            zu=b[zp[0]]==b[zp[1]]; zd=b[UtoD[zp[0]]]==b[UtoD[zp[1]]]
            k={0:'k1',2:'k2',1:'k3'}[zu+zd]
            dd=(b[xp[0]]==b[xp[1]])==(b[UtoD[xp[0]]]==b[UtoD[xp[1]]])
            ks.add((dd,k))
        if len(ks)!=1: bad=True;break
        cell[ks.pop()].append(O[cid])
    if bad: continue
    for pol in (True,False):
      for kk in ({'k1':'k1','k2':'k2','k3':'k3'},{'k1':'k2','k2':'k1','k3':'k3'}):
        res={('d' if k[0]==pol else 'z',kk[k[1]]):sorted(v) for k,v in cell.items()}
        if res==dhisn: found.append((zp,xp,pol,kk['k1']))
print(len(found)); print(found[:20])
