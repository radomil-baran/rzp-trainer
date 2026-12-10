exec(open('/home/claude/htr/rec/dsq.py').read())
def headl(b,R):
    r=[b[n] for n in R]
    return sum(1 for k in range(4) if r[3*k]==r[3*k+2])
for s in ['A2','A6','A4','A5','B2','C1']:
    cnt=collections.Counter()
    for c in cases:
        if c['s']!=s: continue
        v={(headl(b,UR),headl(b,DR)) for b in PS[c['id']]}
        cnt[tuple(sorted(v))]+=1
    print(s,dict(cnt))
