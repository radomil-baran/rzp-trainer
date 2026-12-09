exec(open('/home/claude/htr/rec/fam1.py').read().split("for s in [")[0])
SH=d['shapes']
by=collections.defaultdict(list)
for c in cases: by[c['s']].append(c)
for s in sorted(by,key=lambda s:(s[0],int(s[1:]))):
    cs=by[s]; cell=collections.defaultdict(list); bad=0
    for c in cs:
        f=feat(c['id'])
        if len(f)>1: bad+=1
        cell[min(f)].append(c['id'])
    # units: twin pairs; a cell is fine if it contains only one unit
    amb=0
    for k,v in cell.items():
        units={min(i,TW[i]) for i in v}
        if len(units)>1: amb+=1
    print(s,len(cs),'illdef',bad,'cells',len(cell),'cells with >1 unit',amb)
