# Banding kunci sekarang dengan salinan sebelum revisi 11 (lama10/).
import csv
B='/home/claude/backtest/PRD-66/'; L='/home/claude/skenario_prd66/kunci/lama10/'
for fn,n in (('kunci.csv',1),('kunci_rinci.csv',2)):
    a,b=[{tuple(r[:n+1]):float(r[-1]) for r in list(csv.reader(open(d+fn,encoding='utf-8')))[1:]} for d in (L,B)]
    print('==',fn,len(a),len(b),'hilang',set(a)-set(b))
    ks=[]
    for k in b:
        if k[:-1] not in ks: ks.append(k[:-1])
    nub=0
    for k in ks:
        d=[]
        for t in ('2027-01','2027-02','2027-03'):
            q=k+(t,); d.append('BARU %.2f'%b[q] if q not in a else '%.2f'%(b[q]-a[q]))
        if any(x not in('0.00','-0.00') for x in d): print('|'.join(k),*d,sep=' ; ')
        nub+=sum((k+(t,)) not in a or b[k+(t,)]!=a[k+(t,)] for t in ('2027-01','2027-02','2027-03'))
    print('baris berubah/baru',nub)
