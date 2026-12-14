exec(open('/home/claude/htr/rec/sqgen.py').read().replace("if __name__=='__main__':","if False:"))
S='D3'
cs=[c for c in cases if c['s']==S]
P={c['id']:pres_all(c['setup']) for c in cs}
pats=collections.Counter()
for i in P:
    for p in {pattern(b) for b in P[i]}: pats[p]+=1
for p,n in pats.most_common(8):
    t=dict(zip(grid('U')+grid('D'),p)); print(n,[''.join(t[grid('U')[r*3+c]] for c in range(3)) for r in range(3)],[''.join(t[grid('D')[r*3+c]] for c in range(3)) for r in range(3)])
print(SH['D3'])
def tri(a,b_,c): return 'B' if a==b_==c else 'H' if a==c else 'P' if a==b_ else 'p'
fam={}
pl=[p for p,_ in pats.most_common(4)]
for i in P:
    ps={pattern(b) for b in P[i]}; fam[i]=tuple(sorted(pl.index(p) for p in ps))
print(collections.Counter(fam.values()))
for f in sorted(set(fam.values())):
    h=pl[f[0]]; print('== family',f,'hold',h)
    for i in sorted([i for i in P if fam[i]==f],key=lambda i:O[i]):
        out={(''.join(tri(b[F+'1'],b[F+'2'],b[F+'3']) for F in 'FRBL'),''.join(tri(b[F+'7'],b[F+'8'],b[F+'9']) for F in 'FRBL')) for b in P[i] if pattern(b)==h}
        print(i,O[i],'tw',TW[i],sorted(out))
print('=== features')
def lay(b,L):
    r=[F+str(i) for F in 'FB' for i in ((1,2,3) if L=='U' else (7,8,9))]
    fb=tri(*(b[x] for x in (('F1','F2','F3') if L=='U' else ('F7','F8','F9'))))
    rr=tri(*(b[x] for x in (('R1','R2','R3') if L=='U' else ('R7','R8','R9'))))
    return ('bar' if fb=='B' else 'headl'), ('front' if rr=='P' else 'back')
def key(b):
    if tri(b['F1'],b['F2'],b['F3']) in 'Pp': return None
    u,d=lay(b,'U'),lay(b,'D')
    if u[0]!=d[0] and u[0]!='bar': return None
    row={('bar','bar'):'bar/bar',('headl','headl'):'headl/headl'}.get((u[0],d[0]),'bar/headl')
    al='aligned' if u[1]==d[1] else 'not aligned'
    return row,al,u[1]
res={}
for f in sorted(set(fam.values())):
    hs=[pl[f[0]],pl[f[1]]]; cells=collections.defaultdict(set)
    for i in [i for i in P if fam[i]==f]:
        ks={(pattern(b),)+key(b) for b in P[i] if pattern(b) in hs and key(b)}
        for k in ks: cells[k].add(i)
    print('family',f,collections.Counter(k[0] for k in cells))
    for k in sorted(cells): print('  ',k,sorted((O[i],i) for i in cells[k]))
import json
tabs=[]; rc={}
for f,title in (((0,1),'off edges at F and B'),((2,3),'off edges at L and R')):
    hs=[pl[f[0]],pl[f[1]]]; cells={}
    for i in [i for i in P if fam[i]==f]:
        ks={key(b) for b in P[i] if pattern(b) in hs and key(b)}
        rows={k[0] for k in ks}; als={k[1] for k in ks}; assert len(rows)==1 and len(als)==1
        r_,a_=rows.pop(),als.pop(); dirs={k[2] for k in ks}
        n='' if len(dirs)==2 else 'U pair '+dirs.pop()
        cells.setdefault(r_+'|'+a_,[]).append({'n':n,'c':[i]})
        rc[str(i)]=[f"{title} · {r_} · {a_}"+(' · '+n if n else ''),'system']
    for k,v in cells.items():
        v.sort(key=lambda e:e['n']); assert len({e['n'] for e in v})==len(v),k
    tabs.append({'t':title,'rows':['bar/bar','bar/headl','headl/headl'],'cols':['aligned','not aligned'],'cells':cells})
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(Pj))
R['shapes']['D3']={'full':True,'sys':'d3','tables':tabs}; R['rc'].update(rc)
json.dump(R,open(Pj,'w'),ensure_ascii=False,separators=(',',':'))
for t in tabs: print(t['t'],{k:[(O[e['c'][0]],e['n']) for e in v] for k,v in t['cells'].items()})
