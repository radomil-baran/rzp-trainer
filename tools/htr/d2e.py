exec(open('/home/claude/htr/rec/d2c.py').read().split("data={}")[0])
sols,dmap=pickle.load(open('d2sols.pkl','rb'))
CL=['s','H','perp','par']
def classify(setup,cls,s='D2'):
    keys=set()
    for b in presentations(setup):
        if udpat(b)!=SH[s]: continue
        u=lay3(b,s,'U'); d=lay3(b,s,'D')
        du=dmap[d]; cu,cd=cls[u[1]],cls[du[1]]
        if u[0]==d[0]: k=('ss' if u[0]=='s' else 'oo',)+tuple(sorted([cu,cd],key=CL.index))
        else: k=('so',cu,cd) if u[0]=='s' else ('so',cd,cu)
        keys.add(k)
    return keys
ex=[("F2 R' L' B2 R L",('ss','s','s')),("F2 R L B2 R L",('ss','par','par')),("R2 U2 F2 L2 B2 L2",('so','s','H')),("L2 D2 L2 F2 R2 B2 R2",('so','s','perp')),
    ("L2 B2 L2 F2 U2 R2",('so','H','s')),("R2 B2 R2 F2 R2 U2 R2",('so','H','par')),("R2 F2 L2 B2 L2 U2 R2",('so','perp','s')),("R2 F2 L2 B2 D2 L2",('so','perp','par')),
    ("L2 D2 R2 B2 L2 F2 R2",('so','par','H')),("L2 D2 B2 L2 F2 R2",('so','par','perp')),("R' L' B2 R' L F2",('ss','s','par'))]
for i,cls in enumerate(sols):
    res=[(a,exp,classify(invseq(a),cls)) for a,exp in ex]
    ok=sum(1 for a,exp,got in res if got=={exp})
    print(i,ok,len(ex))
    if ok<len(ex): print([ (a,exp,got) for a,exp,got in res if got!={exp}][:3])
