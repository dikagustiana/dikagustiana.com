import csv
from fractions import Fraction as F
B='/home/claude/backtest/PRD-47/'; L='/home/claude/skenario_prd47/kunci/lama9/'
rd=lambda p:list(csv.reader(open(p,encoding='utf-8')))[1:]
for f in ('kunci.csv','kunci_rinci.csv'):
    a=rd(L+f); b=rd(B+f); assert [r[:-1] for r in a]==[r[:-1] for r in b]
    d=[(r[:-1],q[-1],r[-1],F(r[-1])-F(q[-1])) for q,r in zip(a,b) if q[-1]!=r[-1]]
    print('##',f,len(d),'baris berubah; bulan',sorted({x[0][-1] for x in d}))
    for x in d: print('|'.join(x[0]),x[1],x[2],float(x[3]))
