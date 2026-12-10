import json,collections,sys
exec(open('red.py').read().split("if __name__")[0])
exec(open('post.py').read().split("d=json.load")[0].split("exec(open('pic.py')")[0])
def badstart(a):
    t=a.split()
    return len(t)>1 and t[0][0] in 'UD' and t[1][0] in 'UD' and t[0][0]!=t[1][0] and not t[1].endswith('2') and not t[0].endswith('2')
d=json.load(open('/home/claude/rzp-trainer/data/drhtr.json')); by={c['id']:c for c in d}
for k in (2,3):
    ids=json.load(open(f'q{k}ids.json'))
    sols=collections.defaultdict(list)
    for line in open(f'q{k}/sols.txt'):
        t=line.split(); sols[int(t[0])].append((0,int(t[1]),' '.join(t[2:])))
    for idx,cid in enumerate(ids):
        v=[x for x in sols.get(idx,[]) if x[2] and not badstart(x[2])]
        if not v: by[cid]['q']=[]; continue
        o=min(L for _,L,_ in v); v=[x for x in v if x[1]<=o+1]
        ms=analyse_dr(v)
        by[cid]['q']=[dict(l=m['L'],a=' '.join(m['t']),v=[x for x in m['var'] if not badstart(x['a'])]) for m in ms]
    print(k,'done')
json.dump(d,open('/home/claude/rzp-trainer/data/drhtr.json','w'),separators=(',',':'))
