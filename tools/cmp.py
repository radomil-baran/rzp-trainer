import sys,collections
sys.path.insert(0,'/home/claude/cube'); sys.path.insert(0,'/home/claude/dd')
from lib import *
from cube import *
from tables import coc,Ec,COMB
import io,contextlib
drm=sys.argv[1]
core=load(f'/home/claude/dd/c{drm}.txt')
cases=collections.defaultdict(list)
for l in open(f'/home/claude/evanbrown96/drm_doc/public/{drm}_db_input.csv'):
    p=l.rstrip('\r\n').split(',')
    if p[0]=='solution' and len(p)>5 and p[2]: cases[int(p[1])].append((int(p[2]),p[5]))
def inv(s):
    out=[]
    for m in reversed(s.split()):
        out.append(m[0] if m.endswith("'") else (m if m.endswith('2') else m+"'"))
    return ' '.join(out)
stat=collections.Counter(); ex=[]
for cid,sols in cases.items():
    X=state(inv(sols[0][1])); k=coc(X.co)*495+Ec(X.ep)
    mine=set(' '.join(s) for s in mode1(core,k,7))
    ev=set(s for L,s in sols if L<=7)
    # normalise Evan's (cubejs style) not needed
    stat['cases']+=1
    stat['same']+= mine==ev
    stat['only_mine']+=len(mine-ev); stat['only_evan']+=len(ev-mine)
    if ev-mine and len(ex)<5: ex.append(('evan_only',cid,sorted(ev-mine)[:3]))
    if mine-ev and len(ex)<10: ex.append(('mine_only',cid,sorted(mine-ev)[:3]))
    eopt=min(L for L,s in sols); mopt=min([len(s) for s in mode1(core,k,9)] or [99])
    stat["opt_match" if eopt==mopt or (eopt>7 and mopt==99) else "opt_diff"]+=1
    if not (eopt==mopt or (eopt>7 and mopt==99)) and len(ex)<14: ex.append(("opt",cid,eopt,mopt))
print(stat); 
for e in ex: print(e)
