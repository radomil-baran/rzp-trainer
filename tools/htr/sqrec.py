exec(open('/home/claude/htr/rec/dsq.py').read())
ORD='SMO'
def lay(x): return ''.join(sorted(x,key=ORD.index))
def sqsys(cid,s):
    out=set()
    for b in PS[cid]:
        sqU,sqD,pairs,items=detail(b,s)
        hs=len(pairs)//2-1
        cnt=collections.Counter((L,f) for L,f,_ in pairs)
        bars=[k for k,v in cnt.items() if v==2]
        barloc=tuple(sorted(lay(sqU if L=='U' else sqD) for L,f in bars))
        au=''.join(sorted(aufM(b,*q) for k,q in items if k=='M'))
        r,c=sorted([lay(sqU),lay(sqD)],key=lambda z:[ORD.index(ch) for ch in z])
        out.add((r,c,hs,barloc,au))
    return out
def build_sq(s):
    ent=collections.defaultdict(list)
    for c in cases:
        if c['s']!=s: continue
        f=sqsys(c['id'],s); assert len(f)==1,(c['id'],f)
        r,col,hs,bl,au=f.pop()
        ent[(r,col)].append(dict(id=c['id'],hs=hs,bl=bl,au=au))
    cells={}
    for (r,col),L in ent.items():
        L.sort(key=lambda e:(e['hs'],e['bl'],e['au']))
        multi_hs=len({e['hs'] for e in L})>1
        out=[]
        for e in L:
            same=[x for x in L if x['hs']==e['hs']]
            need_bl=len({x['bl'] for x in same})>1
            lab=[]
            if (multi_hs or len(L)>1) and e['hs']>=0: lab.append(f"{e['hs']} half-strip pair{'s' if e['hs']!=1 else ''}")
            if need_bl and e['bl']: lab.append('bar on '+'/'.join(e['bl'])+' layer')
            if e['au'] and len([x for x in L if (x['hs'],x['bl'])==(e['hs'],e['bl'])])>1 or (e['au'] and len(L)>1):
                lab.append('auf '+e['au'])
            out.append({'n':' · '.join(lab),'c':[e['id']]})
        keys=[x['n'] for x in out]
        for x in out:
            same=[y for y in out if y['n']==x['n']]
            if len(same)>1 and len({O[y['c'][0]] for y in same})>1: x['amb']=1
        cells[r+'|'+col]=out
    rows=sorted({k.split('|')[0] for k in cells}|{k.split('|')[1] for k in cells},key=lambda z:[ORD.index(ch) for ch in z])
    return [{'t':'squares U / D','rows':rows,'cols':rows,'cells':cells}]
if __name__=='__main__':
    for s in ['D4','D6','D1','D8']:
        T=build_sq(s)[0]
        print(s,T['rows'])
        for k,v in sorted(T['cells'].items()): print('  ',k,[(O[x['c'][0]],x['n'],x.get('amb','')) for x in v])
