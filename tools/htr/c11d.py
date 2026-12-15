exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
import itertools
S='C11'
cs=[c for c in cases if c['s']==S]
P={c['id']:pres_all(c['setup']) for c in cs}
HOLD=[p for p in collections.Counter(pattern(b) for v in P.values() for b in v) if p.startswith('101111000') and p[9:].startswith('000')]
print(HOLD)
HOLD=HOLD[0]
B={i:[b for b in P[i] if pattern(b)==HOLD] for i in P}
print('pres',collections.Counter(len(v) for v in B.values()))
DM={f+str(i):f+str(i+6) for f in 'FRBL' for i in (1,2,3)}
grp=collections.defaultdict(list)
for i in B:
    g={b['B1']==b['B3'] for b in B[i]}; assert len(g)==1
    grp['SOL' if g.pop() else 'DIAG'].append(i)
print({k:len(v) for k,v in grp.items()}, all(TW[i] in grp[k] for k,v in grp.items() for i in v))
ST=[f+str(i) for f in 'FRBL' for i in (1,2,3)]
PAIRS=list(itertools.combinations(ST,2))
def lay(b,L,feats):
    m=(lambda n:n) if L=='U' else (lambda n:DM[n])
    return tuple(b[m(x)]==b[m(y)] for x,y in feats)
def test(feats,ordered):
    for gk,ids in grp.items():
        cell=collections.defaultdict(set)
        for i in ids:
            ks={(lay(b,'U',feats),lay(b,'D',feats)) if ordered else tuple(sorted([lay(b,'U',feats),lay(b,'D',feats)])) for b in B[i]}
            if len(ks)!=1: return False
            cell[ks.pop()].add(i)
        if not all(len(v)==2 and TW[min(v)]==max(v) for v in cell.values()): return False
    return True
for ordered in (False,True):
    h2=[(a,b_) for a,b_ in itertools.combinations(PAIRS,2) if test([a,b_],ordered)]
    print('ordered',ordered,len(h2),h2[:20])
