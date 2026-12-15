import sys,collections,json
S=sys.argv[1]; MOVE=sys.argv[2]; TGT=sys.argv[3]
exec('\n'.join(open('allhtrs.py').read().split('\n')[:16]))
r=open('/home/claude/htr/reduce.py').read(); exec(r[:r.index('PRES=')])
import pres as PR
def tr(a,sy):
    mv=a.split()
    for n in sy: mv=app(mv,n)
    return ' '.join(mv)
SH=json.load(open('/home/claude/rzp-trainer/data/htr.json'))['shapes']
R=json.load(open('/home/claude/rzp-trainer/data/htr_rec.json'))
cellof={}
for T in R['shapes'][TGT]['tables']:
    for k,v in T['cells'].items():
        for e in v: cellof[e['c'][0]]=(T['t'],k,e['n'])
TWm={int(k):v for k,v in R['tw'].items()}
res={}
for c in [c for c in cases if c['s']==S]:
    out=set()
    for sy in SYMS:
        if 'm' in sy: continue
        for p in ['','U2','D2','U2 D2']:
            st=tr(c['setup'],sy)+' '+p
            if PR.udpat(PR.bits(state(st)))!=SH[S]: continue
            j=idof(st+' '+MOVE); out.add((j,cellof.get(j)))
    res[c['id']]=out
    print(c['id'],c['o'],'tw',TWm[c['id']],out)
sh={c['id']:c['s'] for c in cases}
print(collections.Counter(sh[j] for v in res.values() for j,_ in v))
