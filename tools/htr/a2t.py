exec(open('/home/claude/htr/rec/a2.py').read().split("for s in ['A2'")[0])
import itertools
ROWS_={'U':{'F':('F1','F2','F3'),'R':('R1','R2','R3'),'B':('B1','B2','B3'),'L':('L1','L2','L3')},
      'D':{'F':('F7','F8','F9'),'R':('R7','R8','R9'),'B':('B7','B8','B9'),'L':('L7','L8','L9')}}
PERP={'F':('L','R'),'B':('L','R'),'R':('F','B'),'L':('F','B')}
s='A2'
# presentations as states: recompute with moves: need state objects; rebuild presentation states
def pres_states(setup):
    out=[]
    for p in PRE:
        st=state(setup+' '+p)
        for pm in PERMS:
            out.append((st,pm))
    return out
def bits_of(st,pm):
    b=bits(st); return {pm[n]:v for n,v in b.items()}
# to apply move X in presented frame: the presented frame = pm relabels positions; applying physical face move X' where X'=pm^-1(X face)
FACEOF={}
def phys_face(pm,face):
    # find original face whose center maps to 'face'
    for n,m in pm.items():
        if m==face+'5': return n[0]
def bar(b,L,f):
    a,e,c=ROWS_[L][f]
    return ('S' if b[a] else 'O') if b[a]==b[e]==b[c] else None
def ecol(b,L,f): return 'S' if b[ROWS_[L][f][1]] else 'O'
his={('SS','SS'):[7,8],('SS','OO'):[8,9],('SS','SO'):[8,8],
     ('SO','SS'):[6,7],('SO','OO'):[6,7],('SO','SO'):[9,9],('SO','OS'):[9,9],
     ('OO','SS'):[9,9],('OO','OO'):[7,7],('OO','SO'):[8,9]}
hisn={k:sorted(v) for k,v in his.items()}
ids=[c['id'] for c in cases if c['s']==s]
setup={c['id']:c['setup'] for c in cases}
sol=[cid for cid in ids if all(headl(b,UR)==4 for b in PS[cid])]
for X in ['R2','L2','F2','B2']:
  for P in 'FRBL':
    for coldef in ('edges','hs_nearP','hs_farP'):
        cell=collections.defaultdict(list); bad=False
        for cid in sol:
            ks=set()
            for st,pm in pres_states(setup[cid]):
                b0=bits_of(st,pm)
                if udpat(b0)!=SH[s]: continue
                pf=phys_face(pm,X[0])
                b=bits_of(apply(st,pf+'2'),pm)
                tu,td=bar(b,'U',P),bar(b,'D',P)
                if tu is None or td is None: bad=True;break
                def colv(L):
                    a1,a2=PERP[P]
                    if coldef=='edges':
                        v={ecol(b,L,a1),ecol(b,L,a2)}
                    else:
                        v=set()
                        for f in (a1,a2):
                            a,e,c=ROWS_[L][f]
                            # corner near P: determine which of a,c shares cubie with face P
                            near=a if any(y[0]==P for y in CUB[a]) else c
                            far=c if near==a else a
                            k=near if coldef=='hs_nearP' else far
                            if b[k]!=b[e]: v.add('X')
                            else: v.add('S' if b[e] else 'O')
                    return v.pop() if len(v)==1 else 'X'
                cu,cd=colv('U'),colv('D')
                if 'X' in (cu,cd): bad=True;break
                row=''.join(sorted(tu+td,key='SO'.index))
                if tu!=td: col=(cu+cd) if tu=='S' else (cd+cu)
                else: col=''.join(sorted(cu+cd,key='SO'.index))
                ks.add((row,col))
            if bad or len(ks)!=1: bad=True;break
            cell[ks.pop()].append(O[cid])
        if bad: continue
        res={k:sorted(v) for k,v in cell.items()}
        print(X,P,coldef,'MATCH' if res==hisn else res)
