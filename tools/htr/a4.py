exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
import collections
S=sys.argv[1] if len(sys.argv)>1 else 'A4'
r=build(S); B=r['B']; sq=r['sq']; print('sq',sq,'hold',r['hold'])
def corners(b,L):
    # number of sides where the two corners of layer L match
    names={'U':[('F1','F3'),('R1','R3'),('B1','B3'),('L1','L3')],'D':[('F7','F9'),('R7','R9'),('B7','B9'),('L7','L9')]}[L]
    return sum(b[x]==b[y] for x,y in names)
def key(b):
    cs=(corners(b,'U'),corners(b,'D'))
    f=[]
    for c,es in sq:
        st=[rel(b,c,e) for e in es]; k='OMS'[sum(st)]
        bad=[efc(e)[0] for e,x in zip(es,st) if not x]
        f.append((k,bad[0] if sum(st)==1 else ''))
    mm=''
    if f[0][0]=='M' and f[1][0]=='M': mm='par' if (f[0][1] in 'FB')==(f[1][1] in 'FB') else 'perp'
    return cs,f[0][0]+f[1][0],mm
res=collections.defaultdict(set)
for i,bs in B.items():
    ks={key(b) for b in bs}
    for k in ks: res[k].add(i)
    if len(ks)>1: print('multi',i,ks)
for k,v in sorted(res.items()): print(k,sorted((i,O[i],TW[i]) for i in v))
for x,y in [('F3','F9'),('R1','R7')]:
    ok=True; lab={}
    for k,v in res.items():
        v=sorted(v)
        if len(v)<2: continue
        vals=[{b[x]==b[y] for b in B[i] if key(b)==k} for i in v]
        if any(len(s)!=1 for s in vals) or vals[0]==vals[1]: ok=False
        else: lab[k]=[(i,O[i],'=' if s=={True} else '≠') for i,s in zip(v,vals)]
    print(x,y,ok)
    if ok:
        for k in sorted(lab): print('  ',k,lab[k])
import json
x,y={'A4':('F3','F9'),'A5':('L2','L8')}[S]
tabs={'SOL':{},'DIAG':{}}; rc={}
for k,v in res.items():
    cs,sqk,mm=k
    if sqk[0]!=sqk[1] and 'SMO'.index(sqk[0])>'SMO'.index(sqk[1]): continue
    t='SOL' if cs==(4,4) else 'DIAG'
    for i in sorted(v,key=lambda i:O[i]):
        e={b[x]==b[y] for b in B[i] if key(b)==k}.pop()
        au=f"{x} {'=' if e else '≠'} {y}" if len(v)==2 else ''
        n=' · '.join(z for z in [mm,au] if z)
        tabs[t].setdefault(sqk[0]+'|'+sqk[1],[]).append({'n':n,'c':[i]})
        rc[str(i)]=[f"{t} {sqk[0]}/{sqk[1]}"+(' '+mm if mm else '')+(' · '+au if au else ''),'system']
p='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(p))
R['shapes'][S]={'full':True,'sys':'a4','tables':[{'t':t,'rows':['S','M','O'],'cols':['S','M','O'],'cells':tabs[t]} for t in ('SOL','DIAG')]}
R['rc'].update(rc); R['leg'][S]={'A4':['Najpierw czy rogi solved czy diag, potem kwadraty ułożone S/M/O (m/m par/perp); auf porównując rogi od kwadratów.'],'A5':['Najpierw czy rogi solved czy diag, potem kwadraty ułożone S/M/O (m/m par/perp); auf: czy 2 krawędzie off na obu ścianach są same czy opposite.']}[S]
json.dump(R,open(p,'w'),ensure_ascii=False,separators=(',',':'))
print('written',len(rc))
