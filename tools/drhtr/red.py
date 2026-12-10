import sys,collections,time,pickle,json
src=open('/home/claude/htr/reduce2.py').read()
exec(src.split("def window")[0].replace("exec(open('/tmp/chk.py').read())",""))
exec("def window"+src.split("def window")[1].split("def analyse")[0])
exec("def fmt"+src.split("def fmt")[1])
AXD={'U':0,'D':0,'R':1,'L':1,'F':2,'B':2}
def sig2(a):
    t=a.split(); ax=AXD[t[-1][0]]; blk=[]
    for m in reversed(t):
        if AXD[m[0]]!=ax: break
        blk.append(m.replace('D','U') if ax==0 else m)
    return tuple(sorted(blk))
def score(a):
    t=a.split()
    return (t[0]!='U', t[0][0] not in 'UR', sum(1 for m in t if m[0]=='D'), sum(1 for m in t if not m.endswith('2')), [FRD[m[0]] for m in t], a)
def isdr(a): return all(m[0] in 'UD' or m.endswith('2') for m in a.split())
def analyse_dr(v,W=5):
    gs,L=groups_of(v)
    reps=[]
    for g in gs:
        bys=collections.defaultdict(list)
        for k in g: bys[sig2(k[1])].append(k)
        rs=sorted((min(ks,key=lambda k:score(k[1])) for ks in bys.values()),key=lambda k:score(k[1]))
        reps.append((L[rs[0]],rs[0][1],rs[1:]))
    reps.sort(key=lambda x:(x[0],not isdr(x[1]),score(x[1])))
    mains=[]
    for L_,a,alts in reps:
        t=a.split(); att=None
        for m in mains:
            if L_-m['L']>1: continue
            i,j=window(m['t'],t); w=max(len(t)-i-j,len(m['t'])-i-j)
            if w<=W and i+j>=2 and (att is None or w<att[1]): att=(m,w,i,j)
        if att:
            m,w,i,j=att; m['var'].append(dict(l=L_,a=a,w=[i,len(t)-j]))
        else:
            m=dict(L=L_,t=t,var=[],sigs={sig2(a)}); mains.append(m)
        m['sigs'].add(sig2(a))
        for p2,a2 in alts:
            if sig2(a2) in m['sigs']: continue
            m['sigs'].add(sig2(a2)); m['var'].append(dict(l=L_,a=a2,e=sigtxt(a2)))
    return mains
if __name__=='__main__':
    sols=collections.defaultdict(list)
    for line in open('all/sols.txt'):
        t=line.split(); c=int(t[0]); sols[c].append((0,int(t[1]),' '.join(t[2:])))
    out={}
    t0=time.time()
    ids=sorted(sols) if len(sys.argv)<2 else list(map(int,sys.argv[1:]))
    for k,c in enumerate(ids):
        v=[x for x in sols[c] if x[2]]
        if not v: out[c]=[]; continue
        o=min(L for _,L,_ in v); v=[x for x in v if x[1]<=o+1]
        ms=analyse_dr(v)
        out[c]=[dict(l=m['L'],a=' '.join(m['t']),v=m['var']) for m in ms]
        if k%100==0: print(k,c,round(time.time()-t0),len(v),len(ms),flush=True)
    pickle.dump(out,open('red.pkl' if len(sys.argv)<2 else 'red_test.pkl','wb'))
