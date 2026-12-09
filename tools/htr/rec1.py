exec(open('/home/claude/htr/rec/feat3.py').read().split("F={}")[0])
def allfeats(cid):
    vals=[feats(b) for b in PS[cid]]
    key=min((v['t'],v['c']) for v in vals)
    sel=[v for v in vals if (v['t'],v['c'])==key]
    return key,sel
REC={}
for c in cases:
    key,sel=allfeats(c['id'])
    REC[c['id']]=dict(t=key[0],c=key[1],x={v['x'] for v in sel},e={v['e'] for v in sel})
by=collections.defaultdict(list)
for c in cases: by[c['s']].append(c)
tot_amb=0
for s in sorted(by,key=lambda s:(s[0],int(s[1:]))):
    cs=by[s]; cell=collections.defaultdict(list)
    for c in cs: cell[(REC[c['id']]['c'],REC[c['id']]['t'])].append(c)
    subt={k[0] for k in cell}; rows={k[1][0] for k in cell}; cols={k[1][1] for k in cell}
    amb=0
    for k,v in cell.items():
        if len(v)<2: continue
        ok=False
        for f in ('x','e'):
            vals=[REC[c['id']][f] for c in v]
            if all(len(x)==1 for x in vals) and len({min(x) for x in vals})==len(v): ok=True;break
        if not ok: amb+=1
    tot_amb+=amb
    print(s,len(cs),'subtables',len(subt),'rows',len(rows),'cols',len(cols),'cells',len(cell),'multi',sum(1 for v in cell.values() if len(v)>1),'unresolved',amb)
print(tot_amb)
