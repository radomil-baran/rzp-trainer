import itertools
URF,UFL,ULB,UBR,DFR,DLF,DBL,DRB=range(8)
UR,UF,UL,UB,DR,DF,DL,DB,FR,FL,BL,BR=range(12)
class C:
    __slots__=('cp','co','ep','eo')
    def __init__(s,cp=None,co=None,ep=None,eo=None):
        s.cp=list(cp) if cp else list(range(8)); s.co=list(co) if co else [0]*8
        s.ep=list(ep) if ep else list(range(12)); s.eo=list(eo) if eo else [0]*12
    def __mul__(a,b):
        return C([a.cp[b.cp[i]] for i in range(8)],[(a.co[b.cp[i]]+b.co[i])%3 for i in range(8)],
                 [a.ep[b.ep[i]] for i in range(12)],[(a.eo[b.ep[i]]+b.eo[i])%2 for i in range(12)])
    def inv(a):
        r=C();
        for i in range(8): r.cp[a.cp[i]]=i
        for i in range(8): r.co[i]=(-a.co[r.cp[i]])%3
        for i in range(12): r.ep[a.ep[i]]=i
        for i in range(12): r.eo[i]=a.eo[r.ep[i]]
        return r
    def key(s): return tuple(s.cp+s.co+s.ep+s.eo)
B={}
B['U']=C([UBR,URF,UFL,ULB,DFR,DLF,DBL,DRB],None,[UB,UR,UF,UL,DR,DF,DL,DB,FR,FL,BL,BR],None)
B['R']=C([DFR,UFL,ULB,URF,DRB,DLF,DBL,UBR],[2,0,0,1,1,0,0,2],[FR,UF,UL,UB,BR,DF,DL,DB,DR,FL,BL,UR],None)
B['F']=C([UFL,DLF,ULB,UBR,URF,DFR,DBL,DRB],[1,2,0,0,2,1,0,0],[UR,FL,UL,UB,DR,FR,DL,DB,UF,DF,BL,BR],[0,1,0,0,0,1,0,0,1,1,0,0])
B['D']=C([URF,UFL,ULB,UBR,DLF,DBL,DRB,DFR],None,[UR,UF,UL,UB,DF,DL,DB,DR,FR,FL,BL,BR],None)
B['L']=C([URF,ULB,DBL,UBR,DFR,UFL,DLF,DRB],[0,1,2,0,0,2,1,0],[UR,UF,BL,UB,DR,DF,FL,DB,FR,UL,DL,BR],None)
B['B']=C([URF,UFL,UBR,DRB,DFR,DLF,ULB,DBL],[0,0,1,2,0,0,2,1],[UR,UF,UL,BR,DR,DF,DL,BL,FR,FL,UB,DB],[0,0,0,1,0,0,0,1,0,0,1,1])
M={}
for f,m in B.items():
    M[f]=m; M[f+'2']=m*m; M[f+"'"]=m*m*m
def seq(s): return [t for t in s.replace('(',' ').replace(')',' ').split()]
def apply(c,s):
    for t in seq(s): c=c*M[t]
    return c
def state(s): return apply(C(),s)
def invseq(s): 
    out=[]
    for t in reversed(seq(s)):
        out.append(t if t.endswith('2') else (t[0] if t.endswith("'") else t+"'"))
    return ' '.join(out)
# facelets
CF=[('U9','R1','F3'),('U7','F1','L3'),('U1','L1','B3'),('U3','B1','R3'),('D3','F9','R7'),('D1','L9','F7'),('D7','B9','L7'),('D9','R9','B7')]
CC=[('U','R','F'),('U','F','L'),('U','L','B'),('U','B','R'),('D','F','R'),('D','L','F'),('D','B','L'),('D','R','B')]
EF=[('U6','R2'),('U8','F2'),('U4','L2'),('U2','B2'),('D6','R8'),('D2','F8'),('D4','L8'),('D8','B8'),('F6','R4'),('F4','L6'),('B6','L4'),('B4','R6')]
EC=[('U','R'),('U','F'),('U','L'),('U','B'),('D','R'),('D','F'),('D','L'),('D','B'),('F','R'),('F','L'),('B','L'),('B','R')]
def facelets(c):
    f={}
    for p in range(8):
        for k in range(3): f[CF[p][(k+c.co[p])%3]]=CC[c.cp[p]][k]
    for p in range(12):
        for k in range(2): f[EF[p][(k+c.eo[p])%2]]=EC[c.ep[p]][k]
    return f
