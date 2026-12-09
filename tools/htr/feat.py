exec(open('/home/claude/htr/rec/pres.py').read())
def sides(r): return [r[3*k:3*k+3] for k in range(4)]
def cyc(seq):
    best=None
    for rev in (0,1):
        s=[x[::-1] for x in seq[::-1]] if rev else seq
        for k in range(4):
            t=tuple(s[k:]+s[:k])
            if best is None or t<best: best=t
    return best
def lfeat(r): return cyc(sides(r))
d=json.load(open('/home/claude/rzp-trainer/data/htr.json'))
SH=d['shapes'];cases=d['cases']
PS={}
for c in cases:
    PS[c['id']]=[b for b in presentations(c['setup']) if udpat(b)==SH[c['s']]]
pickle.dump(PS,open('ps.pkl','wb'))
by=collections.defaultdict(list)
for c in cases: by[c['s']].append(c)
for s in sorted(by,key=lambda s:(s[0],int(s[1:]))):
    cs=by[s];cell=collections.defaultdict(list)
    for c in cs:
        b=PS[c['id']][0]
        k=tuple(sorted([lfeat(ring(b,UR)),lfeat(ring(b,DR))]))
        cell[k].append(c['o'])
    lf={x for k in cell for x in k}
    print(s,len(cs),'layerfeats',len(lf),'cells',len(cell),'max',max(len(v) for v in cell.values()))
