import pickle,json,sys
sys.path.insert(0,'/home/claude/cube')
from cube import *
red={}
for fn in ['red_0_1124.pkl','red_1124_2248.pkl']: red.update(pickle.load(open(fn,'rb')))
meta=pickle.load(open('meta.pkl','rb'))
G96=set(tuple(map(int,l.split())) for l in open('g96.txt'))
def inH(s): return tuple(s.cp) in G96 and not any(s.co) and not any(s.eo) and all(((s.ep[i]>=8)==(i>=8)) and (i>=8 or (s.ep[i]&1)==(i&1)) for i in range(12))
src=open('/home/claude/htr/reduce.py').read(); exec(src[:src.index('PRES=')])
SIDE=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
def tr(a,ops):
    mv=a.split()
    for o in ops: mv=app(mv,o)
    return ' '.join(mv)
def trv(v,ops):
    v=dict(v); v['a']=tr(v['a'],ops)
    if 'e' in v: v['e']=tr(v['e'],ops)
    return v
out=[];bad=0;n=0;flips=0
for m in meta:
    ms=red.get(m['id'],[])
    o=min((x['l'] for x in ms),default=None)
    ops=[]
    if ms:
        f0=ms[0]['a'].split()[0]
        if f0.endswith("'"): ops.append('m')
        if f0[0]=='D': ops.append('x2')
    if ops:
        flips+=1
        ms=[dict(l=x['l'],a=tr(x['a'],ops),v=[trv(v,ops) for v in x['v']]) for x in ms]
        m=dict(m); m['setup']=tr(m['setup'],ops)
        f=facelets(state(m['setup']))
        m['f']=''.join(f.get(x,x[0]) for x in [u+str(i) for u in 'UD' for i in range(1,10)]+SIDE)
    S=state(m['setup'])
    for x in ms:
        for a in [x['a']]+[v['a'] for v in x['v']]:
            n+=1
            if not inH(apply(S,a)): bad+=1
    out.append(dict(id=m['id'],tab=m['tab'],lab=m['lab'],be=m['be'],o=o,setup=m['setup'],f=m['f'],m=[dict(l=x['l'],a=x['a'],v=x['v']) for x in ms]))
print('algs',n,'bad',bad,'flipped',flips)
json.dump(out,open('/home/claude/rzp-trainer/data/drhtr.json','w'),separators=(',',':'))
import os;print(os.path.getsize('/home/claude/rzp-trainer/data/drhtr.json'))
