import sys,json,csv,openpyxl
x,peta,hasil=sys.argv[1:4]; kunci=sys.argv[4] if len(sys.argv)>4 else None
wb=openpyxl.load_workbook(x,data_only=True); P=json.load(open(peta))
H={}
for r in csv.DictReader(open(hasil)): H.setdefault(r['id']+'|'+r['indeks'],[]).append((r['periode'],r['nilai']))
n=ok=0;bad=[];tanpa=[]
for k,(sh,r,j) in P.items():
    if k not in H: tanpa.append(k); continue
    for t,(p,v) in enumerate(sorted(H[k])):
        c=wb[sh].cell(r,4 if j=='tetap' else 5+t).value
        if hasattr(c,'year'): c=f'{c.year}-{c.month:02d}'
        n+=1
        try: a,b=float(c or 0),float(v or 0); s=abs(a-b)<=max(1e-6,1e-9*abs(b)) 
        except: a,b=c,v; s=str(c)==str(v)
        if s: ok+=1
        else: bad.append((k,p,a,b,sh,r))
print('mesin: cocok',ok,'dari',n,'| baris di luar mesin',len(tanpa))
for b in bad[:25]: print(b)
if kunci:
    n=ok=0; luar=[]
    for r in csv.DictReader(open(kunci)):
        if r['pos'].startswith('AKUN:'): continue
        k=r['pos']+'|'
        if k not in P: luar.append(r['pos']); continue
        sh,rw,j=P[k]; c=wb[sh].cell(rw,4+int(r['periode'][5:])).value; n+=1
        if abs(float(c or 0)-float(r['nilai']))<=1: ok+=1
        else: print('KUNCI',r,c)
    print('kunci: cocok',ok,'dari',n,'| tidak ditampilkan:',sorted(set(luar)))
ws=wb['Cek']; print([(c.value) for c in ws['A'] if c.value],[ws.cell(r,4).value for r in range(ws.max_row-1,ws.max_row+1)])
