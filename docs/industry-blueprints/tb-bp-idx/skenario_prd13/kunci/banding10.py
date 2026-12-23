import csv,sys
k,P=sys.argv[1:]
B=f'/home/claude/backtest/{P}/';L=f'/home/claude/skenario_{k}/kunci/lama10/';T=['2027-01','2027-02','2027-03']
def rd(p,n): return {tuple(r[:n]):float(r[n]) for r in list(csv.reader(open(p)))[1:]}
f=lambda x,d:f'{x:+,.{d}f}'.replace(',','#').replace('.',',').replace('#','.')
for fn,n,d in (('kunci.csv',2,0),('kunci_rinci.csv',3,2)):
    a,b=rd(L+fn,n),rd(B+fn,n)
    print(fn,'baris',len(a),'->',len(b),'baru',sorted({x[0] for x in b if x not in a}),'hilang',{x[0] for x in a if x not in b})
    e={}
    for x in b:
        if x in a and a[x]!=b[x]: e.setdefault(x[:-1],{})[x[-1]]=b[x]-a[x]
    print('berubah',sum(map(len,e.values())),'baris',len({x[0] for x in e}),'pos')
    for x in e:
        dd=8 if 'NRV_MODEL' in x[0] else d
        print('| '+' | '.join(x)+' | '+' | '.join(f(e[x].get(t,0),dd) for t in T)+' |')
