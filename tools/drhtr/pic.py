import json,sys,collections,pickle
sys.path.insert(0,'/home/claude/cube')
from cube import *
src=open('/home/claude/htr/reduce.py').read(); exec(src[:src.index('PRES=')])
TA={0,2,5,7}
def bwof(S):
    bc=lambda p:(S.cp[p] in TA)!=(p in TA); be=lambda p:(S.ep[p]&1)!=(p&1)
    U=[bc(2),be(3),bc(3),be(2),False,be(0),bc(1),be(1),bc(0)]
    D=[bc(6),be(7),bc(7),be(6),False,be(4),bc(5),be(5),bc(4)]
    return ''.join('1' if x else '0' for x in U+D)
d=json.load(open('/home/claude/rzp-trainer/data/drhtr.json'))
orb={}
for c in d:
    s=set()
    for sy in SYMS:
        mv=c['setup'].split()
        for n in sy: mv=app(mv,n)
        s.add(bwof(state(' '.join(mv))))
    orb[c['id']]=min(s)
g=collections.defaultdict(list)
for c in d: g[(c['tab'],orb[c['id']])].append(c['id'])
print(collections.Counter(len(v) for v in g.values()))
bylab=collections.defaultdict(collections.Counter)
L={c['id']:c['lab'] for c in d}
for k,v in g.items(): bylab[L[v[0]]][len(v)]+=1
print({k:dict(v) for k,v in bylab.items()})
pickle.dump((orb,g),open('pic.pkl','wb'))
