exec(open('/home/claude/htr/rec/dsq.py').read())
def dominos(pat9,L):
    g=facegrid(L); out=[]
    # corner+edge both home, where corner's other neighbouring edge not home? take all home corner-edge adjacent pairs
    adj={0:(1,3),2:(1,5),6:(3,7),8:(5,7)}
    for ci,es in adj.items():
        if pat9[ci]!='1': continue
        for ei in es:
            if pat9[ei]=='1': out.append((g[ci],g[ei]))
    return out
def strip_info(b,c,e):
    se=efc(e); f=se[0]; sc=side(c,f)
    return ('s' if b[se] else 'o') if b[se]==b[sc] else 'x', (c,e,se,sc)
for s in ['D2','D7']:
    pat=SH[s]; print(s,pat,dominos(pat[:9],'U'),dominos(pat[9:],'D'))
def uniq_dom(pat9,L):
    g=facegrid(L)
    adj={0:(1,3),2:(1,5),6:(3,7),8:(5,7)}
    for col in '10':
        out=[(g[ci],g[ei]) for ci,es in adj.items() if pat9[ci]==col for ei in es if pat9[ei]==col]
        if len(out)==1: return out[0]
def layer_view(b,s,L):
    pat=SH[s]; p9=pat[:9] if L=='U' else pat[9:]
    c,e=uniq_dom(p9,L); se=efc(e); sc=side(c,se[0])
    R=UR if L=='U' else DR
    st=('s' if b[se] else 'o') if b[se]==b[sc] else 'x'
    rest=''.join(('s' if b[n] else 'o') if n not in (se,sc) else '_' for n in R)
    return st,rest
