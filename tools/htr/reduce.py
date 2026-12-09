import pickle,collections
sols=pickle.load(open('/home/claude/htr/sols.pkl','rb'))
FM={'y':{'U':'U','D':'D','F':'L','L':'B','B':'R','R':'F'},
    'x2':{'U':'D','D':'U','F':'B','B':'F','R':'R','L':'L'},
    'm':{'R':'L','L':'R','U':'U','D':'D','F':'F','B':'B'}}
def inv_dir(m): return m if m.endswith('2') else (m[0] if m.endswith("'") else m+"'")
def app(mv,n): return [ (inv_dir(FM[n][m[0]]+m[1:]) if n=='m' else FM[n][m[0]]+m[1:]) for m in mv]
SYMS=[]
for a in range(4):
    for b in range(2):
        for c in range(2):
            SYMS.append(['y']*a+['x2']*b+['m']*c)
OPP={'U':'D','D':'U','R':'L','L':'R','F':'B','B':'F'}; ORD={'U':0,'D':1,'R':0,'L':1,'F':0,'B':1}
PRES=['','U2','D2','U2 D2']
def canon(t):
    t=list(t); ch=True
    while ch:
        ch=False
        for i in range(len(t)-1):
            x,y=t[i],t[i+1]
            if OPP[x[0]]==y[0] and ORD[x[0]]>ORD[y[0]]: t[i],t[i+1]=y,x; ch=True
    return t
def norm(pre,alg):
    full=(PRES[pre].split() if pre else [])+alg
    u=d=0; i=0
    # absorb leading U2/D2 (in any order) into pre
    while i<len(full) and full[i] in ('U2','D2'):
        if full[i]=='U2': u^=1
        else: d^=1
        i+=1
    rest=full[i:]
    return (u+2*d, ' '.join(canon(rest)))
FR={'U':0,'R':1,'F':2,'D':3,'L':4,'B':5}
def score(p,a):
    t=a.split()
    return (p!=0, sum(1 for m in t if not m.endswith('2')), [FR[m[0]] for m in t], a)
def reduce_case(v):
    o=min(L for _,L,_ in v)
    items=set()
    for p,L,a in v:
        t=a.split()
        if t and t[0] in ('U2','D2'): continue          # dominated by pre
        if len(t)>=2 and set(t[-2:])=={'U2','D2'}: continue  # final U2 D2 is free
        items.add((p,a,L))
    keyset={(p,a) for p,a,L in items}
    par={k:k for k in keyset}
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for p,a in keyset:
        for s in SYMS:
            mv=a.split()
            for n in s: mv=app(mv,n)
            pre=PRES[p].split()
            for n in s: pre=app(pre,n)
            q=norm(0,pre+mv) if pre else norm(0,mv)
            if q in par: par[f(q)]=f((p,a))
    # slice equivalence: swap U<->D at position i and rotate the suffix by y^k
    def rot(mv,k):
        for _ in range(k): mv=app(mv,'y')
        return mv
    for p,a in list(keyset):
        t=(PRES[p].split() if p else [])+a.split()
        for i,m in enumerate(t):
            if m[0] not in 'UD': continue
            of='D' if m[0]=='U' else 'U'
            if m.endswith('2'): cands=[(of+'2',2)]
            else: cands=[(of+m[1:],1),(of+m[1:],3),(of+inv_dir(m)[1:],1),(of+inv_dir(m)[1:],3)]
            for nm,k in cands:
                q=norm(0,t[:i]+[nm]+rot(t[i+1:],k))
                if q in par: par[f(q)]=f((p,a))
    # same alg text with different pre -> same
    bytext=collections.defaultdict(list)
    for k in keyset: bytext[k[1]].append(k)
    for ks in bytext.values():
        for k in ks[1:]: par[f(k)]=f(ks[0])
    groups=collections.defaultdict(list)
    for k in keyset: groups[f(k)].append(k)
    L={(p,a):l for p,a,l in items}
    out=[]
    for g in groups.values():
        best=min(g,key=lambda k:score(*k))
        out.append((L[best],best[0],best[1],len(g)))
    out.sort(key=lambda x:(x[0],score(x[1],x[2])))
    return o,out
if __name__=='__main__':
    tot0=tot1=0; red={}
    for ci,v in sols.items():
        o,out=reduce_case(v); red[ci]=(o,out)
        tot0+=len(v); tot1+=len(out)
    pickle.dump(red,open('/home/claude/htr/reduced.pkl','wb'))
    n_opt=[sum(1 for x in out if x[0]==o) for o,out in red.values()]
    n_o1=[sum(1 for x in out if x[0]==o+1) for o,out in red.values()]
    print('before',tot0,'after',tot1)
    print('opt per case: mean',sum(n_opt)/len(n_opt),'max',max(n_opt), collections.Counter(min(x,10) for x in n_opt))
    print('opt+1 per case: mean',sum(n_o1)/len(n_o1),'max',max(n_o1))
