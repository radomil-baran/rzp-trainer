import sys,os
S=sys.argv[1]; XA,YA=sys.argv[2],sys.argv[3]; MTOP=len(sys.argv)>4 and sys.argv[4]=='mtop'
sys.argv=['x',S]
exec(open('/home/claude/htr/rec/a4.py').read().split("for x,y in [('F3','F9')")[0])
import json
def canon(k):
    cs,sqk,mm=k
    if sqk[0]==sqk[1]: return True
    if MTOP and 'M' in sqk: return sqk[0]=='M'
    return 'SMO'.index(sqk[0])<'SMO'.index(sqk[1])
tabs={'SOL':{},'DIAG':{}}; rc={}
for k,v in res.items():
    if not canon(k): continue
    cs,sqk,mm=k; t='SOL' if cs==(4,4) else 'DIAG'
    v=sorted(v,key=lambda i:O[i])
    es=[{b[XA]==b[YA] for b in B[i] if key(b)==k} for i in v]
    if len(v)==2: assert all(len(e)==1 for e in es) and es[0]!=es[1],(k,es)
    rk='|'.join(sorted([sqk[0],sqk[1]],key='SMO'.index))
    for i,e in zip(v,es):
        au=f"{XA} {'=' if e=={True} else '≠'} {YA}" if len(v)==2 else ''
        n=' · '.join(z for z in [mm,au] if z)
        tabs[t].setdefault(rk,[]).append({'n':n,'c':[i]})
        rc[str(i)]=[f"{t} {rk.replace('|','/')}"+(' '+mm if mm else '')+(' · '+au if au else ''),'system']
P='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(P))
R['shapes'][S]={'full':True,'sys':S.lower(),'tables':[{'t':t,'rows':['S','M','O'],'cols':['S','M','O'],'cells':tabs[t]} for t in ('SOL','DIAG')]}
R['rc'].update(rc); json.dump(R,open(P,'w'),ensure_ascii=False,separators=(',',':'))
for t in tabs: print(t,{k:[(O[e['c'][0]],e['n']) for e in v] for k,v in tabs[t].items()})
print('written',S,len(rc))
