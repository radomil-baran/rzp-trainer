exec(open('c6f.py').read().split("print('=== fit')")[0])
OC={c['id']:c['o'] for c in cases}
def cls(r):
    fb=r[0] in 'BH'; rl=r[1] in 'BH'
    return {(True,True):'SOL',(False,True):'RL',(True,False):'FB',(False,False):'DIAG'}[(fb,rl)]
own=collections.defaultdict(set); K={}
for i,v in sig.items():
    K[i]=set()
    for u,d in v:
        k=(cls(u),u[0],d[0],u[1],d[1]); K[i].add(k); own[k].add(i)
print('collisions',[ (k,v) for k,v in own.items() if len(v)>1])
for i in sorted(K,key=lambda i:(min(K[i]),OC[i])): print(i,OC[i],sorted(K[i]))
print('=== relative')
def rows(a,b_):
    if a in 'BH': return {'BB':'bar/bar','HH':'headl/headl'}.get(a+b_,'bar/headl')
    return 'same' if a==b_ else 'opposite'
def rk(k):
    c,fu,fd,ru,rd=k
    cross=(fu in 'Bp')==(ru in 'BP')
    return (c,rows(fu,fd),rows(ru,rd),'x' if cross else 'o')
own2=collections.defaultdict(set)
for i in K:
    for k in K[i]: own2[rk(k)].add(i)
coll=[(k,v) for k,v in own2.items() if len(v)>1]
print('collisions',coll)
# which cells need the cross bit
base=collections.defaultdict(set)
for i in K:
    for k in K[i]: base[rk(k)[:3]].add(i)
print('need cross:',[k for k,v in base.items() if len(v)>1])
print('consistent per case:',all(len({rk(k) for k in K[i]})==1 for i in K))
print('=== canonical')
ORDL={'B':0,'P':0,'H':1,'p':1}
def can(i): return min(K[i],key=lambda k:(ORDL[k[1]],ORDL[k[3]],ORDL[k[2]],ORDL[k[4]]))
C={i:can(i) for i in K}
print('unique',len(set(C.values()))==32)
NM={'B':'bar','H':'headl','P':'pair L','p':'pair R'}
NR={'B':'bar','H':'headl','P':'pair front','p':'pair back'}
tabs=collections.defaultdict(dict); rows_=collections.defaultdict(list); cols_=collections.defaultdict(list)
TT={'SOL':'F and R: bars / headlights','RL':'F: pairs, R: bars / headlights','FB':'F: bars / headlights, R: pairs','DIAG':'F and R: pairs'}
rc={}
for i,(c,fu,fd,ru,rd) in sorted(C.items(),key=lambda x:x[1]):
    r_=NM[fu]+' / '+NM[fd]; c_=NR[ru]+' / '+NR[rd]
    if r_ not in rows_[c]: rows_[c].append(r_)
    if c_ not in cols_[c]: cols_[c].append(c_)
    tabs[c][r_+'|'+c_]=[{'n':'','c':[i]}]; rc[str(i)]=[f"F {r_} · R {c_}",'system']
for c in tabs: print(c,len(rows_[c]),'x',len(cols_[c]),{k:OC[v[0]['c'][0]] for k,v in tabs[c].items()})
import json
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; Rj=json.load(open(Pj))
Rj['shapes']['C6']={'full':True,'sys':'c6','tables':[{'t':TT[c],'rows':rows_[c],'cols':cols_[c],'cells':tabs[c]} for c in ('SOL','RL','FB','DIAG')]}
Rj['rc'].update(rc); json.dump(Rj,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written')
