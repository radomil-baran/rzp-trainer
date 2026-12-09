exec(open('/home/claude/htr/rec/pres.py').read())
PS=pickle.load(open('ps.pkl','rb'))
d=json.load(open('/home/claude/rzp-trainer/data/htr.json'))
SH=d['shapes'];cases=d['cases']
def stype(t):
    a,b,c=t
    if a==b==c: return 'B'+a
    if a==c: return 'H'+a
    return ('P'+a) if a==b else ('p'+c)
FL={'P':'p','p':'P'}
def cyc(seq):
    best=None
    for rev in (0,1):
        s=[FL.get(x[0],x[0])+x[1] for x in seq[::-1]] if rev else seq
        for k in range(4):
            t=tuple(s[k:]+s[:k])
            if best is None or t<best: best=t
    return best
def layer(r):
    seq=[stype(r[3*k:3*k+3]) for k in range(4)]
    full=cyc(seq)
    typ=min(''.join(x[0] for x in cyc([x for x in seq])) ,key=len)
    # coarse type canonical (ignore colours)
    best=None
    for rev in (0,1):
        s=[FL.get(x[0],x[0]) for x in seq[::-1]] if rev else [x[0] for x in seq]
        for k in range(4):
            t=''.join(s[k:]+s[:k])
            if best is None or t<best: best=t
    col=''.join(sorted(x[1] for x in seq))   # colour multiset
    return best,col,full
def cross(b):
    u=ring(b,UR); dd=ring(b,DR)
    same=sum(1 for k in range(4) if u[3*k:3*k+3]==dd[3*k:3*k+3])
    return same
def efeat(b): return ring(b,ER).count('s')
def feats(b):
    U=layer(ring(b,UR)); D=layer(ring(b,DR))
    return dict(t=(U[0],D[0]),c=(U[1],D[1]),x=cross(b),e=efeat(b),full=(U[2],D[2]))
F={}
for c in cases:
    vals=[feats(b) for b in PS[c['id']]]
    # pick canonical presentation: min over (t,c,x,e)
    v=min(vals,key=lambda v:(v['t'],v['c'],v['x'],v['e']))
    F[c['id']]=v
pickle.dump(F,open('F.pkl','wb'))
by=collections.defaultdict(list)
for c in cases: by[c['s']].append(c)
for s in sorted(by,key=lambda s:(s[0],int(s[1:]))):
    cs=by[s]; out=[]
    for keys in [('t',),('t','c'),('t','c','x'),('t','c','x','e'),('t','c','e')]:
        cell=collections.defaultdict(list)
        for c in cs: cell[tuple(F[c['id']][k] for k in keys)].append(c['o'])
        out.append(f"{'+'.join(keys)}:{len(cell)}/{max(len(v) for v in cell.values())}")
    print(s,len(cs),' '.join(out))
