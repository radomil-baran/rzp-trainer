import sys,json,collections
exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
RO=['SS','SM','SO','MS','MM','MO','OS','OM','OO']
def out(s):
    r=build(s); ex=None
    if not r['ok']:
        r0=build(s,nosplit=True); ex0=extra_split(r0)
        if ex0: r,ex=r0,ex0
        else: ex=extra_split(r)
    B=r['B']
    def exv(i):
        if not ex: return ''
        return f"{ex[0]} = {ex[1]}" if {bb[ex[0]]==bb[ex[1]] for bb in B[i]}.pop() else f"{ex[0]} ≠ {ex[1]}"
    cells=collections.defaultdict(set)
    for (row,col),ids in r['cells'].items():
        for i in ids: cells[(row,col+(' · '+exv(i) if ex else ''))].add(i)
    for v in cells.values(): assert len(v)==1 or (len(v)==2 and TW[min(v)]==max(v)),(s,v)
    twc=[sorted(v) for v in cells.values() if len(v)==2]; sep=None
    if twc:
        side_=[f+str(i) for f in 'FRBL' for i in (1,2,3,4,6,7,8,9)]
        sqst=set()
        for c,es in r['sq']: sqst|={y for y in CUB[c] if y[0] not in 'UD'}
        for x,y in sorted(itertools.combinations(side_,2),key=lambda xy:(-(xy[0] in sqst)-(xy[1] in sqst),xy)):
            if all(len({bb[x]==bb[y] for bb in B[a]})==1 and len({bb[x]==bb[y] for bb in B[b]})==1 and {bb[x]==bb[y] for bb in B[a]}!={bb[x]==bb[y] for bb in B[b]} for a,b in twc):
                sep=(x,y);break
        assert sep,s
    rows=sorted({k[0] for k in cells},key=lambda z:(RO.index(z[:2]),z)); cols=sorted({k[1] for k in cells})
    T={'t':'squares '+' / '.join(PN[c] for c,_ in r['sq'])+(' × pairs '+' / '.join(PN[c]+'+'+PN[e] for c,e in r['pairs']) if r['pairs'] else '')+(' · '+ex[0]+' vs '+ex[1] if ex else ''),
       'rows':rows,'cols':cols,'cells':{}}
    rc={}
    for (row,col),ids in cells.items():
        for i in sorted(ids):
            n=''
            if len(ids)==2: n=f"{sep[0]} = {sep[1]}" if {bb[sep[0]]==bb[sep[1]] for bb in B[i]}.pop() else f"{sep[0]} ≠ {sep[1]}"
            T['cells'].setdefault(row+'|'+col,[]).append({'n':n,'c':[i]})
            rc.setdefault(str(i),[]); rc[str(i)].append(' · '.join(x for x in [row,('pairs '+col) if r['pairs'] else col,n] if x))
    top=dict(zip(grid('U')+grid('D'),r['hold']))
    offc=lambda L:[PN[n] for n in grid(L) if n[1]!='5' and top[n]=='0']
    leg=[f"Hold the cube so the squares are at {' and '.join(PN[c] for c,_ in r['sq'])} (stickers of the other colour on top/bottom: {', '.join(offc('U'))} on U; {', '.join(offc('D'))} on D)."]
    if r['pairs']: leg.append('Pairs: '+', '.join(PN[c]+'+'+PN[e] for c,e in r['pairs'])+' — S = corner and edge show the same colour on the side, O = not.')
    if ex: leg.append(f"{ex[0]} vs {ex[1]}: splits what is left after the squares"+(' and pairs' if r['pairs'] else '')+" into AUF twins.")
    if sep: leg.append(f"The two cases left in a cell are AUF twins; {sep[0]} vs {sep[1]} tells them apart.")
    rcj={k:[' / '.join(v),'system'] for k,v in rc.items()}
    return {'full':True,'sys':'sqgen','tables':[T]},rcj,leg
if __name__=='__main__':
    p='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(p))
    for s in sys.argv[1:]:
        tab,rc,leg=out(s); R['shapes'][s]=tab; R['rc'].update(rc); R['leg'][s]=leg
        T=tab['tables'][0]; print(s,T['t'],len(T['rows']),'x',len(T['cols']),collections.Counter(len(v) for v in T['cells'].values()),len(rc)); print('  ',leg)
    R['shapes']['C18']['ap']=True
    json.dump(R,open(p,'w'),ensure_ascii=False,separators=(',',':'))
