exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
import collections
import sys
S=sys.argv[1]
r=build(S); B=r['B']; print('sq',r['sq'],'hold',r['hold'],'pairs',r['pairs'])
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
def rings(b):
    u=''.join(tri(b[F+'1'],b[F+'2'],b[F+'3']) for F in 'FRBL'); d=''.join(tri(b[F+'7'],b[F+'8'],b[F+'9']) for F in 'FRBL')
    return u,d
def sqc(b):
    out=[]
    for c,es in r['sq']:
        st=[rel(b,c,e) for e in es]; out.append('OMS'[sum(st)])
    return ''.join(out)
for i in sorted(B,key=lambda i:(O[i])):
    print(i,O[i],'tw',TW[i],sorted({(sqc(b),)+rings(b) for b in B[i]}))
print('---')
def prs(b): return ''.join('S' if rel(b,c,e) else 'O' for c,e in r['pairs'])
for i in sorted(B,key=lambda i:(O[i])):
    print(i,O[i],'tw',TW[i],sorted({(sqc(b),prs(b)) for b in B[i]}))
print('--- M info')
OTHER={}
for c_,es_ in r['sq']:
    for e_ in es_:
        oc=[x for x in ADJ if x[0]==e_[0] and x!=c_ and e_ in ADJ[x]][0]
        f_=efc(e_)[0]; OTHER[e_]=(efc(e_),side(oc,f_))
def minfo(b):
    out=[]
    for c,es in r['sq']:
        st=[rel(b,c,e) for e in es]
        if sum(st)==1:
            bad=[e for e,x in zip(es,st) if not x][0]; e_,co=OTHER[bad]
            out.append((bad,'s' if b[e_]==b[co] else 'o'))
    return tuple(out)
for i in sorted(B,key=lambda i:(O[i])):
    if 'M' in sqc(B[i][0]): print(i,O[i],'tw',TW[i],sorted({(sqc(b),prs(b),minfo(b)) for b in B[i]}))
print('--- build')
import json
PCS=dict(enumerate(r['pairs'])); LAYP={'U':[i for i,p in PCS.items() if p[0][0]=='U'],'D':[i for i,p in PCS.items() if p[0][0]=='D']}
SIDE={e_:efc(e_)[0] for c_,es_ in r['sq'] for e_ in es_}
def touching(b,L):
    p=prs(b); idx=[i for i in LAYP[L] if p[i]=='S']
    if len(idx)!=1: return None
    c,e=PCS[idx[0]]; bad=[x for x,_ in minfo(b) if x[0]==L][0]
    return SIDE[bad] in CUB[c][0]+''.join(x[0] for x in CUB[c] )
def feat(b):
    q=sqc(b); p=prs(b); ns={'U':p[:2].count('S'),'D':p[2:].count('S')}
    mi=minfo(b); au=mi[0][1] if mi else ''
    if q in('SS','OO','SO','MS','MO'): return {'MS':'SM'}.get(q,q),str(ns['U']),au
    if q=='MM':
        t=touching(b,'U'); par=(SIDE[mi[0][0]] in 'RL')==(SIDE[mi[1][0]] in 'RL')
        return 'MM '+('par' if par else 'perp'),'1 at bad edge' if t else '1 away',au if par else ''
    return None
cells=collections.defaultdict(list); rc={}
for i in B:
    fs={feat(b) for b in B[i]}; fs.discard(None)
    assert len(fs)==1,(i,fs); q,col,au=fs.pop()
    cells[q+'|'+col].append({'n':'auf '+au if au else '','c':[i]}); rc[str(i)]=[f"{q} · {col} solved"+(' · auf '+au if au else ''),'system']
for k,v in cells.items():
    v.sort(key=lambda e:(O[e['c'][0]],e['n'])); print(k,[(O[e['c'][0]],e['n']) for e in v])
    assert len(v)==1 or (len(v)==2 and v[0]['n']!=v[1]['n']),k
ROWS=['SS','SM','SO','MM par','MM perp','MO','OO']; COLS=['2','1 at bad edge','1 away','0']
P='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(P))
R['shapes'][S]={'full':True,'sys':'d6','tables':[{'t':'squares × solved half-strips','rows':ROWS,'cols':COLS,'cells':dict(cells)}]}
R['rc'].update(rc); json.dump(R,open(P,'w'),ensure_ascii=False,separators=(',',':')); print('written')
