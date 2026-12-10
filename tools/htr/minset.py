exec(open('/home/claude/htr/rec/pres.py').read())
import itertools,time
PS=pickle.load(open('ps.pkl','rb')); TW=pickle.load(open('twins.pkl','rb'))
d=json.load(open('/home/claude/rzp-trainer/data/htr.json')); cases=d['cases']; SH=d['shapes']
RING=UR+DR
def works(S,prs):
    # prs: list of (cid, list of bit tuples over RING)
    seen={}
    for cid,vs in prs:
        for v in vs:
            k=tuple(v[i] for i in S)
            o=seen.get(k)
            if o is not None and o!=cid: return False
            seen[k]=cid
    return True
res={}
for s in sorted(SH,key=lambda s:(s[0],int(s[1:]))):
    prs=[]
    for c in cases:
        if c['s']!=s: continue
        prs.append((c['id'],[tuple(b[n] for n in RING) for b in PS[c['id']]]))
    t=time.time(); best=None
    for k in range(1,8):
        for S in itertools.combinations(range(24),k):
            if works(S,prs): best=S;break
        if best or time.time()-t>60: break
    res[s]=(best,len(prs))
    print(s,len(prs),'min stickers',len(best) if best else '>'+str(k),[RING[i] for i in best] if best else '',flush=True)
pickle.dump(res,open('minset_res.pkl','wb'))
