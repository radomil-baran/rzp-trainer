exec(open('c12t.py').read().split("lab=lambda")[0])
typ=lambda b: tri(b['R1'],b['R2'],b['R3']) in 'BH'
RW=[f+str(r) for f in 'FRBL' for r in (1,7)]
tr_=lambda b,w:tri(b[w],b[w[0]+str(int(w[1])+1)],b[w[0]+str(int(w[1])+2)])
mg=lambda t:'P' if t in 'Pp' else t
FF=[]
for w in RW:
    FF.append((w+':bar',lambda b,w=w:tr_(b,w)=='B'))
    FF.append((w+':m',lambda b,w=w:mg(tr_(b,w))))
for w,v in itertools.combinations(RW,2):
    FF.append((w+'~'+v,lambda b,w=w,v=v:tr_(b,w)==tr_(b,v)))
    FF.append((w+'~m'+v,lambda b,w=w,v=v:mg(tr_(b,w))==mg(tr_(b,v))))
    FF.append((w+'^bar'+v,lambda b,w=w,v=v:(tr_(b,w)=='B')==(tr_(b,v)=='B')))
for grpn,ws in [('FB',['F1','F7','B1','B7']),('RL',['R1','R7','L1','L7']),('F',['F1','F7']),('B',['B1','B7']),('R',['R1','R7']),('L',['L1','L7']),('U',['F1','R1','B1','L1']),('D',['F7','R7','B7','L7'])]:
    for pn,pp in [('bar','B'),('H','H'),('pr','Pp')]:
        FF.append((grpn+'#'+pn,lambda b,ws=ws,pp=pp:sum(tr_(b,w) in pp for w in ws)))
FF+=[(x+'='+y,lambda b,x=x,y=y:b[x]==b[y]) for x,y in pairs]
Z={}
for f,g_ in [('F','F'),('B','B'),('R','L'),('L','R')]:
    for a,b_ in [(1,9),(2,8),(3,7),(7,3),(8,2),(9,1)]: Z[f+str(a)]=g_+str(b_)
done=set()
for x,y in pairs:
    zx,zy=Z[x],Z[y]; key=frozenset([frozenset([x,y]),frozenset([zx,zy])])
    if key in done: continue
    done.add(key)
    FF.append((f'#({x}={y}|{zx}={zy})',lambda b,x=x,y=y,zx=zx,zy=zy:(b[x]==b[y])+(b[zx]==b[zy])))
def cons(ids,fn): return all(len({fn(b) for b in B[i]})==1 for i in ids)
for g in ('SOL','DIAG'):
  for tv in (True,False):
    ids=[i for i in grp[g] if typ(B[i][0])==tv]
    C=[(n,fn) for n,fn in FF if cons(ids,fn) and len({fn(B[i][0]) for i in ids})>1]
    print(g,tv,len(C),[n for n,_ in C])
    for k in (1,2,3):
        sols=[]
        for fs in itertools.combinations(C,k):
            keys={tuple(fn(B[i][0]) for n,fn in fs) for i in ids}
            if len(keys)==len(ids): sols.append([n for n,_ in fs])
        if sols:
            sc=lambda s:sum(3 if '=' in n else 1 for n in s)
            sols.sort(key=sc); print(' k',k,len(sols),sols[:12]); break
print('ALL-feature separation')
for g in ('SOL','DIAG'):
  for tv in (True,False):
    ids=[i for i in grp[g] if typ(B[i][0])==tv]
    C=[(n,fn) for n,fn in FF if cons(ids,fn)]
    keys=collections.defaultdict(list)
    for i in ids: keys[tuple(fn(B[i][0]) for n,fn in C)].append(i)
    print(g,tv,[v for v in keys.values() if len(v)>1])
# raw: are presentations of distinct cases ever identical sticker-wise?
allp=collections.defaultdict(set)
for i in B:
    for b in B[i]: allp[tuple(sorted(b.items()))].add(i)
print('identical pres across cases',[v for v in allp.values() if len(v)>1][:5])
