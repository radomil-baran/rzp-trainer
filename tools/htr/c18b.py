exec(open('/home/claude/htr/rec/c18.py').read().split("for s in ['C18'")[0])
import itertools
FACE6={f:[f+'1',f+'2',f+'3',f+'7',f+'8',f+'9'] for f in 'FRBL'}
RELS=[(x,y) for f in 'FRBL' for x,y in itertools.combinations(FACE6[f],2)]
FN={'F':'front','R':'right','B':'back','L':'left'}
POS={'1':'top-left','2':'top edge','3':'top-right','7':'bottom-left','8':'bottom edge','9':'bottom-right'}
def relname(x,y):
    return f"{FN[x[0]]} {POS[x[1]]} = {POS[y[1]]}"
def relv(cid,x,y):
    v={b[x]==b[y] for b in PS[cid]}
    return v.pop() if len(v)==1 else None
def score(r):
    x,y=r
    # prefer corner pairs on same row, then corner+edge same row
    if x[1] in '13' and y[1] in '13' or x[1] in '79' and y[1] in '79': return 0
    if (x[1] in '123')==(y[1] in '123'): return 1
    return 2
def build_c18(s):
    groups=collections.defaultdict(list)
    for c in cases:
        if c['s']!=s: continue
        f=sq2(c['id'],s); assert len(f)==1
        r,c_,pp,hs,bl,au=f.pop()
        groups[(r,c_,pp,au,hs,bl)].append(c['id'])
    entries=[]
    unresolved=0
    for k,ids_ in groups.items():
        if len(ids_)==1: entries.append((k,'',ids_)); continue
        # find up to two relations separating ids_
        found=None
        for rr in sorted(RELS,key=score):
            vals=[relv(i,*rr) for i in ids_]
            if None in vals: continue
            if len(set(vals))==len(ids_): found=[rr];break
        if not found:
            for r1,r2 in itertools.combinations(sorted(RELS,key=score)[:40],2):
                vals=[(relv(i,*r1),relv(i,*r2)) for i in ids_]
                if any(None in v for v in vals): continue
                if len(set(vals))==len(ids_): found=[r1,r2];break
        if not found:
            unresolved+=1; entries.append((k,'?',ids_)); continue
        for i in ids_:
            lab=' · '.join(f"{relname(*rr)}: {'yes' if relv(i,*rr) else 'no'}" for rr in found)
            entries.append((k,lab,[i]))
    return entries,unresolved
for s in ['C18','C19']:
    e,u=build_c18(s); print(s,'entries',len(e),'unresolved',u)
    for k,lab,ids_ in sorted(e)[:12]: print('  ',k,lab,[O[i] for i in ids_])
def build_sq18(s):
    e,u=build_c18(s)
    cells={}
    for (r,c_,pp,au,hs,bl),lab,ids_ in e:
        parts=[]
        if pp: parts.append(pp)
        if au: parts.append('auf '+au)
        if hs>=0: parts.append(f"{hs} half-strip pair{'s' if hs!=1 else ''}")
        if bl: parts.append('bar'+('s' if len(bl)>1 else '')+' on '+'/'.join(bl)+' layer')
        if lab: parts.append(lab)
        for i in ids_: cells.setdefault(r+'|'+c_,[]).append({'n':' · '.join(parts),'c':[i]})
    return [{'t':'squares U / D','rows':['S','M','O'],'cols':['S','M','O'],'cells':cells}]
