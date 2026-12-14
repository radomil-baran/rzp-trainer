exec(open('/home/claude/htr/rec/b3.py').read().split("S='B3'")[0])
P='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(P))
for s in ['A7','B1','B7']:
    A=R['shapes'][s]; A['sys']='a1'
    for T in A['tables']:
        for k,v in T['cells'].items():
            for e in v:
                e['n']={'par':'aligned','perp':'not aligned'}.get(e['n'],e['n'])
                i=e['c'][0]; R['rc'][str(i)]=[f"{T['t']} {k.replace('|',' / ')}"+(' · '+e['n'] if e['n'] else ''),'system']
# B3 like A3
S='B3'; b_,a_='2e bars beside holes','2e bars at holes'; O_=['s',b_,a_,'H']
sol={}; dg={}; rc={}
for c in cases:
    if c['s']!=S: continue
    ks={(tuple(sorted([ltype(b,'U'),ltype(b,'D')],key=lambda z:(O_+['N','2c']).index(z))),al(b)) for b in PS[c['id']] if udpat(b)==SH[S]}
    assert len(ks)==1; (t1,t2),a=ks.pop()
    if t1 in O_:
        sol.setdefault(t1+'|'+t2,[]).append({'n':'','c':[c['id']]}); rc[str(c['id'])]=['SOL '+t1+' / '+t2,'system']
    else:
        n='aligned' if a else 'not aligned'
        dg.setdefault(t1+'|'+t2,[]).append({'n':n,'c':[c['id']]}); rc[str(c['id'])]=['DIAG '+t1+' / '+t2+' · '+n,'system']
assert all(len(v)==1 for v in sol.values()) and all(len(v)==2 and v[0]['n']!=v[1]['n'] for v in dg.values()),(sol,dg)
for v in dg.values(): v.sort(key=lambda e:e['n'])
R['shapes'][S]={'full':True,'sys':'a3','tables':[{'t':'SOL','rows':O_,'cols':O_,'cells':sol},{'t':'DIAG','rows':['N','2c'],'cols':['N','2c'],'cells':dg}]}
R['rc'].update(rc)
json.dump(R,open(P,'w'),ensure_ascii=False,separators=(',',':'))
print(sol.keys(),dg.keys())
