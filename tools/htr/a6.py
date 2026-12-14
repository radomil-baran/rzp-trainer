exec(open('/home/claude/htr/rec/a2u.py').read().split("for k,v in sorted(table(")[0].replace("s='A2'","s='A6'"))
import collections,itertools
print('UtoD',{k:UtoD[k] for k in ['F1','F2','B2','R1','R2']})
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
ORD=['B','L','F','R']   # U hole at back
def ring(b,L):
    m=(lambda n:n) if L=='U' else (lambda n:UtoD[n])
    return ''.join(tri(b[m(F+'1')],b[m(F+'2')],b[m(F+'3')]) for F in ORD)
res=collections.defaultdict(list)
for cid in ids:
    ks=set()
    for b in PS[cid]:
        if udpat(b)!=SH[s]: continue
        ks.add((ring(b,'U'),ring(b,'D')))
    res[tuple(sorted(ks))].append((cid,O[cid],TW[cid]))
for k,v in sorted(res.items()): print(k,v)
SIDE={'U':{'hole':'B','opp':'F','l':'L','r':'R'}}
def lay(b,L):
    r=ring(b,L); return r
his={('SS','SS'):[6,7],('SS','OO'):[8,9],('SS','SO'):[7,8],('SO','SS'):[5,6],('SO','OO'):[7,7],('SO','SO'):[9,9],('SO','OS'):[9,9],('OO','SS'):[7,7],('OO','OO'):[9,9],('OO','SO'):[8,9]}
def solkey(b):
    ru,rd=ring(b,'U'),ring(b,'D')
    X={'U':'S' if ru[2]=='B' else 'O','D':'S' if rd[2]=='B' else 'O'}
    Y={'U':'S' if ru[1]=='B' else 'O','D':'S' if rd[1]=='B' else 'O'}
    if X['U']!=X['D']:
        f='U' if X['U']=='S' else 'D'; o='D' if f=='U' else 'U'
        return ('SO',Y[f]+Y[o])
    return (X['U']+X['D'],''.join(sorted(Y['U']+Y['D'],key='SO'.index)))
cell=collections.defaultdict(set)
for cid in ids:
    if not all(headl(b,UR)==4 for b in PS[cid]): continue
    ks={solkey(b) for b in PS[cid] if udpat(b)==SH[s]}
    for k in ks: cell[k].add(cid)
for k in sorted(cell): print(k,sorted((O[i],i) for i in cell[k]),'his',his.get(k))
tags={('SS','SS'):'s',('SS','OO'):'s',('SS','SO'):'s',('SO','SS'):'s',('OO','SO'):'s'}
C={'hole B2~F8':('B2','F8'),'opp F2~B8':('F2','B8'),'R2~R8':('R2','R8'),'L2~L8':('L2','L8'),'R2~L8':('R2','L8')}
for n,(x,y) in C.items():
    ok=True; tagok=True
    for k,v in cell.items():
        v=sorted(v,key=lambda i:O[i])
        vals=[{b[x]==b[y] for b in PS[i] if udpat(b)==SH[s] and solkey(b)==k} for i in v]
        if any(len(q)!=1 for q in vals) or vals[0]==vals[1]: ok=False;break
        if k in tags and O[v[0]]<O[v[1]]:
            if ('s' if vals[0]=={True} else 'o')!=tags[k]: tagok=False
    print(n,ok,tagok)
print('---')
for n,(x,y) in C.items():
    agree=[]
    for k,t in tags.items():
        v=sorted(cell[k],key=lambda i:O[i])
        e={b[x]==b[y] for b in PS[v[0]] if udpat(b)==SH[s] and solkey(b)==k}.pop()
        agree.append(('s' if e else 'o')==t)
    print(n,agree)
print('--- k bit')
st=['F1','F2','F3','R1','R2','R3','B1','B2','B3','L1','L2','L3']
cand=collections.Counter(); tot=0
for cid in ids:
    for b in PS[cid]:
        if udpat(b)!=SH[s] or headl(b,UR)!=0: continue
        for L in 'UD':
            m=(lambda n:n) if L=='U' else (lambda n:UtoD[n])
            r=ring(b,L); bit=r in ('PpPp','pPpP') or (r[2]!=r[0] and r[1]==r[0])  # 2c or odd-at-opposite
            tot+=1
            for x,y in itertools.combinations(st,2):
                if (b[m(x)]==b[m(y)])==bit: cand[(x,y)]+=1
print([k for k,v in cand.items() if v==tot])
print('--- build')
import json
def diagkey(b):
    k=[b[m('F2')]==b[m('R2')] for m in ((lambda n:n),(lambda n:UtoD[n]))]
    col={0:'k1',2:'k2',1:'k3'}[sum(k)]
    ru,rd=ring(b,'U'),ring(b,'D')
    row='bad' if ru[0]==rd[0] else 'good'
    return (row,col)
def auf(b): return 's' if b['F2']!=b['B8'] else 'o'   # physical same colour (opposite faces)
tabs={'SOL':{},'DIAG':{}}; rc={}
for cid in ids:
    sol=all(headl(b,UR)==4 for b in PS[cid])
    bs=[b for b in PS[cid] if udpat(b)==SH[s]]
    ks={(solkey(b) if sol else diagkey(b),auf(b)) for b in bs}
    assert len(ks)==1,(cid,ks)
    (r_,c_),a=ks.pop(); t='SOL' if sol else 'DIAG'
    tabs[t].setdefault(r_+'|'+c_,[]).append({'n':'auf '+a,'c':[cid]})
    rc[str(cid)]=[f"{t} {r_}/{c_} · auf {a}",'system']
for t in tabs:
    for k,v in tabs[t].items():
        assert len(v)==2 and v[0]['n']!=v[1]['n'],(t,k,v)
        v.sort(key=lambda e:O[e['c'][0]])
hisd={('good','k1'):[6,6],('good','k2'):[3,4],('good','k3'):[8,8],('bad','k1'):[9,9],('bad','k2'):[9,9],('bad','k3'):[6,7]}
for k,v in hisd.items(): assert sorted(O[e['c'][0]] for e in tabs['DIAG'][k[0]+'|'+k[1]])==v,k
print('tags',{k:[e['n'] for e in v] for k,v in tabs['DIAG'].items()})
p='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(p))
R['shapes']['A6']={'full':True,'sys':'a6','tables':[{'t':'SOL','rows':['SS','SO','OO'],'cols':['SS','OO','SO','OS'],'cells':tabs['SOL']},{'t':'DIAG','rows':['good','bad'],'cols':['k1','k2','k3'],'cells':tabs['DIAG']}]}
R['rc'].update(rc); json.dump(R,open(p,'w'),ensure_ascii=False,separators=(',',':')); print('written')
