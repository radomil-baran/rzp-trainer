exec(open('/home/claude/htr/rec/d2c.py').read().split("data={}")[0])
import itertools
CL=['s','H','perp','par']
def T(lst): return {k:v for k,v in lst}
HIS={
'D2':{'ss':[('s','s',[6,7],'opp'),('s','par',[6,6],''),('H','H',[9,9],''),('H','perp',[8,9],'same'),('perp','perp',[9,9],''),('par','par',[6,7],'opp')],
      'so':[('s','H',[6,7],'op'),('s','perp',[7,8],'op'),('H','s',[6,7],'same'),('H','par',[7,8],'op'),('perp','s',[7,8],'op'),('perp','par',[6,7],'same'),('par','H',[7,8],'op'),('par','perp',[6,7],'op')],
      'oo':[('s','s',[9,9],''),('s','par',[8,9],'same'),('H','H',[8,9],'op'),('H','perp',[8,8],''),('perp','perp',[8,9],'op'),('par','par',[9,9],'')]},
'D7':{'ss':[('s','s',[6,7],'opp'),('s','par',[6,6],''),('H','H',[9,9],''),('H','perp',[8,9],'same'),('perp','perp',[9,9],''),('par','par',[6,7],'opp')],
      'so':[('s','H',[6,7],'op'),('s','perp',[7,8],'op'),('H','s',[6,7],'same'),('H','par',[7,8],'op'),('perp','s',[7,8],'op'),('perp','par',[6,7],'same'),('par','H',[7,8],'op'),('par','perp',[6,7],'op')],
      'oo':[('s','s',[9,9],''),('s','par',[8,9],'same'),('H','H',[8,9],'op'),('H','perp',[8,8],''),('perp','perp',[8,9],'op'),('par','par',[9,9],'op')]}}
EX={'D2':[("F2 R' L' B2 R L",('ss','s','s')),("F2 R L B2 R L",('ss','par','par')),("R2 U2 F2 L2 B2 L2",('so','s','H')),("L2 D2 L2 F2 R2 B2 R2",('so','s','perp')),
    ("L2 B2 L2 F2 U2 R2",('so','H','s')),("R2 B2 R2 F2 R2 U2 R2",('so','H','par')),("R2 F2 L2 B2 L2 U2 R2",('so','perp','s')),("R2 F2 L2 B2 D2 L2",('so','perp','par')),
    ("L2 D2 R2 B2 L2 F2 R2",('so','par','H')),("L2 D2 B2 L2 F2 R2",('so','par','perp')),("R' L' B2 R' L F2",('ss','s','par'))],
'D7':[("F2 R' L' F2 R L",('ss','s','s')),("F2 R' L F2 R L",('ss','s','par')),("B2 R L B2 R L",('ss','par','par')),("F2 U2 R2 F2 R2 F2",('so','s','H')),
    ("L2 D2 R2 B2 R2 B2 R2",('so','s','perp')),("F2 R2 F2 R2 U2 F2",('so','H','s')),("F2 L2 B2 L2 B2 U2 F2",('so','H','par')),("F2 R2 F2 R2 F2 U2 F2",('so','perp','s')),
    ("F2 L2 B2 L2 U2 F2",('so','perp','par')),("L2 U2 L2 F2 R2 F2 R2",('so','par','H')),("B2 U2 R2 F2 R2 B2",('so','par','perp'))]}
def edgeside(b,s,L):
    pat=SH[s]; p9=pat[:9] if L=='U' else pat[9:]
    c,e=uniq_dom(p9,L); return efc(e)
def stripfeat_pres(b,s,cls,dmap):
    u=lay3(b,s,'U'); d=lay3(b,s,'D')
    du=dmap[d]; cu,cd=cls[u[1]],cls[du[1]]
    au='same' if b[edgeside(b,s,'U')]==b[edgeside(b,s,'D')] else 'op'
    if u[0]==d[0]: k=('ss' if u[0]=='s' else 'oo',)+tuple(sorted([cu,cd],key=CL.index))
    else: k=('so',cu,cd) if u[0]=='s' else ('so',cd,cu)
    return k,au
def learn(s):
    data={}
    for c in cases:
        if c['s']!=s: continue
        data[c['id']]={(lay3(b,s,'U'),lay3(b,s,'D')) for b in PS[c['id']]}
    dmap={}
    for v in data.values():
        if len(v)==2:
            (u1,d1),(u2,d2)=sorted(v); dmap[d1]=u2; dmap[d2]=u1
    Uk=sorted({u[1] for v in data.values() for u,d in v}|{x[1] for x in dmap.values()})
    his={}
    for t,lst in HIS[s].items():
        for r,c_,v,_ in lst:
            k=(t,r,c_) if t=='so' else (t,)+tuple(sorted([r,c_],key=CL.index))
            his[k]=sorted(v)
    good=[]
    for assign in itertools.product(range(4),repeat=len(Uk)):
        cls={k:CL[a] for k,a in zip(Uk,assign)}
        cell=collections.defaultdict(list); bad=False
        for cid,v in data.items():
            ks=set()
            for u,d in v:
                if d not in dmap: bad=True;break
                du=dmap[d]; cu,cd=cls[u[1]],cls[du[1]]
                if u[0]==d[0]: k=('ss' if u[0]=='s' else 'oo',)+tuple(sorted([cu,cd],key=CL.index))
                else: k=('so',cu,cd) if u[0]=='s' else ('so',cd,cu)
                ks.add(k)
            if bad or len(ks)>1: bad=True;break
            cell[ks.pop()].append(O[cid])
        if not bad and {k:sorted(v) for k,v in cell.items()}==his: good.append(cls)
    # pick by examples
    best=None
    for cls in good:
        ok=0
        for a,exp in EX[s]:
            ks={stripfeat_pres(b,s,cls,dmap)[0] for b in presentations(invseq(a)) if udpat(b)==SH[s]}
            if ks=={exp}: ok+=1
        if best is None or ok>best[0]: best=(ok,cls)
    return len(good),best,dmap
if __name__=='__main__':
    for s in ['D2','D7']:
        n,best,dmap=learn(s); print(s,'consistent',n,'examples ok',best[0],len(EX[s]))
        cls=best[1]
        # auf check vs his tags
        rows=collections.defaultdict(list)
        for c in cases:
            if c['s']!=s: continue
            ks={stripfeat_pres(b,s,cls,dmap) for b in PS[c['id']]}
            assert len(ks)==1,ks
            k,au=ks.pop(); rows[k].append((O[c['id']],au,c['id']))
        for t,lst in HIS[s].items():
            for r,c_,v,tag in lst:
                k=(t,r,c_) if t=='so' else (t,)+tuple(sorted([r,c_],key=CL.index))
                got=sorted(rows[k])
                print(' ',k,v,tag,'| ours',got)
def build_strips(s):
    n,best,dmap=learn(s); cls=best[1]
    tabs={'ss':{},'so':{},'oo':{}}
    for c in cases:
        if c['s']!=s: continue
        ks={stripfeat_pres(b,s,cls,dmap) for b in PS[c['id']]}
        assert len(ks)==1
        (t,r,col),au=ks.pop()
        au={'same':'op','op':'same'}[au]   # matches the sheet's convention
        tabs[t].setdefault(r+'|'+col,[]).append({'n':'auf '+au,'c':[c['id']]})
    out=[]
    for t,title in (('ss','s/s'),('so','s/op'),('oo','op/op')):
        out.append({'t':title,'pre':'half-strips ','rows':CL,'cols':CL,'cells':tabs[t],'full':t=='so'})
    return out
