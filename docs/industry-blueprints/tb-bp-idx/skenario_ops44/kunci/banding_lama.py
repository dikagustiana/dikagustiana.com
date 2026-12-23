import csv
B='/home/claude/backtest/OPS-44/'; L='/home/claude/skenario_ops44/kunci/lama10/'
for f,n in (('kunci.csv',1),('kunci_rinci.csv',2)):
    a,b=[{tuple(r[:n]+[r[n]]):r[n+1] for r in list(csv.reader(open(p+f,encoding='utf-8')))[1:]} for p in (L,B)]
    ks=[]; 
    for k in b:
        if k[:-1] not in ks: ks.append(k[:-1])
    print('##',f,'hilang',set(a)-set(b),'baru',{k:b[k] for k in b if k not in a},'baris beda',sum(k in a and a[k]!=b[k] for k in b))
    T=['2027-01','2027-02','2027-03']
    for k in ks:
        if any((k+(t,)) in a and a[k+(t,)]!=b[k+(t,)] for t in T):
            print('|'.join(k), *[f"{float(b[k+(t,)])-float(a[k+(t,)]):+.6g}" if n==2 and abs(float(b[k+(t,)]))<10 else f"{float(b[k+(t,)])-float(a[k+(t,)]):+,.0f}" for t in T], '=> Feb',b[k+(T[1],)],'Mar',b[k+(T[2],)], sep=' ; ')
