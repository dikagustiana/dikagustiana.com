# Membandingkan kunci revisi 10 dengan kunci lama (lama9/), untuk laporan perubahan. Tidak mengubah apa pun.
import csv
B='/home/claude/backtest/OPS-36/'; O='/home/claude/skenario_ops36/kunci/lama9/'
for f,nk in (('kunci.csv',1),('kunci_rinci.csv',2)):
    a={tuple(r[:nk+1]):float(r[-1]) for r in list(csv.reader(open(O+f)))[1:]}
    b={tuple(r[:nk+1]):float(r[-1]) for r in list(csv.reader(open(B+f)))[1:]}
    assert list(a)==list(b); d={}
    for k in a:
        if a[k]!=b[k]: d.setdefault(k[:nk],{})[k[nk]]=b[k]-a[k]
    print(f, len(a),'baris; berubah',sum(map(len,d.values())),'baris,',len(d),'pos')
    for k,v in d.items(): print('  ',' '.join(k),'|',' | '.join(f"{v.get(t,0):,.0f}" if nk==1 else f"{v.get(t,0):,.2f}" for t in ('2027-01','2027-02','2027-03')))
