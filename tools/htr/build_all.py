import sys,json,time,collections,pickle
sys.path.insert(0,'/home/claude/htr')
exec(open('/home/claude/htr/reduce2.py').read())
shape=pickle.load(open('/home/claude/htr/case_shape.pkl','rb'))
cases=pickle.load(open('/home/claude/htr/cases.pkl','rb'))
sols=collections.defaultdict(list)
for line in open('/home/claude/htr/sols_all2.txt'):
    t=line.split(); sols[int(t[0])].append((int(t[1]),int(t[2]),' '.join(t[3:])))
SIDE=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
out=[]
t0=time.time()
for c in range(len(cases)):
    w=cases[c][1]
    if c not in sols or not sols[c]: print('nosol',c); continue
    o,b,mains=analyse(sols[c])
    main=mains[0]['t']; setup=invseq(' '.join(x for x in main if not x.startswith('(')))
    st=state(setup); f=facelets(st)
    # verify
    for m in mains:
        for item in [m]+m['var']:
            t=item['t']; pre=''
            a=[x for x in t if not x.startswith('(')]
            if t and t[0].startswith('('): pre=t[0][1:-1]
            assert done(apply(state(setup),pre+' '+' '.join(a))),(c,t)
    fl=''.join(f.get(x,x[0]) for x in [u+str(i) for u in 'UD' for i in range(1,10)]+SIDE)
    ms=[]
    for m in mains:
        vs=[]
        for v in m['var']:
            d=dict(l=v['L'],a=' '.join(v['t']))
            if v['kind']=='w': d['w']=[v['i'],len(v['t'])-v['j']]
            else: d['e']=v['sig']
            vs.append(d)
        ms.append(dict(l=m['L'],a=' '.join(m['t']),v=vs))
    out.append(dict(id=c,s=shape[c],w=w,o=o,setup=setup,f=fl,m=ms))
    if c%100==0: print(c,time.time()-t0,flush=True)
json.dump(out,open('/home/claude/htr/htr_cases.json','w'),separators=(',',':'))
print('done',len(out))
