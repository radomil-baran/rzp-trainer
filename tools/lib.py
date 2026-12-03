import struct,itertools,collections
MV=[f+s for f in 'UDRLFB' for s in ('',"'",'2')]
raw=open(__import__('os').path.join(__import__('os').path.dirname(__file__),'tables.bin'),'rb').read()
def tab(off,n): return [list(struct.unpack_from('18H',raw,off+i*36)) for i in range(n)]
MCO=tab(0,2187); MEO=tab(2187*36,2048); ME=tab((2187+2048)*36,495)
PRE=[[]]+[[u] for u in ('U',"U'",'U2')]+[[d] for d in ('D',"D'",'D2')]+[[u,d] for u in ('U',"U'",'U2') for d in ('D',"D'",'D2')]
def kmove(k,m):
    co,e=divmod(k,495); j=MV.index(m); return MCO[co][j]*495+ME[e][j]
def kseq(k,s):
    for m in s: k=kmove(k,m)
    return k
def dec(s): return [MV[ord(c)-97] for c in s]
def load(fn):
    core={}
    for line in open(fn):
        p=line.rstrip('\n').split(':'); core[int(p[0])]=[dec(x) for x in p[1:]]
    return core
def mode1(core,k,maxl=7):
    out=[]
    for p in PRE:
        for c in core.get(kseq(k,p),[]):
            if len(p)+len(c)<=maxl: out.append(p+c)
    return out
def trig(s):
    for i,m in enumerate(s):
        if m[0] in 'RLFB' and not m.endswith('2'): return len(s)-i
    return 0
