"""Bantu penulis: baca hasil mesin yang sudah ada (tidak menjalankan mesin) untuk memeriksa bahwa cabang yang dimutasi bernilai."""
import csv, sys
from collections import defaultdict
H = defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1] + '/hasil.csv')):
    try: H[r['id']][(r['indeks'], r['periode'])] = float(r['nilai'])
    except ValueError: pass
P = ('2027-01', '2027-02', '2027-03')
def tot(i, p): return sum(v for (ix, pp), v in H[i].items() if pp == p)
for i in sys.argv[2:]:
    if i.startswith('+'):
        i = i[1:]
        for k, v in sorted(H[i].items()):
            if v: print('  ', i, k, round(v, 4))
    else:
        print(i, [round(tot(i, p), 2) for p in P])
