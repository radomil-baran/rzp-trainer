import sys; sys.argv=['x','C6','B3']
exec(open('cm2.py').read().split("n=len(")[0])
import itertools
HOLDC='001110001001110001'
v=combo[(HOLDC,'R2')]
inv=collections.defaultdict(list)
for i,x in v.items(): inv[next(iter(x))].append(i)
Bc=collections.defaultdict(list)
for c in [c for c in cases if c['s']=='C6']:
    for sy in SYMS:
        if 'm' in sy: continue
        for p in ['','U2','D2','U2 D2']:
            st=tr(c['setup'],sy)+' '+p; b=PR.bits(state(st))
            if PR.udpat(b)==HOLDC: Bc[c['id']].append(b)
ALL=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
hits=[]
for x,y in itertools.combinations(ALL,2):
    ok=True
    for j,l in inv.items():
        vals=[{b[x]==b[y] for b in Bc[i]} for i in l]
        if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: ok=False;break
    if ok: hits.append((x,y))
print('extra bit',hits)
print({j:[(i,OC[i]) for i in l] for j,l in list(inv.items())[:5]}, 'B3 cells', [cellof.get(j) for j in list(inv)[:5]])
Rj=json.load(open('/home/claude/rzp-trainer/data/htr_rec.json'))
out=[]; rc={}
for T in Rj['shapes']['B3']['tables']:
    cc={}
    for k,v in T['cells'].items():
        for e in v:
            j=e['c'][0]
            for i in sorted(inv.get(j,[]),key=lambda i:OC[i]):
                eq,={b['L2']==b['L8'] for b in Bc[i]}
                n=' · '.join(z for z in [e['n'],'UL = DL' if eq else 'UL ≠ DL'] if z)
                cc.setdefault(k,[]).append({'n':n,'c':[i]})
                rc[str(i)]=[f"after R2 as B3: {T['t']} {k.replace('|',' / ')} · {n}",'system']
    out.append({'t':T['t'],'rows':T['rows'],'cols':T['cols'],'cells':cc})
assert len(rc)==32
for T in out: print(T['t'],{k:[(OC[e['c'][0]],e['n']) for e in v] for k,v in T['cells'].items()})
Rj['shapes']['C6']={'full':True,'sys':'c6','tables':out}; Rj['rc'].update(rc)
json.dump(Rj,open('/home/claude/rzp-trainer/data/htr_rec.json','w'),ensure_ascii=False,separators=(',',':')); print('written')
