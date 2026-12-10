src=open('/home/claude/htr/rec/d4.py').read().split("for s in ['D4','D6']:")[0]
exec(src)
def windows(L):
    g=facegrid(L); out=[]
    for r0 in (0,1):
        for c0 in (0,1):
            idx=[r0*3+c0,r0*3+c0+1,(r0+1)*3+c0,(r0+1)*3+c0+1]
            names=[g[i] for i in idx]
            out.append((idx,[n for n in names if n[1] in '1379'][0],[n for n in names if n[1] in '2468']))
    return out
def sqs(pat9,L):
    out=[]
    for idx,c,es in windows(L):
        v={pat9[i] for i in idx if i!=4}
        if len(v)==1: out.append((c,es))
    return out
def efc(e): return [y for y in CUB[e] if y[0] not in 'UD'][0]
def sqcl(b,c,es):
    st=[b[side(c,efc(e)[0])]==b[efc(e)] for e in es]
    return 'OMS'[sum(st)],st
# side rows for half-strips: for each layer, side face, (cornerL, edge, cornerR)
ROWS={'U':{'F':('F1','F2','F3'),'R':('R1','R2','R3'),'B':('B1','B2','B3'),'L':('L1','L2','L3')},
      'D':{'F':('F7','F8','F9'),'R':('R7','R8','R9'),'B':('B7','B8','B9'),'L':('L7','L8','L9')}}
def halfstrips(b,exclude):
    # corner+edge pairs on side rows (same colour), excluding stickers in squares
    tot=0; sol=0
    for L in 'UD':
        for f,(a,e,c) in ROWS[L].items():
            for k in (a,c):
                if k in exclude or e in exclude: continue
                if b[k]==b[e]:
                    tot+=1
                    if b[e]: sol+=1
    return tot,sol
SIDEROW={}
for L in 'UD':
    for f,(a,e,c) in ROWS[L].items(): SIDEROW[e]=(a,c)
def aufM(b,c,es):
    # for an M square: the edge whose side sticker differs from the square corner; compare with the other corner on that side row
    for e in es:
        se=efc(e)
        if b[side(c,se[0])]!=b[se]:
            a,cc=SIDEROW[se]
            other=a if side(c,se[0])==cc else cc
            return 's' if b[other]==b[se] else 'o'
def dfeat(cid,s):
    pat=SH[s]; out=set()
    for b in PS[cid]:
        qu=sqs(pat[:9],'U'); qd=sqs(pat[9:],'D')
        items=[(sqcl(b,*q)[0],q) for q in qu+qd]
        excl=set()
        for cc,es in qu+qd:
            for x in [cc]+es: excl|=set(CUB[x])
        tot,_=halfstrips(b,excl)
        sq=tuple(sorted([k for k,_ in items],key='SMO'.index))
        au=tuple(sorted(aufM(b,*q) for k,q in items if k=='M'))
        out.add((sq,tot//2-1,au))
    return out
def detail(b,s):
    pat=SH[s]; qu=sqs(pat[:9],'U'); qd=sqs(pat[9:],'D')
    excl=set()
    for cc,es in qu+qd:
        for x in [cc]+es: excl|=set(CUB[x])
    pairs=[]
    for L in 'UD':
        for f,(a,e,c) in ROWS[L].items():
            for k in (a,c):
                if k in excl or e in excl: continue
                if b[k]==b[e]: pairs.append((L,f,'s' if b[e] else 'o'))
    sqU=[sqcl(b,*q)[0] for q in qu]; sqD=[sqcl(b,*q)[0] for q in qd]
    return sqU,sqD,pairs,[(sqcl(b,*q)[0],q) for q in qu+qd]
def sysfeat(cid,s):
    out=set()
    for b in PS[cid]:
        sqU,sqD,pairs,items=detail(b,s)
        sq=tuple(sorted(sqU+sqD,key='SMO'.index))
        hs=len(pairs)//2-1
        cnt=collections.Counter((L,f) for L,f,_ in pairs)
        bars=[k for k,v in cnt.items() if v==2]
        barloc=tuple(sorted(''.join(sorted(sqU if L=='U' else sqD,key='SMO'.index)) for L,f in bars))
        singles=[c for (L,f,c) in pairs if cnt[(L,f)]==1]
        sc='same' if len(set(singles))==1 else ('diff' if singles else '')
        au=tuple(sorted(aufM(b,*q) for k,q in items if k=='M'))
        out.add((sq,hs,barloc,sc,au))
    return out
