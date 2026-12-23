import csv
B='/home/claude/backtest/PRD-13/';L='/home/claude/skenario_prd13/kunci/lama9/'
def rd(p,n): return {tuple(r[:n]):float(r[n]) for r in list(csv.reader(open(p)))[1:]}
a,b=rd(L+'kunci.csv',2),rd(B+'kunci.csv',2); assert list(a)==list(b)
d={}
for k in b:
    if a[k]!=b[k]: d.setdefault(k[0],{})[k[1]]=(a[k],b[k])
T=['2027-01','2027-02','2027-03']
print('kunci baris berubah',sum(map(len,d.values())),'dari',len(b),'pos',len(d))
for k in d: print('| '+k+' | '+' | '.join(f"{b[k,t]-a[k,t]:+,.0f}".replace(',','.') for t in T)+' |')
a,b=rd(L+'kunci_rinci.csv',3),rd(B+'kunci_rinci.csv',3)
print('hanya lama',{k[0] for k in a if k not in b},'hanya baru',{k[0] for k in b if k not in a},len(a),len(b))
e={}
for k in b:
    o=a.get(k, a.get(('L3.PRD13.HARGA_BELI_KERING',)+k[1:]))
    if o!=b[k]: e.setdefault((k[0],k[1]),{})[k[2]]=b[k]-o
for k in e: print('| '+k[0]+' | '+k[1]+' | '+' | '.join(f"{e[k].get(t,0):+,.2f}" for t in T)+' |')
