exec(open('/home/claude/htr/rec/fam1.py').read().split("for s in [")[0])
SH=d['shapes']
EU={0:'U8',1:'U6',2:'U2',3:'U4'}; ED={0:'D2',1:'D6',2:'D8',3:'D4'}
def holes(cid):
    out=set()
    for b in PS[cid]:
        u,dd=seqs(b); r=[]
        for seq,E in ((u,EU),(dd,ED)):
            hs=tuple(sorted(('B' if seq[k]=='B' else seq[k])+('h' if not b[E[k]] else '-') for k in range(4)))
            r.append(''.join(hs))
        out.add(tuple(sorted(r)))
    return out
for s in ['A3','B3']:
    print(s,SH[s])
    for c in cases:
        if c['s']==s: print(c['id'],O[c['id']],min(feat(c['id'])),holes(c['id']))
