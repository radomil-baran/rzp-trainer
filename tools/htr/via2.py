exec(open('/home/claude/htr/rec/percase.py').read().split("RC={}")[0])
import itertools
PSS=pickle.load(open('ps.pkl','rb'))
pairs=[(x,y) for x,y in itertools.combinations(UR+DR,2)]
def feat_val(cid,x,y):
    v={PSS_b[x]==PSS_b[y] for PSS_b in PSS[cid]}
    return v.pop() if len(v)==1 else None
best={}
for s,X in [('C7','R'),('C13','F'),('C15','R'),('C16','R'),('C17','R'),('C18','F'),('C19','F')]:
    src=[c for c in cases if c['s']==s]
    tg={c['id']:via_target(c,X,s) for c in src}
    groups=collections.defaultdict(list)
    for i,j in tg.items(): groups[j].append(i)
    coll=[g for g in groups.values() if len(g)>1]
    good=[]
    for x,y in pairs:
        ok=True
        for g in coll:
            vals=[feat_val(i,x,y) for i in g]
            if None in vals or len(set(vals))<len(g): ok=False;break
        if ok: good.append((x,y))
    print(s,X,'collision groups',len(coll),'max',max(len(g) for g in coll),'separating relations',len(good),good[:6])
    best[s]=(X,good)
pickle.dump(best,open('via2.pkl','wb'))
