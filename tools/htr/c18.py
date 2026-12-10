exec(open('/home/claude/htr/rec/sqrec.py').read().split("if __name__")[0])
def mbad_axis(b,c,es):
    for e in es:
        se=efc(e)
        if b[side(c,se[0])]!=b[se]: return 'RL' if se[0] in 'RL' else 'FB'
def sq2(cid,s,setup=None):
    out=set()
    bs=PS[cid] if setup is None else [b for b in presentations(setup) if udpat(b)==SH[s]]
    for b in bs:
        sqU,sqD,pairs,items=detail(b,s)
        hs=len(pairs)//2-1
        cnt=collections.Counter((L,f) for L,f,_ in pairs)
        bars=[k for k,v in cnt.items() if v==2]
        barloc=tuple(sorted(lay(sqU if L=='U' else sqD) for L,f in bars))
        au=''.join(sorted(aufM(b,*q) for k,q in items if k=='M'))
        ms=[mbad_axis(b,*q) for k,q in items if k=='M']
        pp=('par' if ms[0]==ms[1] else 'perp') if len(ms)==2 else ''
        r,c_=sorted([lay(sqU),lay(sqD)],key=lambda z:[ORD.index(ch) for ch in z])
        out.add((r,c_,pp,hs,barloc,au))
    return out
for s in ['C18','C19','C14','C13']:
    keys=collections.defaultdict(list); ill=0
    for c in cases:
        if c['s']!=s: continue
        f=sq2(c['id'],s)
        if len(f)>1: ill+=1
        keys[min(f)].append((O[c['id']],c['id']))
    coll=[(k,v) for k,v in keys.items() if len(v)>1]
    lv1=collections.defaultdict(list)
    for k,v in keys.items(): lv1[k[:3]]+=[o for o,_ in v]
    print(s,'n',sum(len(v) for v in keys.values()),'ill',ill,'collisions',len(coll),[ (k,v) for k,v in coll][:4])
    if s=='C18':
        for a in ["B2 L2 B2 R2 U2 R2","R2 F2 L2 F2 R2"]:
            print('  ',a,sq2(None,s,invseq(a)))
        for k,v in sorted(lv1.items()): print('   ',k,sorted(v))
