exec(open('/home/claude/htr/rec/a2u.py').read().split("for k,v in sorted(table(")[0])
def a2feat_b(b,UtoD):
    m={'U':(lambda n:n),'D':(lambda n:UtoD[n])}
    if headl(b,UR)==4:
        x={L:b[m[L]('F1')]==b[m[L]('F2')] for L in 'UD'}
        y={L:'S' if (b[m[L]('R2')]==b[m[L]('B2')])!=x[L] else 'O' for L in 'UD'}
        X={L:'S' if x[L] else 'O' for L in 'UD'}
        row=''.join(sorted(X['U']+X['D'],key='SO'.index))
        if X['U']!=X['D']: col=(y['U']+y['D']) if X['U']=='S' else (y['D']+y['U'])
        else: col=''.join(sorted(y['U']+y['D'],key='SO'.index))
        t='SOL'
    else:
        z=[b[m[L]('F2')]==b[m[L]('R2')] for L in 'UD']
        col={2:'k1',0:'k2',1:'k3'}[sum(z)]
        dd=(b['F1']==b['F2'])==(b[UtoD['F1']]==b[UtoD['F2']])
        row='bad' if dd else 'good'
        t='DIAG'
    au='s' if b['F2']==b[UtoD['F2']] else 'o'
    return (t,row,col),au
his={('SOL','SS','SS'):[7,8],('SOL','SS','OO'):[8,9],('SOL','SS','SO'):[8,8],
     ('SOL','SO','SS'):[6,7],('SOL','SO','OO'):[6,7],('SOL','SO','SO'):[9,9],('SOL','SO','OS'):[9,9],
     ('SOL','OO','SS'):[9,9],('SOL','OO','OO'):[7,7],('SOL','OO','SO'):[8,9],
     ('DIAG','good','k1'):[5,6],('DIAG','good','k2'):[6,6],('DIAG','good','k3'):[8,8],('DIAG','bad','k1'):[9,9],('DIAG','bad','k2'):[9,9],('DIAG','bad','k3'):[8,9]}
tags={('SOL','SS','SS'):'s',('SOL','SS','OO'):'s',('SOL','SO','SS'):'o',('SOL','SO','OO'):'s',('SOL','OO','SO'):'s',('DIAG','good','k1'):'s',('DIAG','bad','k3'):'s'}
cell=collections.defaultdict(list)
for cid in ids:
    ks={a2feat_b(b,UtoD) for b in PS[cid]}
    assert len(ks)==1,(cid,ks)
    k,au=ks.pop(); cell[k].append((O[cid],au))
ok=all(sorted(x for x,_ in cell[k])==sorted(v) for k,v in his.items()) and len(cell)==len(his)
print('cells match',ok)
for k,t in tags.items():
    v=sorted(cell[k]); print(k,'his first has',t,'| ours',v)
ex=[("L U2 B2 F2 D2 R L2",('SOL','SS','SS')),("F2 R' L U2 R' L",('SOL','SO','SS')),("R L' U2 R L' F2",('SOL','SO','OO')),("F2 D2 R2 F2 U2 F2 L2",('SOL','OO','OO')),
    ("L2 R2 F2 L2 B2",('DIAG','good','k1')),("F2 L2 B2 D2 R2 L2",('DIAG','good','k2'))]
for a,exp in ex:
    ks={a2feat_b(b,UtoD)[0] for b in presentations(invseq(a)) if udpat(b)==SH['A2']}
    print(a,exp,ks)
pat2id={}
for c in cases:
    for b in PS[c['id']]: pat2id[''.join('1' if b[n] else '0' for n in NAMES if n not in ER)]=c['id']
def idof(setup):
    for b in presentations(setup):
        k=''.join('1' if b[n] else '0' for n in NAMES if n not in ER)
        if k in pat2id: return pat2id[k]
for a in ["L2 R2 F2 L2 B2","F2 L2 B2 L2 R2 U2","F2 L2 B2 D2 R2 L2","R2 L2 D2 B2 L2 F2","F2 R' L U2 R' L","R L' U2 R L' F2"]:
    i=idof(invseq(a)); print(a,'->',i,O[i],'twin',TW[i],O[TW[i]],[a2feat_b(b,UtoD) for b in PS[i]][:1])
