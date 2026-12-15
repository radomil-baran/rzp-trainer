import itertools,collections,json
src=open('c11f.py').read().split("c=Counter")[0]
src=src.replace("open('c11d.py').read().split(\"DM={\")[0]","open('c11d.py').read().split(\"DM={\")[0].replace(\"S='C11'\",\"S='C12'\").replace(\"p.startswith('101111000') and p[9:].startswith('000')\",\"p=='010010111010010111'\")")
exec(src)
LAB={}
for line in open('/tmp/c12map.txt'):
    if line.startswith("('"):
        k,v=line.split(') [',1); g,lab=eval(k+')'); 
        for i,n,a in eval('['+v): LAB[i]=(g,lab,a.split()[1])
grp={'SOL':[i for i in B if LAB[i][0]=='SOL'],'DIAG':[i for i in B if LAB[i][0]=='DIAG']}
print('strips ok', all((B[i][0]['B1']==B[i][0]['B3'])==(LAB[i][0]=='SOL') for i in B), 'or front', all((B[i][0]['F1']==B[i][0]['F3'])==(LAB[i][0]=='SOL') for i in B))
ALL=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
pairs=list(itertools.combinations(ALL,2))
def cons(ids,p): return all(len({b[p[0]]==b[p[1]] for b in B[i]})==1 for i in ids)
v=lambda i,p: B[i][0][p[0]]==B[i][0][p[1]]
def find(ids,target):
    return [p for p in pairs if cons(ids,p) and (all(v(i,p)==target(i) for i in ids) or all(v(i,p)!=target(i) for i in ids))]
print('AUF',find(list(B),lambda i:LAB[i][2]=='s')[:10])
D=grp['DIAG']
print('good',find(D,lambda i:LAB[i][1].startswith('good'))[:10])
# k count: find mirrored-ish pair p (top), q (bottom) with count
kc=lambda i:{'k1':2,'k2':0,'k3':1}[LAB[i][1].split('|')[1]]
C=[p for p in pairs if cons(D,p)]
res=[(p,q) for p,q in itertools.combinations(C,2) if all(v(i,p)+v(i,q)==kc(i) for i in D) or all(2-v(i,p)-v(i,q)==kc(i) for i in D)]
same=lambda p:(p[0][1] in '123')==(p[1][1] in '123')
print('k',len(res),[r for r in res if same(r[0]) and same(r[1])][:10], res[:6])
S_=grp['SOL']
bars=lambda i:LAB[i][1].split('|')[0].count('S')
C=[p for p in pairs if cons(S_,p)]
res=[(p,q) for p,q in itertools.combinations(C,2) if all(v(i,p)+v(i,q)==bars(i) for i in S_) or all(2-v(i,p)-v(i,q)==bars(i) for i in S_)]
print('bars',len(res),[r for r in res if same(r[0]) and same(r[1])][:10])
