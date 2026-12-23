import csv
def L(p,n): return {tuple(r[:n]):float(r[n]) for r in list(csv.reader(open(p)))[1:]}
B='/home/claude/backtest/OPS-73/';O='/home/claude/skenario_ops73/kunci/lama9/'
a,b=L(O+'kunci.csv',2),L(B+'kunci.csv',2)
P=['2027-01','2027-02','2027-03']
print('hilang',set(a)-set(b))
for k in dict.fromkeys(x[0] for x in b):
    d=[b[k,p]-a.get((k,p),0) for p in P]
    if any(d) or (k,P[0]) not in a: print(k,[f'{x:,.0f}' for x in d],'BARU' if (k,P[0]) not in a else '')
a,b=L(O+'kunci_rinci.csv',3),L(B+'kunci_rinci.csv',3); print('rinci beda',[k for k in set(a)|set(b) if a.get(k)!=b.get(k)])
b=L(B+'kunci.csv',2)
for k in ['L1.15.TOTAL_ASET','L1.15.TOTAL_LIAB','L1.15.EKUITAS','L1.15.KAS','AKUN:PIUTANG','L1.15.LABA_BERSIH']: print(k,[f'{b[k,p]:,.0f}' for p in P])
