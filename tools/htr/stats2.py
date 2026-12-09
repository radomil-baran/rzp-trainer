exec(open('/home/claude/htr/rec/pres.py').read())
G8=[pm for g,pm in zip(G,PERMS) if g[1][1]==1]
UF=['U%d'%i for i in range(1,10)]; DF=['D%d'%i for i in range(1,10)]
def lkey(b,F,R):
    f0=tuple(b[n] for n in F); best=None
    for pm in G8:
        nb={pm[n]:v for n,v in b.items()}
        if tuple(nb[n] for n in F)!=f0: continue
        r=ring(nb,R)
        if best is None or r<best: best=r
    return best
d=json.load(open('/home/claude/rzp-trainer/data/htr.json'))
SH=d['shapes'];cases=d['cases']
info={}
for c in cases:
    ps=[b for b in presentations(c['setup']) if udpat(b)==SH[c['s']]]
    keys=[(lkey(b,UF,UR),lkey(b,DF,DR)) for b in ps]
    info[c['id']]=dict(k=min(keys),ps=ps)
pickle.dump({k:v['k'] for k,v in info.items()},open('lkeys.pkl','wb'))
by=collections.defaultdict(list)
for c in cases: by[c['s']].append(c)
for s in sorted(by,key=lambda s:(s[0],int(s[1:]))):
    cs=by[s];cell=collections.defaultdict(list)
    for c in cs: cell[info[c['id']]['k']].append(c['o'])
    nu=len({info[c['id']]['k'][0] for c in cs}|{info[c['id']]['k'][1] for c in cs})
    print(s,len(cs),'layer-descs',nu,'cells',len(cell),collections.Counter(len(v) for v in cell.values()), sorted(cell.values(),key=len)[-1])
