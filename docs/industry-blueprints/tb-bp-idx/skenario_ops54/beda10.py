import csv
L='/home/claude/skenario_ops54/lama/'; B='/home/claude/backtest/OPS-54/'
T=['2027-01','2027-02','2027-03']
def rd(p,k): return {tuple(r[c] for c in k)+(r['periode'],): float(r['nilai']) for r in csv.DictReader(open(p,encoding='utf-8'))}
for f,k in (('kunci.csv',['pos']),('kunci_rinci.csv',['id','indeks'])):
    a,b=rd(L+f,k),rd(B+f,k); ks=dict.fromkeys(x[:-1] for x in list(a)+list(b)); print('##',f)
    for x in ks:
        va=[a.get(x+(t,)) for t in T]; vb=[b.get(x+(t,)) for t in T]
        if va==vb: continue
        n=' '.join(y for y in x if y)
        if va[0] is None: print('| BARU',n,'|',' / '.join(f'{v:,.2f}' for v in vb))
        elif vb[0] is None: print('| HAPUS',n,'|',' / '.join(f'{v:,.2f}' for v in va))
        else: print('|',n,'|',' / '.join(f'{q-p:+,.2f}' for p,q in zip(va,vb)))
