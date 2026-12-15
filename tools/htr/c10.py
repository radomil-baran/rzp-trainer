exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
import itertools
S='C10'
cs=[c for c in cases if c['s']==S]
P={c['id']:pres_all(c['setup']) for c in cs}
pc=collections.Counter(pattern(b) for v in P.values() for b in v)
print([p for p in pc if p.startswith('000011111')])
H1=('000011111101011010','000011111010110101'); H2=('000110111010011101','000110111101110010')
def lt(b,c,es,x,xe,front):
    st=[rel(b,c,e) for e in es]; k='OMS'[sum(st)]
    bad=[e for e,s_ in zip(es,st) if not s_]
    m=('o' if bad[0]==front else 's') if sum(st)==1 else ''
    return k.lower()+('s' if rel(b,x,xe) else 'o')+((' '+m) if m else '')
def key(b):
    p=pattern(b)
    if p in H1: return (lt(b,'U9',['U8','U6'],'U7','U8','U8'), lt(b,'U1',['U2','U4'],'U3','U2','U2'))
    return (lt(b,'U7',['U8','U4'],'U9','U8','U8'), lt(b,'U3',['U2','U6'],'U1','U2','U2'))
B={i:[b for b in P[i] if pattern(b) in H1+H2] for i in P}
cell=collections.defaultdict(set); bad=0
for i in B:
    ks={key(b) for b in B[i]}
    if len(ks)>1: bad+=1
    for k in ks: cell[k].add(i)
print('pres',collections.Counter(len(v) for v in B.values()),'inconsistent',bad,'cells',len(cell),collections.Counter(len(v) for v in cell.values()),'twins',all(len(v)==2 and TW[min(v)]==max(v) for v in cell.values()))
for k in sorted(cell): print('  ',k,sorted(O[i] for i in cell[k]))
print('=== auf')
MIR={'F1':'F3','F3':'F1','F2':'F2','F7':'F9','F9':'F7','F8':'F8','B1':'B3','B3':'B1','B2':'B2','B7':'B9','B9':'B7','B8':'B8',
     'R1':'L3','R2':'L2','R3':'L1','R7':'L9','R8':'L8','R9':'L7','L1':'R3','L2':'R2','L3':'R1','L7':'R9','L8':'R8','L9':'R7'}
ALL=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
def cmp(b,x,y):
    if pattern(b) in H2: x,y=MIR[x],MIR[y]
    return b[x]==b[y]
hits=[]
for x,y in itertools.combinations(ALL,2):
    ok=True
    for k,v in cell.items():
        vals=[{cmp(b,x,y) for b in B[i] if key(b)==k} for i in v]
        if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: ok=False;break
    if ok: hits.append((x,y))
print(hits)
ORD=['ss','so','os','oo','ms s','ms o','mo s','mo o']
tabs={}; rc={}
for k,v in cell.items():
    for i in sorted(v,key=lambda i:O[i]):
        e,={cmp(b,'F2','B2') for b in B[i] if key(b)==k}
        n='auf '+('o' if e else 's')
        tabs.setdefault(k[0]+'|'+k[1],[]).append({'n':n,'c':[i]}); rc[str(i)]=[f"P {k[0]} · other-colour P {k[1]} · {n}",'system']
for v in tabs.values(): assert len(v)==2 and v[0]['n']!=v[1]['n']
import json
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; Rj=json.load(open(Pj))
Rj['shapes']['C10']={'full':True,'sys':'c10','tables':[{'t':'U: the P (rows) × the other-colour P on the same side (columns)','rows':ORD,'cols':ORD,'cells':tabs,'full':True}]}
Rj['rc'].update(rc); Rj['leg']['C10']=['P/krzesło dobre albo L/krzesło dobre. Kształt na P jak w C7/C8, potem kształt na drugim kolorze na ścianie z P. AUF nie wiem.']
json.dump(Rj,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written',len(rc),{k:[(O[e['c'][0]],e['n']) for e in v] for k,v in list(tabs.items())[:6]})
