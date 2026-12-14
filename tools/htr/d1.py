import sys,json
exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
S=sys.argv[1]
cs=[c for c in cases if c['s']==S]
P={c['id']:pres_all(c['setup']) for c in cs}
cnt=collections.Counter(pattern(b) for v in P.values() for b in v)
hold=[p for p in cnt if all(any(pattern(b)==p for b in P[i]) for i in P)][0]
sq=squares_of(hold); print('hold',hold,'sq',sq)
OTH={}
for c,es in sq:
    for e in es:
        OTH[(c,e)]=[x for x in ADJ if x[0]==e[0] and x!=c and e in ADJ[x]][0]
NM={'S':'S','O':'O','Ms':'M match','Mo':'M no match'}
feat={}
for c in cs:
    out=set()
    for b in P[c['id']]:
        if pattern(b)!=hold: continue
        lay={'U':set(),'D':set()}
        for (cc,es) in sq:
            st=[rel(b,cc,e) for e in es]; k='OMS'[sum(st)]
            if sum(st)==1:
                bad=[e for e,x in zip(es,st) if not x][0]; k+=('s' if rel(b,OTH[(cc,bad)],bad) else 'o')
            lay[cc[0]].add(k)
        assert all(len(v)==1 for v in lay.values()),lay
        out.add(tuple(sorted([NM[lay['U'].pop()],NM[lay['D'].pop()]],key=['S','M match','M no match','O'].index)))
    assert len(out)==1; feat[c['id']]=out.pop()
for i,f in sorted(feat.items(),key=lambda x:x[1]): print(i,O[i],f,'twin',TW[i],feat.get(TW[i]))
if len(sys.argv)>2:
    ORDL=['S','M match','M no match','O']
    cells={}; rc={}
    for i,(a,b_) in feat.items():
        cells.setdefault(a+'|'+b_,[]).append({'n':'','c':[i]}); rc[str(i)]=[f"{a} / {b_}",'system']
    assert all(len(v)==1 for v in cells.values())
    P_='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(P_))
    R['shapes'][S]={'full':True,'sys':'d1','tables':[{'t':'layers','rows':ORDL,'cols':ORDL,'cells':cells}]}
    R['rc'].update(rc); json.dump(R,open(P_,'w'),ensure_ascii=False,separators=(',',':')); print('written',S)
