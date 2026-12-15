exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
import itertools
S='C9'
cs=[c for c in cases if c['s']==S]
P={c['id']:pres_all(c['setup']) for c in cs}
pc=collections.Counter(pattern(b) for v in P.values() for b in v)
print([p for p in pc if p.startswith('000011111')])
for HOLD in ['000011111010011101','000011111101110010']:
    B={i:[b for b in P[i] if pattern(b)==HOLD] for i in P}
    def lt(b,c,es,x,xe,front):
        st=[rel(b,c,e) for e in es]; k='OMS'[sum(st)]
        bad=[e for e,s_ in zip(es,st) if not s_]
        m=('o' if bad[0]==front else 's') if sum(st)==1 else ''
        return k.lower()+('s' if rel(b,x,xe) else 'o')+((' '+m) if m else '')
    def key(b): return (lt(b,'U9',['U8','U6'],'U7','U8','U8'), lt(b,'U1',['U2','U4'],'U3','U2','U2'))
    cell=collections.defaultdict(set); bad=0
    for i in B:
        ks={key(b) for b in B[i]}
        if len(ks)>1: bad+=1
        for k in ks: cell[k].add(i)
    print(HOLD,'pres',collections.Counter(len(v) for v in B.values()),'inconsistent',bad,'cells',len(cell),collections.Counter(len(v) for v in cell.values()),'twins',all(len(v)==2 and TW[min(v)]==max(v) for v in cell.values()))
    for k in sorted(cell)[:40]: print('  ',k,sorted(O[i] for i in cell[k]))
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
ORD=['ss','so','os','oo','ms s','ms o','mo s','mo o']
tabs={}; rc={}
for k,v in cell.items():
    for i in sorted(v,key=lambda i:O[i]):
        e,={b['F3']==b['F9'] for b in B[i] if key(b)==k}
        n='auf '+('s' if e else 'o')
        tabs.setdefault(k[0]+'|'+k[1],[]).append({'n':n,'c':[i]}); rc[str(i)]=[f"P {k[0]} · other-colour P {k[1]} · {n}",'system']
for v in tabs.values(): assert len(v)==2 and v[0]['n']!=v[1]['n']
import json
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; Rj=json.load(open(Pj))
Rj['shapes']['C9']={'full':True,'sys':'c9','tables':[{'t':'U: the P (rows) × the other-colour P on the same side (columns)','rows':ORD,'cols':ORD,'cells':tabs}]}
Rj['rc'].update(rc); Rj['leg']['C9']=['P/krzesło złe albo L/krzesło złe. Kształt na P jak w C7/C8 czyli ss, so, os, oo, ms, mo gdzie ms mo mogą być mss, mso, mos, moo; potem kształt na drugim kolorze na ścianie z P. AUF nie wiem.']
json.dump(Rj,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written',len(rc))
