exec(open('c1b2.py').read().split("res={}")[0].replace("S=sys.argv[1]; MOVE=sys.argv[2]; TGT=sys.argv[3]","S='C2'; TGT='B2'"))
sh={c['id']:c['s'] for c in cases}
R=json.load(open('/home/claude/rzp-trainer/data/htr_rec.json'))
cellofs={}
for t in ('A2','B2','A6','B6'):
    for T in R['shapes'][t]['tables']:
        for k,v in T['cells'].items():
            for e in v: cellofs[e['c'][0]]=(t,T['t'],k,e['n'])
for c in [c for c in cases if c['s']=='C2']:
    out=set()
    for sy in SYMS:
        if 'm' in sy: continue
        for p in ['','U2','D2','U2 D2']:
            st=tr(c['setup'],sy)+' '+p
            if PR.udpat(PR.bits(state(st)))!=SH['C2']: continue
            for mv in ['L2','R2','F2','B2']:
                j=idof(st+' '+mv); out.add((mv,sh[j],cellofs.get(j,('',))[1:] ))
    print(c['id'],c['o'],sorted(out))
