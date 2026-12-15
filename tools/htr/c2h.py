import sys
exec(open('c2d.py').read().split("for c in [c for c in cases if c['s']=='C2']:")[0].replace("import sys,collections,json","import collections,json"))
import sys; sys.argv=['x','B2']
exec(open('hole.py').read().split("HIS={")[0])   # B2 helpers: ring, mU, mD, solid, samephys
import pres as PR
HOLD='000010111010010101'
sh={c['id']:c['s'] for c in cases}
cells=collections.defaultdict(list); rc={}
OC={c['id']:c['o'] for c in cases}
for c in [c for c in cases if c['s']=='C2']:
    ks=set()
    for sy in SYMS:
        if 'm' in sy: continue
        for p in ['','U2','D2','U2 D2']:
            st=tr(c['setup'],sy)+' '+p
            if PR.udpat(PR.bits(state(st)))!=HOLD: continue
            b=PR.bits(state(st+' F2'))
            ru,rd=ring(b,mU),ring(b,mD)
            sol=all(x in 'BH' for x in ru+rd)
            au='s' if samephys(b) else 'o'
            if sol:
                row=('S' if rd[2]=='B' else 'O')+('S' if ru[2]=='B' else 'O')
                col=('S' if rd[1]=='B' else 'O')+('S' if ru[1]=='B' else 'O')
                ks.add(('SOL',row,col,au))
            else:
                kd,ku=not solid(b,mD),not solid(b,mU)   # B2: solved = bits differ (flip)
                k={0:'k1',2:'k2'}.get(kd+ku) or ('k3 horseshoe' if kd else 'k3 other')
                gb='bad' if ru[0]==rd[0] else 'good'
                ks.add(('DIAG',gb,k,au))
    assert len(ks)==1,(c['id'],ks); t,r_,c_,a=ks.pop()
    cells[(t,r_,c_)].append((OC[c['id']],c['id'],a))
for k in sorted(cells): print(k,sorted(cells[k]))
print(all(len(v)==2 and v[0][2]!=v[1][2] for v in cells.values()), len(cells))
tabs={'SOL':{},'DIAG':{}}; rc={}
for (t,r_,c_),v in cells.items():
    for o,i,a in sorted(v):
        tabs[t].setdefault(r_+'|'+c_,[]).append({'n':'auf '+a,'c':[i]}); rc[str(i)]=[f"{t} {r_}/{c_} · auf {a}",'system']
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(Pj))
R['shapes']['C2']={'full':True,'sys':'c2','tables':[{'t':'SOL: horseshoe bar, other bar × side bars (horseshoe side, other layer)','rows':['SS','SO','OS','OO'],'cols':['SS','SO','OS','OO'],'cells':tabs['SOL']},{'t':'DIAG','rows':['good','bad'],'cols':['k1','k2','k3 horseshoe','k3 other'],'cells':tabs['DIAG']}]}
R['rc'].update(rc); R['leg']['C2']=['diag: po L2 k1, k2, k3 as usual; ale k3 ma jeszcze k3\' jak solved jest na podkowie. solved: pasek od podkowy/pasek drugi a potem prostopadle od podkowy i na drugiej scianie. auf to krawędzie z pasków.']
json.dump(R,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('written')
