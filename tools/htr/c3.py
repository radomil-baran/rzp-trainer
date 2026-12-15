exec(open('c2d.py').read().split("for c in [c for c in cases if c['s']=='C2']:")[0])
import pres as PR, itertools
X2={f+str(i):{'F':'B','B':'F','R':'R','L':'L'}[f]+str(10-i) for f in 'FRBL' for i in range(1,10)}
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
def ringU(b): return ''.join(tri(b[F+'1'],b[F+'2'],b[F+'3']) for F in 'FRBL')
def ringDf(b): return ''.join(tri(b[F+'7'],b[F+'8'],b[F+'9']) for F in 'FRBL')   # D seen from the front, same side order
S='C3'
pats=collections.Counter(); R1={}
for c in [c for c in cases if c['s']==S]:
    for sy in SYMS:
        if 'm' in sy: continue
        for p in ['','U2','D2','U2 D2']:
            st=tr(c['setup'],sy)+' '+p
            pat=PR.udpat(PR.bits(state(st))); pats[pat]+=1
            if pat=='000010111000010111': R1.setdefault(c['id'],set()).add((ringU(PR.bits(state(st))),ringDf(PR.bits(state(st)))))
print(pats.most_common(6))
TWm={int(k):v for k,v in json.load(open('/home/claude/rzp-trainer/data/htr_rec.json'))['tw'].items()}
OC={c['id']:c['o'] for c in cases}
seen=set()
for i in sorted(R1,key=lambda i:sorted(R1[i])):
    if i in seen: continue
    j=TWm[i]; seen|={i,j}; print(i,OC[i],sorted(R1[i]),'<->',j,OC[j],sorted(R1.get(j,[])))
print('=== search')
B={}
for c in [c for c in cases if c['s']==S]:
    for sy in SYMS:
        if 'm' in sy: continue
        for p in ['','U2','D2','U2 D2']:
            st=tr(c['setup'],sy)+' '+p
            b=PR.bits(state(st))
            if PR.udpat(b)=='000010111000010111': B.setdefault(c['id'],[]).append(b)
UD={f+str(i):f+str(i+6) for f in 'FRBL' for i in (1,2,3)}
def isdiag(i): return all(x in 'Pp' for x in ringU(B[i][0])+ringDf(B[i][0]))
dg=[i for i in B if isdiag(i)]; sl=[i for i in B if not isdiag(i)]
ST=[f+str(i) for f in 'FRBL' for i in (1,2,3)]
def ok(ids,fn):
    g=collections.defaultdict(list)
    for i in ids:
        v={fn(b) for b in B[i]}
        if len(v)!=1: return False
        g[v.pop()].append(i)
    return all(len(x)==2 and TWm[x[0]]==x[1] for x in g.values())
hs=lambda b:(b['F1']==b['F2'])==(b['F7']==b['F8'])
found=[]
for x,y in itertools.combinations(ST,2):
    kb=lambda b,x=x,y=y:(b[x]==b[y])+(b[UD[x]]==b[UD[y]])
    if ok(dg,lambda b:(kb(b),hs(b))): found.append((x,y))
print('DIAG k-bit pairs with horseshoe cmp:',found)
DR=[UD[x] for x in ST]
kbs=[(x,y) for x,y in itertools.combinations(ST,2)]
hss=[('x',a,c) for a in ST for c in DR]
res=[]
for x,y in kbs:
    kb=lambda b,x=x,y=y:(b[x]==b[y])+(b[UD[x]]==b[UD[y]])
    for _,a,c in hss:
        if ok(dg,lambda b:(kb(b),b[a]==b[c])): res.append(((x,y),(a,c)))
print(len(res),res[:15])
def sep(ids,fn):
    vals={}
    for i in ids:
        v={fn(b) for b in B[i]}
        if len(v)!=1: return False
        vals[i]=v.pop()
    return len(set(vals.values()))==len(ids)
# k-bit R2 vs B2 style, horseshoe cmp F1F2 vs F7F8, then any AUF pair
kb=lambda b:(b['R2']==b['B2'])+(b['R8']==b['B8'])
print('k groups',collections.Counter(len({kb(b) for b in B[i]}) for i in dg))
for i in dg: print(i,OC[i],TWm[i],{(kb(b),hs(b),b['F2']==b['F8']) for b in B[i]})
print('=== redo')
dg=[i for i in B if ringU(B[i][0])[0] in 'Pp']; sl=[i for i in B if i not in dg]
print(len(dg),len(sl))
res=[]
for x,y in kbs:
    kb=lambda b,x=x,y=y:(b[x]==b[y])+(b[UD[x]]==b[UD[y]])
    if ok(dg,lambda b:(kb(b),hs(b))): res.append((x,y))
print('diag k with hs:',res)
print('=== build')
g=lambda t:t in 'Bp'
def solkey(b):
    ru,rd=ringU(b),ringDf(b)
    a=[('S' if ru[0]=='B' else 'O','S' if g(ru[1]) else 'O'),('S' if rd[0]=='B' else 'O','S' if g(rd[1]) else 'O')]
    a.sort(key=lambda z:('SO'.index(z[0]),'SO'.index(z[1])))
    return a[0][0]+a[1][0], a[0][1]+a[1][1]
def diagkey(b):
    k=(b['R2']==b['B2'])+(b['R8']==b['B8'])
    return {0:'k1',2:'k2',1:'k3'}[k], 'same' if hs(b) else 'different'
aufs=[(x,y) for x in ['F2','R2','B2','L2'] for y in ['F8','R8','B8','L8']]
for name,ids,kf in (('SOL',sl,solkey),('DIAG',dg,diagkey)):
    print(name,'ok',ok(ids,kf))
    for x,y in aufs:
        good=True
        for grp in collections.defaultdict(list,{}).values(): pass
        G=collections.defaultdict(list)
        for i in ids: G[next(iter({kf(b) for b in B[i]}))].append(i)
        for v in G.values():
            vals=[{b[x]==b[y] for b in B[i]} for i in v]
            if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: good=False;break
        if good: print('  auf',x,y)
tabs={'SOL':{},'DIAG':{}}; rc={}
for name,ids,kf in (('SOL',sl,solkey),('DIAG',dg,diagkey)):
    for i in sorted(ids,key=lambda i:OC[i]):
        (r_,c_),=list({kf(b) for b in B[i]}); a,=list({'s' if b['F2']==b['F8'] else 'o' for b in B[i]})
        tabs[name].setdefault(r_+'|'+c_,[]).append({'n':'auf '+a,'c':[i]}); rc[str(i)]=[f"{name} {r_}/{c_} · auf {a}",'system']
for t in tabs: print(t,{k:[(OC[e['c'][0]],e['n']) for e in v] for k,v in tabs[t].items()})
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(Pj))
R['shapes']['C3']={'full':True,'sys':'c3','tables':[{'t':'SOL: horseshoe bars × side edges','rows':['SS','SO','OO'],'cols':['SS','SO','OS','OO'],'cells':tabs['SOL']},{'t':'DIAG','rows':['k1','k2','k3'],'cols':['same','different'],'cells':tabs['DIAG']}]}
R['rc'].update(rc); R['leg']['C3']=['Takie jak C1 itd, k1, k2, k3 i na solved podkowy; na k1 k2 k3 podkowy porównanie; auf to krawędzie z pasków od podkowy.']
json.dump(R,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written')
