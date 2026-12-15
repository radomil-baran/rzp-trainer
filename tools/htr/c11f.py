exec(open('c11d.py').read().split("DM={")[0])
import pres as PR
A6=json.load(open('/home/claude/rzp-trainer/data/htr.json'))['shapes']['A6']
# F2 sticker permutation: positions after F2 get stickers from before
src={}
for a,b_ in [('U7','D3'),('U8','D2'),('U9','D1'),('D1','U9'),('D2','U8'),('D3','U7'),
             ('L3','R7'),('L6','R4'),('L9','R1'),('R1','L9'),('R4','L6'),('R7','L3'),
             ('F1','F9'),('F2','F8'),('F3','F7'),('F4','F6'),('F6','F4'),('F7','F3'),('F8','F2'),('F9','F1')]:
    src[a]=b_
def f2(b):
    out=dict(b)
    for dst,s_ in src.items():
        v=b[s_]
        if dst[0]!=s_[0] and dst[0]!='F': v=not v
        out[dst]=v
    return out
c=Counter=collections.Counter(PR.udpat(f2(b)) for i in B for b in B[i])
print(c,'A6 SH',A6)
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
def feats(b):
    t=f2(b)
    return {'XU':tri(t['F1'],t['F2'],t['F3'])=='B','XD':tri(t['F7'],t['F8'],t['F9'])=='B',
            'YU':tri(t['R1'],t['R2'],t['R3'])=='B','YD':tri(t['R7'],t['R8'],t['R9'])=='B',
            'kU':t['F2']==t['L2'],'kD':t['F8']==t['R8'],
            'gb':tri(t['B1'],t['B2'],t['B3'])==tri(t['B9'],t['B8'],t['B7']),'auf':t['F2']==t['F8']}
ALL=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
pairs=list(itertools.combinations(ALL,2))
allb=[b for i in B for b in B[i]]
grp={'SOL':[i for i in B if B[i][0]['B1']==B[i][0]['B3']],'DIAG':[i for i in B if B[i][0]['B1']!=B[i][0]['B3']]}
sol=[b for i in grp['SOL'] for b in B[i]]; dia=[b for i in grp['DIAG'] for b in B[i]]
for fn,pool in [('XU',sol),('XD',sol),('YU',sol),('YD',sol),('kU',dia),('kD',dia),('gb',dia),('auf',allb)]:
    target=[feats(b)[fn] for b in pool]
    single=[p for p in pairs if all((b[p[0]]==b[p[1]])==t for b,t in zip(pool,target)) or all((b[p[0]]==b[p[1]])!=t for b,t in zip(pool,target))]
    print(fn,'single:',single[:8])
target=[feats(b)['gb'] for b in dia]
EQ=[p for p in pairs if all(len({b[p[0]]==b[p[1]] for b in B[i]})==1 for i in grp['DIAG'])]
res=[]
for p,q in itertools.combinations(EQ,2):
    v=[(b[p[0]]==b[p[1]])!=(b[q[0]]==b[q[1]]) for b in dia]
    if v==target or [not x for x in v]==target: res.append((p,q))
print('gb xor',len(res),res[:12])
print('---')
def single(pool,target):
    return [p for p in pairs if all(len({b[p[0]]==b[p[1]] for b in B[i]})==1 for i in B if B[i][0] in pool or True) and (all((b[p[0]]==b[p[1]])==t for b,t in zip(pool,target)) or all((b[p[0]]==b[p[1]])!=t for b,t in zip(pool,target)))]
same=[feats(b)['kU']==feats(b)['kD'] for b in dia]
print('kU==kD single',single(dia,same)[:10])
def xors(pool,target):
    r=[]
    for p,q in itertools.combinations(pairs,2):
        v=[(b[p[0]]==b[p[1]])!=(b[q[0]]==b[q[1]]) for b in pool]
        if v==target or [not x for x in v]==target: r.append((p,q))
    return r
r=xors(dia,same); print('kU==kD xor',len(r),[x for x in r if x[0][0][0]==x[0][1][0] and x[1][0][0]==x[1][1][0]][:15])
# good/bad from A6: pairs on hole sides. A6 top hole UB side B: B1,B2,B3 ; bottom hole side: B7,B8,B9 after F2 unchanged
gb=[tri(b['B1'],b['B2'],b['B3'])[0] for b in dia]
print('===')
UP=[f+str(i) for f in 'FRBL' for i in (1,2,3)]
mirror=lambda s:s[0]+str(int(s[1])+6)
for p in itertools.combinations(UP,2):
    q=(mirror(p[0]),mirror(p[1]))
    for neg in (0,1):
        ok=all(sorted([feats(b)['kU'],feats(b)['kD']])==sorted([(b[p[0]]==b[p[1]])^neg,(b[q[0]]==b[q[1]])^neg]) for b in dia)
        if ok: print('k count via',p,q,'neg',neg)
print('###')
TWm={i:TW[i] for i in B}
def cons(ids):
    return [p for p in pairs if all(len({b[p[0]]==b[p[1]] for b in B[i]})==1 for i in ids)]
def sep(ids,fs):
    cell=collections.defaultdict(set)
    for i in ids: cell[tuple(B[i][0][p[0]]==B[i][0][p[1]] for p in fs)].add(i)
    return all(len(v)==2 and TWm[min(v)]==max(v) for v in cell.values())
for g in ('DIAG','SOL'):
    ids=grp[g]; C=cons(ids)
    # same-layer only
    C1=[p for p in C if (p[0][1] in '123')==(p[1][1] in '123')]
    print(g,len(C),len(C1))
    for k in (2,3,4):
        found=[fs for fs in itertools.combinations(C1,k) if sep(ids,fs)]
        if found: print(k,len(found),found[:6]); break
print('@@@')
for g in ('DIAG','SOL'):
    ids=grp[g]; C=cons(ids)
    for k in (2,3):
        found=[fs for fs in itertools.combinations(C,k) if sep(ids,fs)]
        if found:
            nice=sorted(found,key=lambda fs:sum((p[0][1] in '123')!=(p[1][1] in '123') for p in fs))
            print(g,k,len(found),nice[:8]); break
print('&&&')
def direct(b):
    bar=lambda a,c,d: b[a]==b[c]==b[d]
    return {'XU':bar('F7','F8','F9'),'XD':bar('F1','F2','F3'),'YU':b['R2']==b['R3'],'YD':b['R8']==b['R9'],
            'kU':b['F8']==b['R2'],'kD':b['F2']==b['R8'],'auf':b['F2']==b['F8']}
bad=0
for i in B:
    pool=B[i]
    for b in pool:
        f,d=feats(b),direct(b)
        keys=['XU','XD','YU','YD','auf'] if i in grp['SOL'] else ['kU','kD','auf']
        for k in keys:
            if f[k]!=d[k]: bad+=1
print('mismatch',bad)
# also L side same as R?
print('YL==YR', all((b['L1']==b['L2'])==(b['R2']==b['R3']) for i in grp['SOL'] for b in B[i]))
print('YL2', all((b['L2']==b['L1'])==(b['R3']==b['R2']) for i in grp['SOL'] for b in B[i]))
print('%%%')
def key(i):
    b=B[i][0]; d=direct(b)
    if i in grp['SOL']:
        return ('SOL',tuple(sorted([(d['XU'],d['YU']),(d['XD'],d['YD'])])))
    gbv=(b['B1']==b['B2'])==(b['B7']==b['B8'])
    return ('DIAG',d['kU']+d['kD'],gbv)
for i in B: assert len({key(i)} | {key(i)})==1
cell=collections.defaultdict(list)
for i in B:
    ks={ (key(i)) }
    cell[key(i)].append(i)
print(all(len(v)==2 and TW[v[0]]==v[1] for v in cell.values()), {k:len(v) for k,v in cell.items()})
# key consistent across presentations?
def keyb(i,b):
    d=direct(b)
    if i in grp['SOL']: return tuple(sorted([(d['XU'],d['YU']),(d['XD'],d['YD'])]))
    return (d['kU']+d['kD'],(b['B1']==b['B2'])==(b['B7']==b['B8']))
print('consistent',all(len({keyb(i,b) for b in B[i]})==1 for i in B))
print('auf splits',all(len({direct(B[i][0])['auf'] for i in v})==2 for v in cell.values()))
print('auf consistent',all(len({direct(b)['auf'] for b in B[i]})==1 for i in B))
