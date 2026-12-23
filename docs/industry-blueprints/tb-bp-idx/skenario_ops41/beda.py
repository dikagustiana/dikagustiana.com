import csv
L='/home/claude/skenario_ops41/lama/'; B='/home/claude/backtest/OPS-41/'
T=['2027-01','2027-02','2027-03']
for f,n in(('kunci.csv',1),('kunci_rinci.csv',2)):
    a,b=[{tuple(r[:-1]):float(r[-1]) for r in list(csv.reader(open(d+f)))[1:]} for d in(L,B)]
    assert list(a)==list(b)
    ks=[]
    for k in a:
        if k[:-1] not in ks: ks.append(k[:-1])
    print(f,'baris berubah',sum(a[k]!=b[k] for k in a))
    for k in ks:
        d=[b[k+(t,)]-a[k+(t,)] for t in T]
        if any(abs(x)>1e-9 for x in d): print('|','; '.join(k),'|',' | '.join(f'{x:,.0f}'.replace(',','.') for x in d),'|')
