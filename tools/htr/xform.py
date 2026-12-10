exec(open('/home/claude/htr/rec/allhtrs.py').read().split("cur={}")[0])
lab=pickle.load(open('sheetlabels.pkl','rb'))
sysdone={'A1','A2','A3','A7','B1','B3','B7','D1','D2','D4','D6','D7','D8'}
S={c['id']:c['s'] for c in cases}
cov=collections.Counter(S[i] for i in lab)
tot=collections.Counter(S.values())
def targets(s):
    # canonical presentation of first case; apply face X; see target shape
    c0=[c for c in cases if c['s']==s][0]
    out={}
    for X in 'RLFB':
        tg=collections.Counter()
        for c in [c for c in cases if c['s']==s]:
            # find a presentation (pre p, perm pm) matching canonical; apply X in that frame
            done=False
            for p in PRE:
                st=state(c['setup']+' '+p)
                for pm in PERMS:
                    b={pm[n]:v for n,v in bits(st).items()}
                    if udpat(b)!=SH[s]: continue
                    phys=[n for n,m in pm.items() if m==X+'5'][0][0]
                    t=idof(c['setup']+' '+p+' '+phys+'2')
                    tg[S[t] if t is not None else None]+=1
                    done=True;break
                if done:break
        out[X]=dict(tg)
    return out
for s in ['C11','C12','C13','C14','C15','C16','C17','C18','C19','C20','C7']:
    print(s,targets(s))
