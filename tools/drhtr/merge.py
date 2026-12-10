import json,sys,collections,re
exec(open('enumc.py').read().split("DRM=")[0])
src=open('/home/claude/htr/reduce.py').read(); exec(src[:src.index('PRES=')])
exec(open('pic.py').read().split("d=json.load")[0].split("exec(src")[0])
TA={0,2,5,7}
def bwof(S):
    bc=lambda p:(S.cp[p] in TA)!=(p in TA); be=lambda p:(S.ep[p]&1)!=(p&1)
    U=[bc(2),be(3),bc(3),be(2),False,be(0),bc(1),be(1),bc(0)]
    D=[bc(6),be(7),bc(7),be(6),False,be(4),bc(5),be(5),bc(4)]
    return ''.join('1' if x else '0' for x in U+D)
def tr(a,sy):
    mv=a.split()
    for n in sy: mv=app(mv,n)
    return ' '.join(mv)
d=json.load(open('drhtr_before_merge.json'))
by={c['id']:c for c in d}
k2c={}
for c in d:
    for sy in SYMS: k2c[key(state(tr(c['setup'],sy)))]=c['id']
par={c['id']:c['id'] for c in d}
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for c in d:
    for p in ["U D'","U2 D2","U' D","U2","D2","U D","U' D'"]:
        j=k2c[key(state(c['setup']+' '+p))]
        par[f(j)]=f(c['id'])
grp=collections.defaultdict(list)
for c in d: grp[f(c['id'])].append(c['id'])
print('merged classes',len(grp),collections.Counter(len(v) for v in grp.values()))
def nb(S):
    b=bwof(S); return sum(int(b[i]) for i in (0,2,6,8,9,11,15,17)), sum(int(b[i]) for i in (1,3,5,7,10,12,14,16))
out=[]
for root,ids in grp.items():
    def sc(i):
        S=state(by[i]['setup']); c_,e_=nb(S); o=by[i]['o'] if by[i]['o'] is not None else 99
        return (c_>4, c_, e_>4, e_, o, i)
    rep=min(ids,key=sc)
    c=dict(by[rep]); S=state(c['setup'])
    c_,e_=nb(S)
    c['lab']=LABS[ord(LABC[pidx(S.cp)])-65]
    c['be']=e_; c['bcnt']=c_
    c['tab']=f"{c['lab'][-1]}QT-{c_}C{e_}E"
    c['bw']=bwof(S)
    out.append(c)
# regroup by picture up to symmetry
orb={}
for c in out:
    orb[c['id']]=min(bwof(state(tr(c['setup'],sy))) for sy in SYMS)
g=collections.defaultdict(list)
for c in out: g[(c['tab'],orb[c['id']])].append(c)
gid=0
for k,cs in sorted(g.items(),key=lambda kv:kv[0]):
    cs.sort(key=lambda c:(c['o'] if c['o'] is not None else 99,c['id']))
    for j,c in enumerate(cs): c['g']=gid;c['gi']=j;c['gn']=len(cs);c['gbw']=k[1]
    gid+=1
print('cases',len(out),'pictures',gid,collections.Counter(c['bcnt'] for c in out),collections.Counter(c['be'] for c in out))
print(collections.Counter(len(v) for v in g.values()))
json.dump(out,open('/home/claude/rzp-trainer/data/drhtr.json','w'),separators=(',',':'))
