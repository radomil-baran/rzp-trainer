import sys
S=sys.argv[1]
exec(open('/home/claude/htr/rec/a2u.py').read().split("for k,v in sorted(table(")[0].replace("s='A2'",f"s='{S}'"))
import collections,itertools,json
p=SH[s]; U=p[:9]
edges={'B':U[1],'L':U[3],'R':U[5],'F':U[7]}
odd=[k for k,v in edges.items() if list(edges.values()).count(v)==1][0]
R4=['F','R','B','L']; i=R4.index(odd); ORD=R4[i:]+R4[:i]
print(S,'odd',odd,'ORD',ORD,'UtoD',{k:UtoD[k] for k in ['F1','F2','B2','R2']})
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
mU=lambda n:n; mD=lambda n:UtoD[n]
def ring(b,m): return ''.join(tri(b[m(F+'1')],b[m(F+'2')],b[m(F+'3')]) for F in ORD)
def solkey(b):
    ru,rd=ring(b,mU),ring(b,mD)
    X={'U':'S' if ru[2]=='B' else 'O','D':'S' if rd[2]=='B' else 'O'}
    Y={'U':'S' if ru[1]=='B' else 'O','D':'S' if rd[1]=='B' else 'O'}
    if X['U']!=X['D']:
        f='U' if X['U']=='S' else 'D'; o='D' if f=='U' else 'U'
        return ('SO',Y[f]+Y[o])
    return (X['U']+X['D'],''.join(sorted(Y['U']+Y['D'],key='SO'.index)))
OPP=ORD[2]+'2'
def solid(b,m): return b[m(OPP)]==b[m(ORD[1]+'2')]
def diagkey(b,flip):
    k=[solid(b,m)!=flip for m in (mU,mD)]
    col={0:'k1',2:'k2',1:'k3'}[sum(k)]
    ru,rd=ring(b,mU),ring(b,mD)
    return ('bad' if ru[0]==rd[0] else 'good',col)
x,y=OPP,UtoD[OPP]
samephys=lambda b:(b[x]==b[y]) if x[0]==y[0] else (b[x]!=b[y])
def build(flip=False):
    tabs={'SOL':{},'DIAG':{}}; rc={}
    for cid in ids:
        sol=all(headl(b,UR)==4 for b in PS[cid])
        bs=[b for b in PS[cid] if udpat(b)==SH[s]]
        ks={(solkey(b) if sol else diagkey(b,flip),'s' if samephys(b) else 'o') for b in bs}
        assert len(ks)==1,(cid,ks)
        (r_,c_),a=ks.pop(); t='SOL' if sol else 'DIAG'
        tabs[t].setdefault(r_+'|'+c_,[]).append({'n':'auf '+a,'c':[cid]})
        rc[str(cid)]=[f"{t} {r_}/{c_} · auf {a}",'system']
    for t in tabs:
        for k,v in tabs[t].items():
            assert len(v)==2 and v[0]['n']!=v[1]['n'],(t,k,v)
            v.sort(key=lambda e:(O[e['c'][0]],e['n']))
    return tabs,rc
HIS={'B2':{'DIAG':{'good|k1':(3,4,'s'),'good|k2':(6,6,''),'good|k3':(8,8,''),'bad|k1':(9,9,''),'bad|k2':(9,9,''),'bad|k3':(6,7,'s')},
           'SOL':{'SS|SS':(6,7,'s'),'SS|OO':(8,9,'s'),'SS|SO':(8,8,''),'SO|SS':(5,6,'s'),'SO|OO':(7,7,''),'SO|SO':(9,9,''),'SO|OS':(9,9,''),'OO|SS':(7,7,''),'OO|OO':(9,9,''),'OO|SO':(8,9,'s')}},
     'B6':{'DIAG':{'good|k1':(6,6,''),'good|k2':(5,6,'s'),'good|k3':(8,8,''),'bad|k1':(9,9,''),'bad|k2':(9,9,''),'bad|k3':(8,9,'s')},
           'SOL':{'SS|SS':(7,8,'s'),'SS|OO':(7,7,''),'SS|SO':(7,8,'s'),'SO|SS':(6,7,'o'),'SO|OO':(6,7,'s'),'SO|SO':(9,9,''),'SO|OS':(9,9,''),'OO|SS':(9,9,''),'OO|OO':(9,9,''),'OO|SO':(8,9,'s')}},
     'A6':{'DIAG':{'good|k1':(6,6,''),'good|k2':(3,4,'s'),'good|k3':(8,8,''),'bad|k1':(9,9,''),'bad|k2':(9,9,''),'bad|k3':(6,7,'s')},'SOL':{}}}
for flip in (False,True):
    tabs,rc=build(flip); bad=[]
    for t,cells in HIS.get(S,{}).items():
        for k,(a,b_,tag) in cells.items():
            v=tabs[t].get(k)
            if not v or sorted(O[e['c'][0]] for e in v)!=[a,b_]: bad.append((t,k,'len',[(O[e['c'][0]],e['n']) for e in v] if v else None,(a,b_))); continue
            if tag and a!=b_ and v[0]['n']!='auf '+tag: bad.append((t,k,'tag',[(O[e['c'][0]],e['n']) for e in v],tag))
    print('flip',flip,'mismatches',len(bad)); [print('  ',x_) for x_ in bad]
if len(sys.argv)>2:
    tabs,rc=build(sys.argv[2]=='flip')
    P='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(P))
    R['shapes'][S]={'full':True,'sys':'hole','tables':[{'t':'SOL','rows':['SS','SO','OO'],'cols':['SS','OO','SO','OS'],'cells':tabs['SOL']},{'t':'DIAG','rows':['good','bad'],'cols':['k1','k2','k3'],'cells':tabs['DIAG']}]}
    R['rc'].update(rc); json.dump(R,open(P,'w'),ensure_ascii=False,separators=(',',':')); print('written',S)
