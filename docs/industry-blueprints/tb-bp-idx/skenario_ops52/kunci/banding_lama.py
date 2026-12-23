import csv
L='/home/claude/skenario_ops52/kunci/lama/'; B='/home/claude/backtest/OPS-52/'
for f,n in (('kunci.csv',1),('kunci_rinci.csv',2)):
    a,b=[{tuple(r[:-1]):float(r[-1]) for r in list(csv.reader(open(d+f)))[1:]} for d in (L,B)]
    ids={}
    for k in {**a,**b}: ids.setdefault(k[:n],{})[k[-1]]=(b[k]-a.get(k,0) if k in b else 'hilang') if k in a else ('baru',b[k])
    for i,v in ids.items():
        if any(x!=0 for x in v.values()): print(i,list(v.values()))
