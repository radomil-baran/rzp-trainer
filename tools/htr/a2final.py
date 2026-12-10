exec(open('/home/claude/htr/rec/a2sys.py').read().split("def a2feat_b")[0])
def a2key(b,UtoD):
    m={'U':(lambda n:n),'D':(lambda n:UtoD[n])}
    if headl(b,UR)==4:
        x={L:b[m[L]('F1')]==b[m[L]('F2')] for L in 'UD'}
        y={L:'S' if (b[m[L]('R2')]==b[m[L]('B2')])!=x[L] else 'O' for L in 'UD'}
        X={L:'S' if x[L] else 'O' for L in 'UD'}
        row=''.join(sorted(X['U']+X['D'],key='SO'.index))
        if X['U']!=X['D']:
            col=(y['U']+y['D']) if X['U']=='S' else (y['D']+y['U'])
            col=col.translate(str.maketrans('SO','OS'))
        else: col=''.join(sorted(y['U']+y['D'],key='SO'.index))
        t='SOL'
    else:
        good=[b[m[L]('R2')]!=b[m[L]('B2')] for L in 'UD']
        col={0:'k1',2:'k2',1:'k3'}[sum(good)]
        dd=(b['F1']==b['F2'])==(b[UtoD['F1']]==b[UtoD['F2']])
        row='bad' if dd else 'good'
        t='DIAG'
    au='o' if b['F2']==b[UtoD['F2']] else 's'
    return (t,row,col),au
his={('SOL','SS','SS'):([7,8],'s'),('SOL','SS','OO'):([8,9],'s'),('SOL','SS','SO'):([8,8],''),
     ('SOL','SO','SS'):([6,7],'o'),('SOL','SO','OO'):([6,7],'s'),('SOL','SO','SO'):([9,9],''),('SOL','SO','OS'):([9,9],''),
     ('SOL','OO','SS'):([9,9],''),('SOL','OO','OO'):([7,7],''),('SOL','OO','SO'):([8,9],'s'),
     ('DIAG','good','k1'):([5,6],'s'),('DIAG','good','k2'):([6,6],''),('DIAG','good','k3'):([8,8],''),('DIAG','bad','k1'):([9,9],''),('DIAG','bad','k2'):([9,9],''),('DIAG','bad','k3'):([8,9],'s')}
cell=collections.defaultdict(list)
for cid in ids:
    ks={a2key(b,UtoD) for b in PS[cid]}; assert len(ks)==1
    k,au=ks.pop(); cell[k].append((O[cid],au,cid))
bad=0
for k,(v,t) in his.items():
    got=sorted(cell[k])
    okv=sorted(x for x,_,_ in got)==sorted(v)
    okt=(not t) or (got[0][1]==t and got[0][0]<got[1][0]) or (got[0][0]==got[1][0])
    if not(okv and okt): bad+=1; print('X',k,v,t,got)
print('cells',len(cell),'mismatch',bad)
ex=[("L U2 B2 F2 D2 R L2",('SOL','SS','SS')),("F2 R' L U2 R' L",('SOL','SO','SS')),("R L' U2 R L' F2",('SOL','SO','OO')),("F2 D2 R2 F2 U2 F2 L2",('SOL','OO','OO')),
    ("L2 R2 F2 L2 B2",('DIAG','good','k1')),("F2 L2 B2 D2 R2 L2",('DIAG','good','k2'))]
for a,exp in ex:
    ks={a2key(b,UtoD)[0] for b in presentations(invseq(a)) if udpat(b)==SH['A2']}
    print(a,exp,ks=={exp})
def build_a2():
    tabs={'SOL':{},'DIAG':{}}
    for cid in ids:
        (t,r,c),au=a2key(PS[cid][0],UtoD)
        tabs[t].setdefault(r+'|'+c,[]).append({'n':'auf '+au,'c':[cid]})
    return [{'t':'SOL','rows':['SS','SO','OO'],'cols':['SS','OO','SO','OS'],'cells':tabs['SOL'],'full':True,'nolo':True},
            {'t':'DIAG','rows':['good','bad'],'cols':['k1','k2','k3'],'cells':tabs['DIAG'],'full':True,'nolo':True}]
