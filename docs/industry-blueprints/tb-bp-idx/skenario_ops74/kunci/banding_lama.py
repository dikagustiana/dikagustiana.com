import csv
B='/home/claude/backtest/OPS-74/';L='/home/claude/skenario_ops74/kunci/lama9/'
def g(p,n): return {tuple(r[:n]):float(r[n]) for r in list(csv.reader(open(p)))[1:]}
for f,n in(('kunci.csv',2),('kunci_rinci.csv',3)):
    a,b=g(L+f,n),g(B+f,n); print('##',f)
    ks=dict.fromkeys(k[:-1] for k in list(b)+list(a))
    for k in ks:
        d=[]
        for t in('2027-01','2027-02','2027-03'):
            x,y=a.get(k+(t,)),b.get(k+(t,)); d.append('baru %s'%round(y) if x is None else 'hapus %s'%round(x) if y is None else round(y-x))
        if any(d): print('|'.join(k),d)
