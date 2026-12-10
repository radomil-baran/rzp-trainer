exec(open('/home/claude/htr/rec/d2c.py').read().split("print(collections.Counter(len(v)")[0])
import itertools
# D-key -> U-key map
dmap={}
for v in data.values():
    if len(v)==2:
        (u1,d1),(u2,d2)=sorted(v)
        dmap[d1]=u2; dmap[d2]=u1
print('dmap size',len(dmap))
Ukeys=sorted({k for v in data.values() for (u,d) in v for k in [u]}|set(dmap.values()))
Ukeys=sorted({k[1] for k in Ukeys})
print(len(Ukeys))
CL=['s','H','perp','par']
his={}
def put(t,r,c,vals):
    his[(t,r,c)]=sorted(vals)
for (r,c,v) in [('s','s',[6,7]),('s','par',[6,6]),('H','H',[9,9]),('H','perp',[8,9]),('perp','perp',[9,9]),('par','par',[6,7])]: put('ss',r,c,v)
for (r,c,v) in [('s','H',[6,7]),('s','perp',[7,8]),('H','s',[6,7]),('H','par',[7,8]),('perp','s',[7,8]),('perp','par',[6,7]),('par','H',[7,8]),('par','perp',[6,7])]: put('so',r,c,v)
for (r,c,v) in [('s','s',[9,9]),('s','par',[8,9]),('H','H',[8,9]),('H','perp',[8,8]),('perp','perp',[8,9]),('par','par',[9,9])]: put('oo',r,c,v)
def norm_sym(t,r,c):
    if t=='so': return (t,r,c)
    a,b=sorted([r,c],key=CL.index); return (t,a,b)
his={norm_sym(*k):v for k,v in his.items()}
sols=[]
for assign in itertools.product(range(4),repeat=len(Ukeys)):
    cls={k:CL[a] for k,a in zip(Ukeys,assign)}
    cell=collections.defaultdict(list); bad=False
    for cid,v in data.items():
        keys=set()
        for (u,d) in v:
            du=dmap[d]
            cu,cd=cls[u[1]],cls[du[1]]
            su,sd=u[0],d[0]
            if su==sd: k=norm_sym('ss' if su=='s' else 'oo',cu,cd)
            else: k=('so',cu,cd) if su=='s' else ('so',cd,cu)
            keys.add(k)
        if len(keys)>1: bad=True;break
        cell[keys.pop()].append(O[cid])
    if bad: continue
    if {k:sorted(v) for k,v in cell.items()}==his: sols.append(cls)
print(len(sols))
for s_ in sols[:4]: print(s_)
pickle.dump((sols,dmap),open('d2sols.pkl','wb'))
