import csv,io,re,json
f=open('/mnt/user-data/uploads/b74e224a-All_HTRs_better').read()
parts=re.split(r'^## Sheet name: (.+)$',f,flags=re.M)
LEG={}
for i in range(1,len(parts),2):
    name=parts[i].strip(); body=parts[i+1]
    if not re.match(r'^[ABCD]\d+$',name): continue
    rows=list(csv.reader(io.StringIO(body.strip())))
    texts=[]
    for r in rows:
        for j,cv in enumerate(r):
            if 'ozpoznanie' in cv or 'recog' in cv.lower():
                t=cv.strip()
                nxt=[x.strip() for x in r[j+1:j+3] if x.strip()]
                if re.fullmatch(r'(?i)rozpoznanie:?',t) and nxt: t=nxt[0]
                elif nxt and len(t)<40: t=t+' '+nxt[0]
                t=re.sub(r'(?i)^rozpoznanie:?\s*','',t).strip()
                if t and t not in texts: texts.append(t)
    LEG[name]=texts
json.dump(LEG,open('legend.json','w'),ensure_ascii=False,indent=0)
for k,v in LEG.items(): print(k,v)
