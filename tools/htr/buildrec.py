exec(open('/home/claude/htr/rec/fam1.py').read().split("for s in [")[0])
SH=d['shapes']
EU={0:'U8',1:'U6',2:'U2',3:'U4'}; ED={0:'D2',1:'D6',2:'D8',3:'D4'}
CODE_NAME={'BBBB':'s','BHBH':'2e','HHHH':'H','PPPP':'N','PpPp':'2c'}
def lname(seq): c=cyc(seq); return CODE_NAME.get(c,c)
def wrong_edges_in_holes(b,seq,E):
    # for a 2e layer: are the two H sides (wrong edges) on face holes?
    hs=[k for k in range(4) if seq[k]=='H']
    return all(not b[E[k]] for k in hs)
def case_feats(cid,s):
    vals=set()
    for b in PS[cid]:
        u,dd=seqs(b)
        lu,ld=lname(u),lname(dd)
        tag=[]
        if s in ('A3','B3'):
            for seq,E,ln in ((u,EU,lu),(dd,ED,ld)):
                if ln=='2e': tag.append('holes' if wrong_edges_in_holes(b,seq,E) else 'no-holes')
        al=aligned(u,dd)
        if s in ('A3','B3') and sorted([lu,ld])==['2c','N']:
            nseq,cseq,E=(u,dd,ED) if lu=='N' else (dd,u,EU)
            hl={cseq[k] for k in range(4) if not b[E[k]]}
            tag=['same way' if hl=={nseq[0]} else 'opposite way']
        vals.add((tuple(sorted([lu,ld])),al,tuple(sorted(tag))))
    return vals
FAM1={'A1','A7','B1','B7','A3','B3'}
ORDER=['s','2e','H','N','2c']
def ordkey(x): return (ORDER.index(x) if x in ORDER else 9, x)
REC={}
by=collections.defaultdict(list)
for c in cases: by[c['s']].append(c['id'])
for s,ids in by.items():
    rows=collections.OrderedDict()
    cells=collections.defaultdict(list)
    for cid in ids:
        v=case_feats(cid,s)
        (a,b_),al,tag=min(v)
        a,b_=sorted([a,b_],key=ordkey)
        diag=a in ('N','2c') or b_ in ('N','2c') if s in FAM1 else False
        sub='DIAG' if diag else ('SOL' if s in FAM1 else 'layers')
        note=''
        if a==b_ and a in ('2e',) : note='par' if al else 'perp'
        elif a==b_ and a in ('N','2c'): note='aligned' if al else 'not aligned'
        if tag and s in ('A3','B3'):
            t='/'.join(tag)
            if a==b_=='2e' and not al: pass
            elif 'way' in t: note='half-strips at holes '+t+' as N'
            else: note=(note+' ' if note else '')+('2e '+tag[0] if len(set(tag))==1 else t)
        cells[(sub,a,b_)].append((note,cid))
    # build tables
    tabs=collections.OrderedDict()
    for (sub,a,b_),lst in cells.items():
        T=tabs.setdefault(sub,{'rows':set(),'cols':set(),'cells':{}})
        T['rows'].add(a);T['cols'].add(b_)
        # group by note -> units (twin pairs)
        units=collections.OrderedDict()
        for note,cid in sorted(lst,key=lambda x:(x[0],O[x[1]])):
            u=min(cid,TW[cid])
            units.setdefault((note,u),[]).append(cid)
        ent=[]
        for (note,u),cs in units.items():
            cs=sorted(set(cs)|({TW[cs[0]]} if TW[cs[0]] in [x[1] for x in lst] else set()),key=lambda i:O[i])
            ent.append({'n':note,'c':cs})
        # dedupe units
        seen=set();ent2=[]
        for e in ent:
            k=tuple(e['c'])
            if k in seen: continue
            seen.add(k);ent2.append(e)
        T['cells'][a+'|'+b_]=ent2
    out=[]
    for sub,T in tabs.items():
        rows=sorted(T['rows']|T['cols'],key=ordkey)
        out.append({'t':sub,'rows':rows,'cols':rows,'cells':T['cells']})
    full = s in FAM1
    REC[s]={'full':full,'tables':out}
# report ambiguity
for s in sorted(REC,key=lambda s:(s[0],int(s[1:]))):
    amb=sum(1 for T in REC[s]['tables'] for v in T['cells'].values() if len({e['n'] for e in v})<len(v))
    print(s,'full' if REC[s]['full'] else 'draft','tables',len(REC[s]['tables']),'ambiguous cells',amb)
for s_,R in REC.items():
    for T in R['tables']:
        for k,v in T['cells'].items():
            if len({e['n'] for e in v})<len(v):
                for e in v: e['amb']=1
exec(open('/home/claude/htr/rec/sqrec.py').read().split("if __name__")[0])
exec(open('/home/claude/htr/rec/strips.py').read().split("if __name__")[0]+open('/home/claude/htr/rec/strips.py').read().split("print(' ',k,v,tag,'| ours',got)")[1])
exec(open('/home/claude/htr/rec/a2final.py').read().replace("print(","(lambda *a,**k:None)("))
REC['A2']={'full':True,'sys':'a2','tables':build_a2()}
for s_ in ['D2','D7']:
    REC[s_]={'full':True,'sys':'strips','tables':build_strips(s_)}
exec(open('/home/claude/htr/rec/c18b.py').read().split("for s in ['C18','C19']")[0]+open('/home/claude/htr/rec/c18b.py').read().split("print('  ',k,lab,[O[i] for i in ids_])")[1])
for s_ in ['C18','C19']:
    REC[s_]={'full':True,'sys':'squares','tables':build_sq18(s_)}
for s_ in ['D1','D4','D6','D8']:
    REC[s_]={'full':True,'sys':'squares','tables':build_sq(s_)}
json.dump(REC,open('/home/claude/htr/rec/rec.json','w'))
