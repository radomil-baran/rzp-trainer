exec(open('/home/claude/htr/rec/percase.py').read().split("RC={}")[0])
best=pickle.load(open('via2.pkl','rb'))
PSS=pickle.load(open('ps.pkl','rb'))
FN={'F':'front','R':'right','B':'back','L':'left'}
def score(p):
    x,y=p
    if x[0]==y[0] and {x[1],y[1]} in ({'1','3'},{'7','9'}): return 0
    if x[0]==y[0]: return 1
    return 2
def rel_name(x,y):
    row=lambda n:'top' if n[1] in '123' else 'bottom'
    if x[0]==y[0] and {x[1],y[1]} in ({'1','3'},{'7','9'}): return f"{row(x)} corners on the {FN[x[0]]} match"
    return f"{x} = {y}"
VIA1={'C11':'R','C12':'F','C14':'F','C20':'R'}
VIA2={s:(X,sorted(g,key=score)[0]) for s,(X,g) in best.items()}
VIA2['C18']=('F',VIA2['C18'][1])
RC={}
for c in cases:
    i=c['id'];s=c['s']
    t,src=labelof(i)
    if t and s not in VIA2: RC[i]={'t':t,'src':src}; continue
    if s in VIA1:
        X=VIA1[s]; j=via_target(c,X,s); tl,_=labelof(j)
        RC[i]={'t':f'{X}2 → {S[j]}: {tl}','src':'via'} if tl else None; continue
    if s in VIA2:
        X,(x,y)=VIA2[s]; j=via_target(c,X,s); tl,_=labelof(j)
        v={b[x]==b[y] for b in PSS[i]}; v=v.pop()
        if t:   # keep sheet label if present
            RC[i]={'t':t,'src':src}; continue
        RC[i]={'t':f"{rel_name(x,y)}: {'yes' if v else 'no'} · then {X}2 → {S[j]}: {tl}",'src':'via'} if tl else None; continue
    tw=TW[i]; tl,_=labelof(tw)
    if tl and tw!=i: RC[i]={'t':f'AUF twin of #{tw} ({tl}), the other AUF','src':'twin'}; continue
    RC[i]=None
miss=[i for i,v in RC.items() if v is None]
print('missing',len(miss),collections.Counter(S[i] for i in miss))
print(collections.Counter(v['src'] for v in RC.values() if v))
by=collections.defaultdict(collections.Counter)
for i,v in RC.items():
    if v: by[S[i]][v['t']]+=1
print('dup labels',{s:sum(1 for k,n in cn.items() if n>1) for s,cn in by.items() if any(n>1 for n in cn.values())})
print('VIA2',{s:(X,rel_name(*p)) for s,(X,p) in VIA2.items()})
pickle.dump((RC,VIA1,VIA2),open('rc.pkl','wb'))
