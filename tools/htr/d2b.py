exec(open('/home/claude/htr/rec/d2.py').read().split("for s in ['D2','D7']:")[0]+open('/home/claude/htr/rec/d2.py').read().split("print(s,pat,dominos(pat[:9],'U'),dominos(pat[9:],'D'))")[1])
OPPC={'U7':'U3','U3':'U7','U1':'U9','U9':'U1','D7':'D3','D3':'D7','D1':'D9','D9':'D1'}
def lay2(b,s,L,which):
    pat=SH[s]; p9=pat[:9] if L=='U' else pat[9:]
    c,e=uniq_dom(p9,L); se=efc(e); f=se[0]; sc=side(c,f)
    oc=OPPC[c]
    ocs=[y for y in CUB[oc] if y[0] not in 'UD']
    OPPF={'F':'B','B':'F','R':'L','L':'R'}
    ref=[y for y in ocs if y[0]==OPPF[f]] if which=='opp' else [y for y in ocs if y[0]!=OPPF[f]]
    ref=ref[0]
    strip_e=b[se]; strip_c=b[sc]
    rel_e='s' if strip_e==b[ref] else 'o'
    rel_c='s' if strip_c==b[ref] else 'o'
    R=UR if L=='U' else DR
    rest=''.join(('=' if b[n]==b[ref] else '~') if n not in (se,sc) else '_' for n in R)
    return rel_e,rel_c,rest
d={c['id']:c for c in cases}
for which in ('opp','adj'):
    for part in (0,1):
        cell=collections.defaultdict(list); ok=True
        for c in cases:
            if c['s']!='D2': continue
            vals=set()
            for b in PS[c['id']]:
                a=lay2(b,'D2','U',which)[part]; bb=lay2(b,'D2','D',which)[part]
                vals.add(''.join(sorted(a+bb)))
            if len(vals)>1: ok=False
            cell[min(vals)].append(O[c['id']])
        tw_ok=all(True for _ in [0])
        print(which,'edge' if part==0 else 'corner','welldef',ok,{k:sorted(v) for k,v in cell.items()})
