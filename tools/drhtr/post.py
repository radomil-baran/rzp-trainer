import json,sys,pickle,collections
sys.path.insert(0,'/home/claude/cube')
from cube import *
exec(open('pic.py').read().split("d=json.load")[0])
G96=set(tuple(map(int,l.split())) for l in open('g96.txt'))
def inH(s): return tuple(s.cp) in G96 and not any(s.co) and not any(s.eo) and all(((s.ep[i]>=8)==(i>=8)) and (i>=8 or (s.ep[i]&1)==(i&1)) for i in range(12))
d=json.load(open('/home/claude/rzp-trainer/data/drhtr.json'))
def tr(a,sy):
    mv=a.split()
    for n in sy: mv=app(mv,n)
    return ' '.join(mv)
def badstart(a):
    t=a.split()
    return len(t)>1 and t[0][0] in 'UD' and t[1][0] in 'UD' and t[0][0]!=t[1][0] and not t[1].endswith('2') and not t[0].endswith('2')
removed=0;reor=0;bad=0;n=0
for c in d:
    # 1) drop triggers starting U D / U D'
    ms=[]
    for m in c['m']:
        items=[dict(l=m['l'],a=m['a'])]+[dict(v) for v in m['v']]
        keep=[x for x in items if not badstart(x['a'])]
        removed+=len(items)-len(keep)
        if not keep: continue
        if keep[0]['a']!=m['a']:
            head=keep[0]; rest=keep[1:]
            for r in rest: r.pop('w',None)
            ms.append(dict(l=head['l'],a=head['a'],v=rest))
        else:
            ms.append(dict(l=m['l'],a=m['a'],v=keep[1:]))
    ms.sort(key=lambda m:m['l'])
    c['m']=ms; c['o']=min((m['l'] for m in ms),default=None)
    # 2) orient so the picture equals the group's picture, prefer main starting with U
    best=None
    for sy in SYMS:
        su=tr(c['setup'],sy)
        first=tr(ms[0]['a'],sy).split()[0] if ms else 'U'
        sc=(first!='U', first[0] not in 'UR', bwof(state(su))!=c['gbw'], len(sy))
        if best is None or sc<best[0]: best=(sc,sy)
    sy=best[1]
    if sy:
        reor+=1
        c['setup']=tr(c['setup'],sy)
        for m in c['m']:
            m['a']=tr(m['a'],sy)
            for v in m['v']:
                v['a']=tr(v['a'],sy)
                if 'e' in v: v['e']=tr(v['e'],sy)
    c['bw']=bwof(state(c['setup']))
    S=state(c['setup'])
    for m in c['m']:
        for a in [m['a']]+[v['a'] for v in m['v']]:
            n+=1
            if not inH(apply(S,a)): bad+=1
    c.pop('f',None)
# regroup ordering by new opt
by=collections.defaultdict(list)
for c in d: by[c['g']].append(c)
for g,cs in by.items():
    cs.sort(key=lambda c:(c['o'] if c['o'] is not None else 99,c['id']))
    for j,c in enumerate(cs): c['gi']=j
json.dump(d,open('/home/claude/rzp-trainer/data/drhtr.json','w'),separators=(',',':'))
print('removed',removed,'reoriented',reor,'checked',n,'bad',bad)
print(collections.Counter(c['m'][0]['a'].split()[0] for c in d if c['m']))
