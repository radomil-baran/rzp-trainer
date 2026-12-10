exec(open('/home/claude/htr/rec/pres.py').read())
PS=pickle.load(open('ps.pkl','rb')); TW=pickle.load(open('twins.pkl','rb'))
d=json.load(open('/home/claude/rzp-trainer/data/htr.json')); cases=d['cases']; SH=d['shapes']
O={c['id']:c['o'] for c in cases}
CF=[('U9','R1','F3'),('U7','F1','L3'),('U1','L1','B3'),('U3','B1','R3'),('D3','F9','R7'),('D1','L9','F7'),('D7','B9','L7'),('D9','R9','B7')]
EF=[('U6','R2'),('U8','F2'),('U4','L2'),('U2','B2'),('D6','R8'),('D2','F8'),('D4','L8'),('D8','B8')]
CUB={}
for t in CF+EF:
    for x in t: CUB[x]=t
TOPD=['D7','D8','D9','D4','D5','D6','D1','D2','D3']
def facegrid(L): return ['U%d'%i for i in range(1,10)] if L=='U' else TOPD
def squares(pat9,L):
    g=facegrid(L); out=[]
    for r0 in (0,1):
        for c0 in (0,1):
            idx=[r0*3+c0,r0*3+c0+1,(r0+1)*3+c0,(r0+1)*3+c0+1]
            if all(pat9[i]=='1' for i in idx):
                names=[g[i] for i in idx]
                corner=[n for n in names if n[1] in '1379'][0]
                edges=[n for n in names if n[1] in '2468']
                out.append((corner,edges))
    return out
def side(x,face):  # sticker of x's cubie on given face
    return [y for y in CUB[x] if y[0]==face][0]
def sqclass(b,corner,edges):
    m=0
    for e in edges:
        f=[y for y in CUB[e] if y[0] not in 'UD'][0][0]
        if b[side(corner,f)]==b[side(e,f)]: m+=1
    return 'OMS'[m]
def feats(cid,s):
    pat=SH[s]; out=set()
    for b in PS[cid]:
        su=[sqclass(b,*q) for q in squares(pat[:9],'U')]
        sd=[sqclass(b,*q) for q in squares(pat[9:],'D')]
        out.add((tuple(su),tuple(sd)))
    return out
for s in ['D4','D6']:
    print('==',s,SH[s])
    cell=collections.defaultdict(list)
    for c in cases:
        if c['s']!=s: continue
        f=feats(c['id'],s)
        k=min(tuple(sorted(x[0]+x[1],key='SMO'.index)) for x in f)
        cell[k].append((O[c['id']],c['id'],TW[c['id']],len(f)))
    for k,v in sorted(cell.items()): print(k,sorted(v))
