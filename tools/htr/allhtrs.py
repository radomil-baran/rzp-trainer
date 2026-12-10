import csv,io,re,collections,json,pickle,sys
sys.path.insert(0,'/home/claude/cube')
exec(open('/home/claude/htr/rec/pres.py').read())
f=open('/mnt/user-data/uploads/b74e224a-All_HTRs_better').read()
sec=f.split('## Sheet name: All HTRs')[1].split('## Sheet name:')[0]
rows=list(csv.reader(io.StringIO(sec.strip())))
d=json.load(open('/home/claude/rzp-trainer/data/htr.json')); cases=d['cases']; SH=d['shapes']
PS=pickle.load(open('ps.pkl','rb'))
pat2id={}
for c in cases:
    for b in PS[c['id']]: pat2id[''.join('1' if b[n] else '0' for n in NAMES if n not in ER)]=c['id']
def idof(setup):
    for b in presentations(setup):
        k=''.join('1' if b[n] else '0' for n in NAMES if n not in ER)
        if k in pat2id: return pat2id[k]
MOV=re.compile(r"^[URFDLB](2|')?$")
def clean(a):
    a=a.split(' - ')[0].split('/')[0]
    a=re.sub(r'\(.*?\)','',a)
    t=[x for x in a.replace(',',' ').split() if MOV.match(x)]
    return ' '.join(t)
cur={}   # column index -> shape
out=collections.defaultdict(list)
shapeRE=re.compile(r'^[ABCD]\d{1,2}$')
for r in rows:
    hdr=[(i,x.strip()) for i,x in enumerate(r) if shapeRE.match(x.strip())]
    if hdr:
        for i,x in hdr: cur[i]=x
        continue
    starts=sorted(cur)
    for j,i in enumerate(starts):
        end=starts[j+1] if j+1<len(starts) else len(r)
        cells=r[i:end]
        # find length cell (pure int) and label after it
        for k,cv in enumerate(cells):
            if cv.strip().isdigit() and 0<int(cv)<=12 and k>0:
                lab=cells[k+1].strip() if k+1<len(cells) else ''
                algs=[clean(x) for x in cells[:k] if clean(x)]
                if algs: out[cur[i]].append((algs[-1],int(cv),lab))
                break
res={}
stats={}
for s,lst in out.items():
    ok=0;bad=0;rec=[]
    for a,L,lab in lst:
        cid=idof(invseq(a))
        if cid is None: bad+=1; continue
        cs=[c for c in cases if c['id']==cid][0]
        if cs['s']!=s: bad+=1; continue
        ok+=1; rec.append((cid,cs['o'],L,lab,a))
    res[s]=rec; stats[s]=(ok,bad)
pickle.dump(res,open('allhtrs.pkl','wb'))
for s in sorted(stats,key=lambda s:(s[0],int(s[1:]))): 
    n=len({x[0] for x in res[s]}); tot=sum(1 for c in cases if c['s']==s)
    print(s,'entries ok/bad',stats[s],'distinct cases',n,'/',tot)
