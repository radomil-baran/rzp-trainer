import sys
exec(open('/home/claude/htr/rec/d4n.py').read().split("print('---')")[0].replace("S=sys.argv[1]","S='D5'"))
def prs(b): return ''.join('S' if rel(b,c,e) else 'O' for c,e in r['pairs'])
OTHER={}
for c_,es_ in r['sq']:
    for e_ in es_:
        oc=[x for x in ADJ if x[0]==e_[0] and x!=c_ and e_ in ADJ[x]][0]
        OTHER[e_]=(efc(e_),side(oc,efc(e_)[0]))
def minfo(b):
    out=[]
    for c,es in r['sq']:
        st=[rel(b,c,e) for e in es]
        if sum(st)==1:
            bad=[e for e,x in zip(es,st) if not x][0]; e_,co=OTHER[bad]
            out.append((bad,'s' if b[e_]==b[co] else 'o'))
    return tuple(out)
print('pairs',r['pairs'])
for i in sorted(B,key=lambda i:O[i]):
    print(i,O[i],'tw',TW[i],sorted({(sqc(b),prs(b)[:2],prs(b)[2:],minfo(b)) for b in B[i]}))
print('=== groups')
g=collections.defaultdict(list)
for i in B:
    (q,pu,pd,mi),=list({(sqc(b),prs(b)[:2],prs(b)[2:],minfo(b)) for b in B[i]})
    Mi=0 if q[0]=='M' else 1
    pm,pn=(pu,pd) if Mi==0 else (pd,pu)
    nm=pn.count('S'); mm=pm.count('S')
    col=str(nm) if nm!=1 else f"1/{mm}"
    g[(q,col)].append((O[i],mi[0][1]))
for k in sorted(g): print(k,sorted(g[k]))
import json
ROWL={'MS':'S','OM':'M/O','SM':'M/S','MO':'O'}
cells={}; rc={}
for i in B:
    (q,pu,pd,mi),=list({(sqc(b),prs(b)[:2],prs(b)[2:],minfo(b)) for b in B[i]})
    nd,nu=pd.count('S'),pu.count('S'); col=str(nd) if nd!=1 else f"1/{nu}"
    rk=ROWL[q]; au=mi[0][1]
    cells.setdefault(rk+'|'+col,[]).append({'n':'auf '+au,'c':[i]}); rc[str(i)]=[f"D square {rk} · pairs {col} · auf {au}",'system']
for k,v in cells.items():
    v.sort(key=lambda e:(O[e['c'][0]],e['n'])); assert len(v)==2 and v[0]['n']!=v[1]['n']
HIS={'S|2':(4,5),'S|0':(7,8),'S|1/2':(6,6),'S|1/0':(5,6),'M/O|2':(5,6),'M/O|0':(7,7),'M/O|1/2':(8,8),'M/O|1/0':(6,7),'M/S|2':(6,6),'M/S|0':(7,8),'M/S|1/2':(6,7),'M/S|1/0':(8,8),'O|2':(7,8),'O|0':(6,7),'O|1/2':(7,8),'O|1/0':(7,7)}
for k,v in HIS.items(): assert tuple(sorted(O[e['c'][0]] for e in cells[k]))==v,k
Pj='/home/claude/rzp-trainer/data/htr_rec.json'; R=json.load(open(Pj))
R['shapes']['D5']={'full':True,'sys':'d5','tables':[{'t':'D square (U square) × solved pairs (D, then U)','rows':['S','M/O','M/S','O'],'cols':['2','0','1/2','1/0'],'cells':cells}]}
R['rc'].update(rc); R['leg']['D5']=['kwadrat jest S/O/M i potem góra dla S,O jest zawsze M, a dla M jest O/S i potem ile parek. Auf to jak tam gdzie jest M krawędź ma się do rogu obok.']
json.dump(R,open(Pj,'w'),ensure_ascii=False,separators=(',',':')); print('ok')
