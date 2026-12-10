# Generic "squares × pairs (+ one AUF check)" recognition, in the user's C18 style.
import sys,json,collections,itertools
src=open('/home/claude/htr/rec/c18.py').read().split("for s in ['C18'")[0]; exec(src)
import numpy as np, pres as PR
TW={int(k):v for k,v in json.load(open('/home/claude/rzp-trainer/data/htr_rec.json'))['tw'].items()}
PN={'U1':'UBL','U2':'UB','U3':'UBR','U4':'UL','U6':'UR','U7':'UFL','U8':'UF','U9':'UFR',
    'D1':'DFL','D2':'DF','D3':'DFR','D4':'DL','D6':'DR','D7':'DBL','D8':'DB','D9':'DBR'}
def grid(L): return [L+str(i) for i in range(1,10)]
def windows(L):
    g=grid(L); out=[]
    for r0 in (0,1):
        for c0 in (0,1):
            idx=[r0*3+c0,r0*3+c0+1,(r0+1)*3+c0,(r0+1)*3+c0+1]
            ns=[g[i] for i in idx]
            out.append(([n for n in ns if n[1] in '1379'][0],[n for n in ns if n[1] in '2468']))
    return out
ADJ={L+c:[L+e for e in es] for L in 'UD' for c,es in {'1':'24','3':'26','7':'48','9':'68'}.items()}
def rel(b,c,e):
    se=efc(e); return b[side(c,se[0])]==b[se]
def pattern(b): return ''.join('1' if b[n] else '0' for n in grid('U')+grid('D'))
def pres_all(setup,mirror=False):
    out=[]
    for p in PR.PRE:
        bb=PR.bits(state(setup+' '+p))
        for g in PR.G:
            if not mirror and round(np.linalg.det(g))<0: continue
            pm={n:PR.inv[tuple((2*(g@PR.P[n])).astype(int))] for n in PR.NAMES}
            out.append({pm[n]:v for n,v in bb.items()})
    return out
def squares_of(pat):
    top=dict(zip(grid('U')+grid('D'),pat)); out=[]
    for L in 'UD':
        for c,es in windows(L):
            if len({top[x] for x in [c]+es})==1: out.append((c,es))
    return out
def build(s,prefer=None,nosplit=False):
    cs=[c for c in cases if c['s']==s]
    P={c['id']:pres_all(c['setup']) for c in cs}
    pats=collections.Counter(pattern(b) for v in P.values() for b in v)
    # holding: a pattern every case can show, with exactly one square per layer; prefer squares at front-right
    cand=[p for p in pats if all(any(pattern(b)==p for b in P[i]) for i in P)]
    def good(p):
        q=squares_of(p); return sum(1 for c,_ in q if c[0]=='U')==1 and sum(1 for c,_ in q if c[0]=='D')==1
    cand=[p for p in cand if good(p)]
    assert cand,(s,'no holding')
    def score(p):
        q=squares_of(p); return [0 if c in (prefer or ('U9','D3')) else 1 for c,_ in q]+[p]
    hold=min(cand,key=score)
    sq=squares_of(hold); top=dict(zip(grid('U')+grid('D'),hold))
    used=set(x for c,es in sq for x in [c]+es)
    pairs=[(c,e) for c,es in ADJ.items() if c not in used for e in es if e not in used and top[c]==top[e]]
    def feat(b):
        f=[]
        for c,es in sq:
            st=[rel(b,c,e) for e in es]; k='OMS'[sum(st)]
            bad=[e for e,x in zip(es,st) if not x]
            f.append((k,PN[bad[0]] if sum(st)==1 else ''))
        return tuple(f),tuple('S' if rel(b,c,e) else 'O' for c,e in pairs)
    F={i:{feat(b) for b in P[i] if pattern(b)==hold} for i in P}
    B={i:[b for b in P[i] if pattern(b)==hold] for i in P}
    # rows: letters; split by bad edge only if needed
    cellof=lambda f,split:((f[0][0][0]+f[0][1][0]+(' · '+'/'.join(x[1] for x in f[0] if x[1])+' bad' if split and any(x[1] for x in f[0]) else '')),'/'.join(f[1]))
    rowsplit=set()
    for _ in range(1 if nosplit else 3):
        cells=collections.defaultdict(set)
        for i,fs in F.items():
            for f in fs: cells[cellof(f,f[0][0][0]+f[0][1][0] in rowsplit)].add(i)
        bad={k[0][:2] for k,v in cells.items() if not (len(v)==1 or (len(v)==2 and TW[min(v)]==max(v)))}
        if nosplit or not bad-rowsplit: break
        rowsplit|=bad
    ok=all(len(v)==1 or (len(v)==2 and TW[min(v)]==max(v)) for v in cells.values())
    # AUF check: one sticker comparison separating every twin cell
    twc=[sorted(v) for v in cells.values() if len(v)==2]
    sep=None
    if twc:
        side_=[f+str(i) for f in 'FRBL' for i in (1,2,3,4,6,7,8,9)]
        sqst=set()
        for c,es in sq: sqst|={y for y in CUB[c] if y[0] not in 'UD'}
        prs=sorted(itertools.combinations(side_,2),key=lambda xy:(-(xy[0] in sqst)-(xy[1] in sqst),xy))
        for x,y in prs:
            vals=[]
            good_=True
            for a,b_ in twc:
                va={bb[x]==bb[y] for bb in B[a]}; vb={bb[x]==bb[y] for bb in B[b_]}
                if len(va)!=1 or len(vb)!=1 or va==vb: good_=False;break
            if good_: sep=(x,y);break
    return dict(s=s,hold=hold,sq=sq,pairs=pairs,cells=cells,ok=ok,sep=sep,B=B,F=F,rowsplit=rowsplit,twc=twc)
if __name__=='__main__':
    for s in sys.argv[1:]:
        r=build(s)
        print(s,'ok',r['ok'],'sq',r['sq'],'pairs',r['pairs'],'sep',r['sep'],'split',r['rowsplit'],'cells',len(r['cells']),collections.Counter(len(v) for v in r['cells'].values()))
def extra_split(r):
    """find one sticker comparison that splits every cell of >2 cases into AUF-twin pairs / singles"""
    big=[sorted(v) for v in r['cells'].values() if len(v)>2 or (len(v)==2 and TW[min(v)]!=max(v))]
    if not big: return None
    B=r['B']; side_=[f+str(i) for f in 'FRBL' for i in (1,2,3,4,6,7,8,9)]
    sqst=set()
    for c,es in r['sq']: sqst|={y for y in CUB[c] if y[0] not in 'UD'}|{y for e in es for y in CUB[e] if y[0] not in 'UD'}
    prs=sorted(itertools.combinations(side_,2),key=lambda xy:(-(xy[0] in sqst)-(xy[1] in sqst),xy))
    for x,y in prs:
        good=True
        for ids in big:
            v={}
            for i in ids:
                vals={bb[x]==bb[y] for bb in B[i]}
                if len(vals)!=1: good=False;break
                v.setdefault(vals.pop(),[]).append(i)
            if not good: break
            for g in v.values():
                if not (len(g)==1 or (len(g)==2 and TW[g[0]]==g[1])): good=False;break
            if not good: break
        if good: return (x,y)
