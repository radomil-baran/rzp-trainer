exec(open('/home/claude/htr/rec/pres.py').read())
d=json.load(open('/home/claude/rzp-trainer/data/htr.json'))
SH=d['shapes'];cases=d['cases']
res={}
for c in cases:
    ps=[b for b in presentations(c['setup']) if udpat(b)==SH[c['s']]]
    assert ps,c['id']
    res[c['id']]=[(ring(b,UR),ring(b,DR),ring(b,ER)) for b in ps]
pickle.dump(res,open('pres.pkl','wb'))
by=collections.defaultdict(list)
for c in cases: by[c['s']].append(c)
for s in sorted(by,key=lambda s:(s[0],int(s[1:]))):
    cs=by[s]
    Ud=lambda c:frozenset(t[0] for t in res[c['id']]); Dd=lambda c:frozenset(t[1] for t in res[c['id']])
    cell=collections.defaultdict(list)
    for c in cs: cell[(Ud(c),Dd(c))].append(c['o'])
    nu=len({Ud(c) for c in cs}); nd=len({Dd(c) for c in cs})
    print(s,len(cs),'U-desc',nu,'D-desc',nd,'cells',len(cell),'max/cell',max(len(v) for v in cell.values()), collections.Counter(len(v) for v in cell.values()))
