import sys
S,MOVE,TGT=sys.argv[1],sys.argv[2],sys.argv[3]
exec(open('c1b2.py').read().split("res={}")[0].replace("S=sys.argv[1]; MOVE=sys.argv[2]; TGT=sys.argv[3]",""))
sh={c['id']:c['s'] for c in cases}
res={}; pats={}
for c in [c for c in cases if c['s']==S]:
    out=set()
    for sy in SYMS:
        if 'm' in sy: continue
        for p in ['','U2','D2','U2 D2']:
            st=tr(c['setup'],sy)+' '+p
            j=idof(st+' '+MOVE)
            if sh[j]==TGT: out.add(cellof[j]); pats.setdefault(PR.udpat(PR.bits(state(st))),0)
    res[c['id']]=out
bad=[i for i,v in res.items() if len(v)!=1]
print('ambiguous',bad,'patterns',list(pats))
cells=collections.defaultdict(list)
for i,v in res.items():
    if len(v)==1: t,k,n=next(iter(v)); cells[(t,k)].append((i,n))
for k,v in sorted(cells.items()): print(k,[(i,next(c['o'] for c in cases if c['id']==i),n) for i,n in v])
if len(sys.argv)>4:
    tb=json.load(open('/home/claude/rzp-trainer/data/htr_rec.json'))['shapes'][TGT]['tables']
    out=[]; rc={}
    for T in tb:
        cc={}
        for (t,k),v in cells.items():
            if t!=T['t']: continue
            cc[k]=[{'n':n,'c':[i]} for i,n in sorted(v,key=lambda x:(next(c['o'] for c in cases if c['id']==x[0]),x[1]))]
            for i,n in v: rc[str(i)]=[f"as {TGT}: {t} {k.replace('|','/')} · {n}",'system']
        out.append({'t':T['t'],'rows':T['rows'],'cols':T['cols'],'cells':cc})
    Pj='/home/claude/rzp-trainer/data/htr_rec.json'; R2=json.load(open(Pj))
    R2['shapes'][S]={'full':True,'sys':sys.argv[4],'tables':out}; R2['rc'].update(rc)
    json.dump(R2,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written',S,len(rc))
