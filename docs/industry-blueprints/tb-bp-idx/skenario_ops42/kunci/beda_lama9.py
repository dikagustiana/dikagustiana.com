import csv,sys
lama,baru=sys.argv[1],sys.argv[2]
for f,nk in (('kunci.csv',2),('kunci_rinci.csv',3)):
    A={tuple(r[:nk]):r[nk] for r in list(csv.reader(open(f'{lama}/{f}')))[1:]}
    B={tuple(r[:nk]):r[nk] for r in list(csv.reader(open(f'{baru}/{f}')))[1:]}
    print(f,'baris',len(A),len(B),'kunci baris sama',A.keys()==B.keys(),'urutan sama',list(A)==list(B))
    d={}
    for k in B:
        if A.get(k)!=B[k]: d.setdefault(k[:-1],{})[k[-1]]=float(B[k])-float(A[k])
    for k,v in d.items(): print('|'.join(k),{t:round(x,6) if nk==3 else int(x) for t,x in v.items()})
