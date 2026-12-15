exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
import itertools
S='C8'
cs=[c for c in cases if c['s']==S]
P={c['id']:pres_all(c['setup']) for c in cs}
pc=collections.Counter(pattern(b) for v in P.values() for b in v)
print([p for p in pc if p.startswith('000011111')])
HOLD='000011111111110000'
B={i:[b for b in P[i] if pattern(b)==HOLD] for i in P}
print('pres',collections.Counter(len(v) for v in B.values()))
LAY={'U':('U9',['U8','U6'],'U7','U8'),'D':('D1',['D2','D4'],'D3','D2')}
def lt(b,L):
    c,es,x,xe=LAY[L]
    st=[rel(b,c,e) for e in es]; k='OMS'[sum(st)]
    bad=[e for e,s_ in zip(es,st) if not s_]
    m=('F' if bad and bad[0] in ('U8','D2') else 'R') if sum(st)==1 else ''
    return (k.lower(),'s' if rel(b,x,xe) else 'o',m)
def key(b):
    u,d=lt(b,'U'),lt(b,'D'); return tuple(sorted([u,d]))
cell=collections.defaultdict(set)
for i in B:
    for b in B[i]: cell[key(b)].add(i)
for k in sorted(cell): print(k,sorted((O[i],i,TW[i]) for i in cell[k]))
print('=== auf')
ALL=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
hits=[]
for x,y in itertools.combinations(ALL,2):
    ok=True
    for k,v in cell.items():
        vals=[{b[x]==b[y] for b in B[i] if key(b)==k} for i in v]
        if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: ok=False;break
    if ok: hits.append((x,y))
print(hits)
print('=== build')
def name(t):
    k,x,m=t
    if k=='m': return 'm'+x, 'm'+x+('o' if m=='F' else 's')
    return k+x, k+x
ORD=['ss','so','os','oo','ms','mo']
tabs={}; rc={}
for k,v in cell.items():
    (a,af),(b_,bf)=[name(t) for t in k]
    if ORD.index(a)>ORD.index(b_): a,b_,af,bf=b_,a,bf,af
    sub=f"{af}/{bf}" if a[0]=='m' and b_[0]=='m' else ''
    for i in sorted(v,key=lambda i:O[i]):
        e,={b['F3']==b['F7'] for b in B[i]}
        n=' · '.join(z for z in [sub,'auf '+('s' if e else 'o')] if z)
        tabs.setdefault(a+'|'+b_,[]).append({'n':n,'c':[i]}); rc[str(i)]=[f"{a}/{b_} · {n}",'system']
for k,v in tabs.items(): v.sort(key=lambda e:(e['n'].split(' · ')[0] if '/' in e['n'] else '',O[e['c'][0]]))
print({k:[(O[e['c'][0]],e['n']) for e in v] for k,v in tabs.items()})
import json
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; Rj=json.load(open(Pj))
Rj['shapes']['C8']={'full':True,'sys':'c8','tables':[{'t':'layers (square, corner outside the square)','rows':ORD,'cols':ORD,'cells':tabs}]}
Rj['rc'].update(rc); Rj['leg']['C8']=['Nierzutujące się P. Patrzymy przy shapie P na kwadrat i potem poza kwadratem na róg czy jest solved czy opp do krawędzi. ms: mso lub mss, mo: moo lub mos. AUF jeszcze nie wiem.']
json.dump(Rj,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written',len(rc))
