exec(open('/home/claude/htr/rec/a2u.py').read().split("for k,v in sorted(table(")[0])
diag=[cid for cid in ids if all(headl(b,UR)==0 for b in PS[cid])]
for cid in sorted(diag,key=lambda c:(min(c,TW[c]),c)):
    print(cid,O[cid],'tw',TW[cid],len(PS[cid]))
    for b in PS[cid][:2]:
        print('    U',' '.join(ring(b,UR)[3*k:3*k+3] for k in range(4)),'  D',' '.join(''.join('s' if b[UtoD[n]] else 'o' for n in UR)[3*k:3*k+3] for k in range(4)))
