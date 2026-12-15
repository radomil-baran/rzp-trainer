import os,sys,itertools,collections; os.chdir('/home/claude/htr/rec'); sys.path.insert(0,'.')
exec(open('c12.py').read().split("print('AUF'")[0])
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
F=[]
for f in 'FRBL':
    for r in (1,7):
        for nm,ps in [('B','B'),('H','H'),('P','P'),('p','p'),('pair','Pp'),('BH','BH'),('BP','BP'),('Bp','Bp')]:
            F.append((f'{f}{r}{nm}',lambda b,f=f,r=r,ps=ps: tri(b[f+str(r)],b[f+str(r+1)],b[f+str(r+2)]) in ps))
for x,y in pairs: F.append((x+'='+y,lambda b,x=x,y=y:b[x]==b[y]))
def cons(ids,fn): return all(len({fn(b) for b in B[i]})==1 for i in ids)
val=lambda i,fn:fn(B[i][0])
S_=grp['SOL'];D=grp['DIAG']
def search(ids,target,name):
    C=[(n,fn) for n,fn in F if cons(ids,fn)]
    one=[n for n,fn in C if all(val(i,fn)==target(i) for i in ids) or all(val(i,fn)!=target(i) for i in ids)]
    print(name,'single',one[:12])
    if not one:
        two=[(a[0],b[0]) for a,b in itertools.combinations(C,2) if all(val(i,a[1])+val(i,b[1])==target(i) for i in ids) or all(2-val(i,a[1])-val(i,b[1])==target(i) for i in ids)]
        print(name,'sum2',len(two),two[:12])
lab=lambda i:LAB[i][1]
search(S_,lambda i:lab(i).split('|')[0].count('S'),'Xcount')
search(S_,lambda i:lab(i).split('|')[1].count('S'),'Ycount')
search(D,lambda i:{'k1':2,'k2':0,'k3':1}[lab(i).split('|')[1]],'kcount')
search(D,lambda i:lab(i).startswith('good'),'good')
print('--- with type xor')
typ=lambda b: tri(b['R1'],b['R2'],b['R3']) in 'BH'
print('type cons',cons(list(B),typ), 'type vs auf',collections.Counter((typ(B[i][0]),LAB[i][2]) for i in B))
F2_=[(n+'^t',lambda b,fn=fn:fn(b)!=typ(b)) for n,fn in F]
F=F+F2_
search(S_,lambda i:lab(i).split('|')[0].count('S'),'Xcount')
search(S_,lambda i:lab(i).split('|')[1].count('S'),'Ycount')
search(D,lambda i:{'k1':2,'k2':0,'k3':1}[lab(i).split('|')[1]],'kcount')
search(D,lambda i:lab(i).startswith('good'),'good')
