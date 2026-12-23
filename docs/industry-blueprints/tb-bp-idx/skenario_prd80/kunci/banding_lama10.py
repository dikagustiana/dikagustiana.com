# Membandingkan kunci baru dengan salinan lama10/.
import csv
O='/home/claude/backtest/PRD-80/'; L='/home/claude/skenario_prd80/kunci/lama10/'
def r(f): return {tuple(x[:-1]):float(x[-1]) for x in list(csv.reader(open(f,encoding='utf-8')))[1:]}
for f in ('kunci.csv','kunci_rinci.csv'):
    a,b=r(L+f),r(O+f); print('##',f,'lama',len(a),'baru',len(b),'hilang',sorted(set(a)-set(b)))
    ks=[]; [ks.append(k[:-1]) for k in b if k[:-1] not in ks]
    ub=[k for k in ks if any(a.get(k+(t,))!=b[k+(t,)] for t in ('2027-01','2027-02','2027-03'))]
    print('kelompok berubah',len(ub),'dari',len(ks))
    for k in ub: print('|'.join(k),*[('BARU ' if k+(t,) not in a else '')+f"{b[k+(t,)]:.6g} ({b[k+(t,)]-a.get(k+(t,),0):+,.4f})" if 'rinci' in f else f"{b[k+(t,)]:.0f} ({b[k+(t,)]-a.get(k+(t,),0):+,.0f})" for t in ('2027-01','2027-02','2027-03')],sep=' ; ')
    print('TETAP:',', '.join('|'.join(k) for k in ks if k not in ub))
