exec(open('/home/claude/htr/rec/pres.py').read())
PS=pickle.load(open('ps.pkl','rb'))
d=json.load(open('/home/claude/rzp-trainer/data/htr.json'))
cases=d['cases']; SH=d['shapes']
pat2id={}
for c in cases:
    for b in PS[c['id']]: pat2id[''.join('1' if b[n] else '0' for n in NAMES if n not in ER)]=c['id']
def idof(setup,s):
    for b in presentations(setup):
        if udpat(b)==SH[s]:
            k=''.join('1' if b[n] else '0' for n in NAMES if n not in ER)
            if k in pat2id: return pat2id[k]
TW={}
for c in cases:
    TW[c['id']]=idof('U2 '+c['setup'],c['s'])
pickle.dump(TW,open('twins.pkl','wb'))
O={c['id']:c['o'] for c in cases}; S={c['id']:c['s'] for c in cases}
by=collections.defaultdict(lambda:[0,0])
diffs=collections.Counter()
for i,j in TW.items():
    assert S[j]==S[i]
    by[S[i]][0 if i==j else 1]+=1
    if i<j: diffs[abs(O[i]-O[j])]+=1
for s in sorted(by,key=lambda s:(s[0],int(s[1:]))): print(s,'self',by[s][0],'paired',by[s][1])
print('opt diff in pairs',diffs)
