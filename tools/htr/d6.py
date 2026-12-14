exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
import collections
S='D6'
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
OTHER={'U6':('R2','R3'),'U8':('F2','F1'),'D2':('F8','F9'),'D4':('L8','L7')}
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
LAYP={'U':[0,1],'D':[2,3]}
PCS={0:('U3','U2'),1:('U7','U4'),2:('D3','D6'),3:('D7','D8')}
SIDE={'U6':'R','U8':'F','D2':'F','D4':'L'}
def touching(b,L):
    p=prs(b); idx=[i for i in LAYP[L] if p[i]=='S']
    if len(idx)!=1: return None
    c,e=PCS[idx[0]]; bad=[x for x,_ in minfo(b) if x[0]==L][0]
    return SIDE[bad] in CUB[c][0]+''.join(x[0] for x in CUB[c] )
def feat(b):
    q=sqc(b); p=prs(b); ns={'U':p[:2].count('S'),'D':p[2:].count('S')}
    mi=minfo(b); au=mi[0][1] if mi else ''
    if q in('SS','OO'): return q,f"{ns['U']+ns['D']} solved half-strips",''
    if q in('SO',): return q,'solved half-strips on the '+('S' if ns['U']==2 else 'O')+' layer',''
    if q in('MS','MO'): return q[0]+q[1],f"M layer: {ns['U']} solved",au
    if q=='MM':
        t=touching(b,'U'); par=(SIDE[mi[0][0]] in 'RL')==(SIDE[mi[1][0]] in 'RL')
        return q,('par' if par else 'perp')+' · solved half-strip '+('next to' if t else 'away from')+' the bad edge',au if par else ''
    return None
cells=collections.defaultdict(list); rc={}
for i in B:
    fs={feat(b) for b in B[i]}; fs.discard(None)
    assert len(fs)==1,(i,fs); q,n,au=fs.pop()
    rk={'SS':'S|S','OO':'O|O','SO':'S|O','MS':'S|M','MO':'M|O','MM':'M|M'}[q]
    lab=n+(' · auf '+au if au else '')
    cells[rk].append({'n':lab,'c':[i]}); rc[str(i)]=[f"{rk.replace('|','/')} · {lab}",'system']
for k,v in cells.items(): v.sort(key=lambda e:(e['n'],O[e['c'][0]])); print(k,[(O[e['c'][0]],e['n']) for e in v])
labs=[(k,e['n']) for k,v in cells.items() for e in v]; assert len(labs)==len(set(labs)),'collision'
P='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(P))
R['shapes']['D6']={'full':True,'sys':'d6','tables':[{'t':'squares','rows':['S','M','O'],'cols':['S','M','O'],'cells':dict(cells)}]}
R['rc'].update(rc); json.dump(R,open(P,'w'),ensure_ascii=False,separators=(',',':')); print('written')
