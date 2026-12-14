import sys; sys.argv=['x','B5']
exec(open('/home/claude/htr/rec/a5.py').read().split("cands={")[0])
def show(b): return ' '.join(''.join('1' if b[f+str(i)] else '0' for i in (1,2,3,7,8,9)) for f in 'FRBL')
for i in (1183,1213,1160,1174):
    print(i,O[i]); [print('   ',show(b),key(b)) for b in B[i]]
ST=[f+str(i) for f in 'FRBL' for i in (1,2,3,7,8,9)]
two=[k for k,v in cells.items() if len(v)==2]
per={}
for k in two:
    v=cells[k]; ok=set()
    for x_,y_ in itertools.combinations(ST,2):
        vals=[{b[x_]==b[y_] for b in B[i] if key(b)==k} for i in v]
        if all(len(q)==1 for q in vals) and vals[0]!=vals[1]: ok.add((x_,y_))
    per[k]=ok; print(k,len(ok),sorted(ok)[:8])
use=[k for k in two if k[1] in ('MS','MO','MM')]
inter=set.intersection(*[per[k] for k in use])
print('M on U:',sorted(inter))
use2=[k for k in two if k[1] in ('SM','OM','MM')]
print('M on D:',sorted(set.intersection(*[per[k] for k in use2])))
