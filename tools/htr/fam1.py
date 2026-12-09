exec(open('/home/claude/htr/rec/pres.py').read())
PS=pickle.load(open('ps.pkl','rb')); TW=pickle.load(open('twins.pkl','rb'))
d=json.load(open('/home/claude/rzp-trainer/data/htr.json')); cases=d['cases']
O={c['id']:c['o'] for c in cases}
def stype(t):
    a,b,c=t
    if a==b==c: return 'B'
    if a==c: return 'H'
    return 'P' if a==b else 'p'
FL={'P':'p','p':'P'}
def seqs(b): 
    u=ring(b,UR); dd=ring(b,DR)
    return [stype(u[3*k:3*k+3]) for k in range(4)],[stype(dd[3*k:3*k+3]) for k in range(4)]
def cyc(s):
    best=None
    for rev in (0,1):
        q=[FL.get(x,x) for x in s[::-1]] if rev else s
        for k in range(4):
            t=''.join(q[k:]+q[:k]); best=t if best is None or t<best else best
    return best
NAME={'BBBB':'s','BHBH':'2e','HHHH':'H','PPPP':'N','PpPp':'2c'}
def aligned(u,dd):
    return any(u==dd[s:]+dd[:s] for s in (0,2))
def feat(cid):
    out=set()
    for b in PS[cid]:
        u,dd=seqs(b)
        tu,td=NAME.get(cyc(u),cyc(u)),NAME.get(cyc(dd),cyc(dd))
        al=aligned(u,dd)
        out.add((tuple(sorted([tu,td])),al))
    return out
for s in ['A1','A7','B1','A3','B7','B3']:
    print('==',s)
    for c in cases:
        if c['s']!=s: continue
        f=feat(c['id'])
        print(c['id'],O[c['id']],'tw',TW[c['id']],O[TW[c['id']]],f)
