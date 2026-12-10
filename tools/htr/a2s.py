exec(open('/home/claude/htr/rec/a2.py').read().split("for s in ['A2'")[0])
import itertools
def symUD(s):
    out=[]
    for g,pm in zip(G,PERMS):
        if g[1][1]!=-1: continue
        out.append(pm)
    return out
def learn_a2(s,his,diag=False):
    ids=[c['id'] for c in cases if c['s']==s]
    sel=[cid for cid in ids if all(headl(b,UR)==(0 if diag else 4) for b in PS[cid])]
    # map D ring position -> U ring position via a U/D swapping symmetry that keeps the pattern
    pat=SH[s]
    for pm in symUD(s):
        b0=PS[sel[0]][0]; nb={pm[n]:v for n,v in b0.items()}
        if udpat(nb)==pat: sw=pm;break
    UtoD={u:sw[u] for u in UR}   # where a U-ring sticker goes under the swap
    cand=[('abs',x) for x in UR]+[('eq',x,y) for x,y in itertools.combinations(UR,2)]
    def val(b,cd,L):
        m=(lambda n:n) if L=='U' else (lambda n:UtoD[n])
        if cd[0]=='abs': return b[m(cd[1])]
        return b[m(cd[1])]==b[m(cd[2])]
    pre={}
    for cid in sel:
        pre[cid]=PS[cid]
    hisn={k:sorted(v) for k,v in his.items()}
    found=[]
    for xc in cand:
        for yc in cand:
            cell=collections.defaultdict(list); bad=False
            for cid in sel:
                ks=set()
                for b in pre[cid]:
                    xu,xd=val(b,xc,'U'),val(b,xc,'D'); yu,yd=val(b,yc,'U'),val(b,yc,'D')
                    S=lambda v:'S' if v else 'O'
                    row=''.join(sorted(S(xu)+S(xd)))
                    if xu!=xd: col=(S(yu)+S(yd)) if xu else (S(yd)+S(yu))
                    else: col=''.join(sorted(S(yu)+S(yd),key='SO'.index)) if yu!=yd else S(yu)+S(yd)
                    ks.add((row,col))
                if len(ks)>1: bad=True;break
                cell[ks.pop()].append(O[cid])
            if bad: continue
            if {k:sorted(v) for k,v in cell.items()}==hisn: found.append((xc,yc))
    return found
his={('SS','SS'):[7,8],('SS','OO'):[8,9],('SS','SO'):[8,8],
     ('OS','SS'):[6,7],('OS','OO'):[6,7],('OS','SO'):[9,9],('OS','OS'):[9,9],
     ('OO','SS'):[9,9],('OO','OO'):[7,7],('OO','SO'):[8,9]}
# row key sorted: 'OS' for SO
f=learn_a2('A2',his)
print(len(f)); print(f[:20])
def learn_loose(s,hisvals,diag=False,cands=None):
    ids=[c['id'] for c in cases if c['s']==s]
    sel=[cid for cid in ids if all(headl(b,UR)==(0 if diag else 4) for b in PS[cid])]
    pat=SH[s]
    sw=None
    for pm in symUD(s):
        b0=PS[sel[0]][0]; nb={pm[n]:v for n,v in b0.items()}
        if udpat(nb)==pat: sw=pm;break
    UtoD={u:sw[u] for u in UR}
    cand=[('abs',x) for x in UR]+[('eq',x,y) for x,y in itertools.combinations(UR,2)]
    def val(b,cd,L):
        m=(lambda n:n) if L=='U' else (lambda n:UtoD[n])
        if cd[0]=='abs': return b[m(cd[1])]
        return b[m(cd[1])]==b[m(cd[2])]
    target=sorted(sorted(v) for v in hisvals)
    found=[]
    vals={cid:[{cd:(val(b,cd,'U'),val(b,cd,'D')) for cd in cand} for b in PS[cid]] for cid in sel}
    for i,xc in enumerate(cand):
        for yc in cand[i:]:
            cell=collections.defaultdict(list)
            for cid in sel:
                k=frozenset((v[xc],v[yc]) for v in vals[cid])
                k2=frozenset(((a[1],a[0]),(bb[1],bb[0])) for a,bb in k)  # U/D swap equivalence
                cell[min(k,k2,key=lambda z:sorted(z))].append(O[cid])
            if sorted(sorted(v) for v in cell.values())==target: found.append((xc,yc))
    return found
f=learn_loose('A2',list(his.values()))
print('loose',len(f),f[:10])
ex=[("L U2 B2 F2 D2 R L2",('SS','SS')),("F2 R' L U2 R' L",('SO','SS')),("R L' U2 R L' F2",('SO','OO')),("F2 D2 R2 F2 U2 F2 L2",('OO','OO'))]
sel_pm=None
s='A2'
cid0=[c['id'] for c in cases if c['s']==s][0]
for pm in symUD(s):
    nb={pm[n]:v for n,v in PS[cid0][0].items()}
    if udpat(nb)==SH[s]: sw=pm;break
UtoD={u:sw[u] for u in UR}
def v2(b,cd,L):
    m=(lambda n:n) if L=='U' else (lambda n:UtoD[n])
    if cd[0]=='abs': return b[m(cd[1])]
    return b[m(cd[1])]==b[m(cd[2])]
for xc,yc in f:
    rows=[]
    for a,exp in ex:
        ps=[b for b in presentations(invseq(a)) if udpat(b)==SH[s]]
        rows.append((exp,{(v2(b,xc,'U'),v2(b,xc,'D'),v2(b,yc,'U'),v2(b,yc,'D')) for b in ps}))
    print(xc,yc); 
    for r in rows: print('   ',r)
    break
print('----')
for a,exp in ex:
    ps=[b for b in presentations(invseq(a)) if udpat(b)==SH[s]]
    for b in ps:
        print(exp, 'U', ring(b,UR), 'D(mapped)', ''.join('s' if b[UtoD[n]] else 'o' for n in UR))
