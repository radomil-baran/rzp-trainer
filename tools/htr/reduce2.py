import pickle,collections,sys
exec(open('/home/claude/htr/reduce.py').read().split("if __name__")[0].replace("sols=pickle.load(open('/home/claude/htr/sols.pkl','rb'))",""))
exec(open('/tmp/chk.py').read())
FRD={'U':0,'R':1,'F':2,'D':3,'L':4,'B':5}
PT={0:[],1:['U2'],2:['D2'],3:['U2','D2']}
PRANK={0:0,1:1,3:2,2:3}
def qt(a): return sum(1 for m in a.split() if not m.endswith('2'))
def nD(a): return sum(1 for m in a.split() if m[0]=='D')
def ascore(a): return (nD(a),qt(a),[FRD[m[0]] for m in a.split()],a)
def groups_of(v):
    """union-find like reduce_case, returns list of groups [(p,a)], and length map"""
    items=set()
    for p,L,a in v:
        t=a.split()
        if t and t[0] in ('U2','D2'): continue
        items.add((p,a,L))
    keyset={(p,a) for p,a,L in items}
    par={k:k for k in keyset}
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for p,a in keyset:
        for s in SYMS:
            mv=a.split(); pre=PT[p][:]
            for n in s: mv=app(mv,n); pre=app(pre,n)
            q=norm(0,pre+mv)
            if q in par: par[f(q)]=f((p,a))
    def rot(mv,k):
        for _ in range(k): mv=app(mv,'y')
        return mv
    def swaps(t,i):
        # all sequences obtained by swapping any subset of U/D moves at positions >= i (suffix rotated after each swap)
        while i<len(t) and t[i][0] not in 'UD': i+=1
        if i>=len(t): yield t; return
        m=t[i]
        yield from swaps(t,i+1)
        of='D' if m[0]=='U' else 'U'
        if m.endswith('2'): cands=[(of+'2',2)]
        else: cands=[(of+m[1:],1),(of+m[1:],3),(of+inv_dir(m)[1:],1),(of+inv_dir(m)[1:],3)]
        for nm,k in cands:
            yield from swaps(t[:i]+[nm]+rot(t[i+1:],k),i+1)
    for p,a in list(keyset):
        t=PT[p]+a.split()
        if sum(1 for m in t if m[0] in 'UD')>7: continue
        for u in swaps(t,0):
            q=norm(0,u)
            if q in par and q!=(p,a): par[f(q)]=f((p,a))
    g=collections.defaultdict(list)
    for k in keyset: g[f(k)].append(k)
    L={(p,a):l for p,a,l in items}
    return list(g.values()),L
def window(x,y):
    i=0
    while i<min(len(x),len(y)) and x[i]==y[i]: i+=1
    j=0
    while j<min(len(x),len(y))-i and x[-1-j]==y[-1-j]: j+=1
    return i,j
def tokens(p,a): return (['('+' '.join(PT[p])+')'] if p else [])+a.split()
AX={'U':0,'D':0,'R':1,'L':1,'F':2,'B':2}
def sig(a):
    t=a.split()
    if not t: return ()
    ax=AX[t[-1][0]]; blk=[]
    for m in reversed(t):
        if AX[m[0]]!=ax: break
        blk.append(m.replace('D','U') if ax==0 else m)   # U/D endings are slice variants of each other
    return tuple(sorted(blk))
def sigtxt(a):
    t=a.split(); ax=AX[t[-1][0]]; blk=[]
    for m in reversed(t):
        if AX[m[0]]!=ax: break
        blk.insert(0,m)
    return ' '.join(blk)
def analyse(v,W=5):
    gs,L=groups_of(v)
    best=min((min(g,key=lambda k:(L[k],ascore(k[1]))) for g in gs),key=lambda k:(L[k],ascore(k[1])))
    b=best[0]; o=min(L.values())
    reps=[]
    for g in gs:
        g2=[(p^b,a) for p,a in g]
        bysig=collections.defaultdict(list)
        for k in g2: bysig[sig(k[1])].append(k)
        rs=sorted((min(ks,key=lambda k:(PRANK[k[0]],ascore(k[1]))) for ks in bysig.values()),key=lambda k:(PRANK[k[0]],ascore(k[1])))
        l=L[(rs[0][0]^b,rs[0][1])]
        reps.append((l,rs[0][0],rs[0][1],rs[1:]))
    reps.sort(key=lambda x:(x[0],PRANK[x[1]],ascore(x[2])))
    mains=[]
    for L_,p,a,alts in reps:
        t=tokens(p,a); att=None
        for m in mains:
            if L_-m['L']>1: continue
            i,j=window(m['t'],t)
            w=max(len(t)-i-j,len(m['t'])-i-j)
            if w<=W and i+j>=2 and (att is None or w<att[1]): att=(m,w,i,j)
        if att:
            m,w,i,j=att
            m['var'].append(dict(L=L_,t=t,i=i,j=j,end=(j==0),kind='w'))
        else:
            m=dict(L=L_,t=t,var=[],sigs={sig(a)}); mains.append(m)
        m['sigs'].add(sig(a))
        for p2,a2 in alts:
            if sig(a2) in m['sigs']: continue
            m['sigs'].add(sig(a2))
            m['var'].append(dict(L=L_,t=tokens(p2,a2),i=None,j=None,end=True,kind='e',sig=sigtxt(a2)))
    return o,b,mains
def fmt(t,i=None,j=None):
    if i is None: return ' '.join(t)
    k=len(t)-j
    return ' '.join(t[:i]+(['['] if i<k else [])+t[i:k]+([']'] if i<k else [])+t[k:])
