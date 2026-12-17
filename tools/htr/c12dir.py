import sys,json
exec(open('c12x.py').read().split("res={}")[0])
LFd=dict(LF)
def layer(b,m,g,tv):
    e='s' if b[m['F2']]==b[m['R2']] else 'o'
    if g=='SOL':
        t=tri(*(b[m[f]] for f in (['R1','R2','R3'] if tv else ['F1','F2','F3'])))
        assert t in 'BH'; L='S' if t=='B' else 'O'
    else:
        if tv:  # front row pair: P = F1=F2 = away from check side
            t=tri(*(b[m[f]] for f in ['F1','F2','F3'])); assert t in 'Pp'; L='out' if t=='P' else 'in'
        else:
            t=tri(*(b[m[f]] for f in ['R1','R2','R3'])); assert t in 'Pp'; L='in' if t=='P' else 'out'
    return L,e
ORDL={'S':0,'O':1,'in':0,'out':1}
def cellkey(b,g,tv):
    u=layer(b,UL,g,tv); d=layer(b,DL,g,tv)
    a,c=sorted([u,d],key=lambda x:(ORDL[x[0]],x[1]!='s'))
    row=(a[0][0]+c[0][0]).upper() if g=='SOL' else {('in','in'):'in/in',('in','out'):'in/out',('out','out'):'out/out'}[(a[0],c[0])]
    if a[0]==c[0]: col=''.join(sorted(a[1]+c[1],key='so'.index))
    else: col=a[1]+c[1]
    return row,col
tabs={}
rc={}
for g in ('SOL','DIAG'):
  for tv in (True,False):
    ids=[i for i in grp[g] if typ(B[i][0])==tv]
    name=f"{g} · R {'bars' if tv else 'pairs'}"
    T=tabs.setdefault(name,{})
    for i in ids:
        ks={cellkey(b,g,tv) for b in B[i]}; assert len(ks)==1,(i,ks)
        r,c=ks.pop(); T.setdefault(r+'|'+c,[]).append({'n':'','c':[i]})
        rc[str(i)]=[f"{name}: {r} {c}",'system']
for n,T in tabs.items():
    assert all(len(v)==1 for v in T.values()),n
    print(n,sorted(T))
if 'w' in sys.argv:
    P='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(P))
    out=[]
    for n,T in tabs.items():
        rows=['SS','SO','OO'] if n.startswith('SOL') else ['in/in','in/out','out/out']
        out.append({'t':n,'rows':rows,'cols':['ss','oo','so','os'],'cells':T})
    R['shapes']['C12']={'full':True,'sys':'c12','tables':out}; R['rc'].update(rc)
    json.dump(R,open(P,'w'),ensure_ascii=False,separators=(',',':')); print('written')
