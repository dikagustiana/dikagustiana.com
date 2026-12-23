exec(open('/home/claude/skenario_prd47/kunci/hitung.py').read())
q=rd(OUT+'/POS-SALDO.csv'); print(list(q[0]))
ag={}
for r in q:
    ak=[v for k,v in r.items() if 'akun' in k.lower() or 'tb' in k.lower()]
    v=sum(val for (i,_),val in SA.items() if i==r[list(r)[0]])
    if v: print(list(r.values()),float(v))
print({k:float(v) for k,v in TB0.items()})
for t in T: print(t,*(float(v) for v in (KC[t]['rab'][INF]*F(98,100),KC[t]['nka'][INF],KC[t]['eac'][INF],KC[t]['nke'][INF],R[t]['rv'],R[t]['rk'],R[t]['kas_pre'],R[t]['aset'],R[t]['liab']+R[t]['ek'],R[t]['kas'])))
