exec(open('/home/claude/htr/rec/xform.py').read().split("for s in ['C11'")[0])
REC=json.load(open('rec.json'))
TW=pickle.load(open('twins.pkl','rb'))
O={c['id']:c['o'] for c in cases}
sysl={}
for sh,R in REC.items():
    if not R.get('full'): continue
    for T in R['tables']:
        for k,v in T['cells'].items():
            for e in v:
                for i in e['c']:
                    pre=(T.get('pre','')+T['t']+' · rest ') if T.get('pre') else ((T['t']+' ') if T['t'] in ('SOL','DIAG') else '')
                    sysl[i]=pre+k.replace('|','/')+(' · '+e['n'] if e['n'] else '')
def labelof(i):
    if i in sysl: return sysl[i],'system'
    if i in lab: return lab[i],'sheet'
    return None,None
VIA={'C11':'R','C12':'F','C13':'F','C14':'F','C15':'R','C16':'R','C17':'R','C18':'F','C19':'B','C20':'R'}
def via_target(c,X,s):
    for p in PRE:
        st=state(c['setup']+' '+p)
        for pm in PERMS:
            b={pm[n]:v for n,v in bits(st).items()}
            if udpat(b)!=SH[s]: continue
            phys=[n for n,m in pm.items() if m==X+'5'][0][0]
            return idof(c['setup']+' '+p+' '+phys+'2')
RC={}
for c in cases:
    i=c['id'];s=c['s']
    t,src=labelof(i)
    if t: RC[i]={'t':t,'src':src}; continue
    if s in VIA:
        X=VIA[s]; j=via_target(c,X,s); tl,tsrc=labelof(j)
        if tl: RC[i]={'t':f'{X}2 → {S[j]} #{j}: {tl}','src':'via'}; continue
    if s=='C7':
        j=via_target(c,'R',s); tl,_=labelof(j)
        if tl: RC[i]={'t':f'R2 → {S[j]} #{j}: {tl}','src':'via'}; continue
    tw=TW[i]; tl,_=labelof(tw)
    if tl and tw!=i:
        RC[i]={'t':f'AUF twin of #{tw} ({tl}) — the other AUF','src':'twin'}; continue
    RC[i]=None
miss=[i for i,v in RC.items() if v is None]
print('missing',len(miss),collections.Counter(S[i] for i in miss))
print(collections.Counter(v['src'] for v in RC.values() if v))
# uniqueness check within shape
by=collections.defaultdict(collections.Counter)
for i,v in RC.items():
    if v: by[S[i]][v['t']]+=1
dup={s:sum(1 for k,n in cn.items() if n>1) for s,cn in by.items()}
print('dup labels per shape',{k:v for k,v in dup.items() if v})
pickle.dump(RC,open('rc.pkl','wb'))
print('--- injectivity')
for s in ['C7','C11','C12','C13','C14','C15','C16','C17','C18','C19','C20']:
    for X in 'RLFB':
        tg=[via_target(c,X,s) for c in cases if c['s']==s]
        print(s,X,len(tg),len(set(tg)),S[tg[0]], sum(1 for j in set(tg) if labelof(j)[0]))
