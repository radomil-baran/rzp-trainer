exec(open('/home/claude/htr/rec/pres.py').read())
PS=pickle.load(open('ps.pkl','rb'))
d=json.load(open('/home/claude/rzp-trainer/data/htr.json'))
SH=d['shapes'];cases=d['cases']
def stype(t):
    a,b,c=t
    if a==b==c: return 'B'
    if a==c: return 'H'
    return 'P' if a==b else 'p'   # P: left corner+edge pair, p: right pair
def cyc(seq):
    best=None
    for rev in (0,1):
        s=[{'P':'p','p':'P'}.get(x,x) for x in seq[::-1]] if rev else seq
        for k in range(4):
            t=''.join(s[k:]+s[:k])
            if best is None or t<best: best=t
    return best
def coarse(r): return cyc([stype(r[3*k:3*k+3]) for k in range(4)])
by=collections.defaultdict(list)
for c in cases: by[c['s']].append(c)
allt=collections.Counter()
for s in sorted(by,key=lambda s:(s[0],int(s[1:]))):
    cs=by[s];cell=collections.defaultdict(list)
    for c in cs:
        b=PS[c['id']][0]
        k=tuple(sorted([coarse(ring(b,UR)),coarse(ring(b,DR))]))
        cell[k].append(c['o']); allt.update(k)
    lf={x for k in cell for x in k}
    print(s,len(cs),'types',sorted(lf),'cells',len(cell),'max',max(len(v) for v in cell.values()))
print(allt)
