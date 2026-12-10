exec(open('/home/claude/htr/rec/d2b.py').read().split("d={c['id']:c")[0])
def lay3(b,s,L):
    pat=SH[s]; p9=pat[:9] if L=='U' else pat[9:]
    c,e=uniq_dom(p9,L); se=efc(e); f=se[0]; sc=side(c,f)
    st='s' if b[se]==b[sc] else 'o'
    R=UR if L=='U' else DR
    rest=''.join(('=' if b[n]==b[sc] else '~') if n not in (se,sc) else '_' for n in R)
    return st,rest
data={}
for c in cases:
    if c['s']!='D2': continue
    vals=set()
    for b in PS[c['id']]:
        vals.add((lay3(b,'D2','U'),lay3(b,'D2','D')))
    data[c['id']]=vals
print(collections.Counter(len(v) for v in data.values()))
keysU=collections.Counter(); keysD=collections.Counter()
for v in data.values():
    for u,dd in v: keysU[u]+=1; keysD[dd]+=1
print(len(keysU),len(keysD))
for k in sorted(keysU): print('U',k)
for k in sorted(keysD): print('D',k)
