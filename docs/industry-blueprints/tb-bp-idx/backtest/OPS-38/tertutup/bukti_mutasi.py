"""Untuk tiap mutasi di MUTASI.csv: hitung tangan dengan kebijakan yang diubah, lalu hitung sel POS-LAPORAN, akun TB, dan POS-RINCI yang berubah."""
import csv
import hitung_tangan as h
D = h.D
B = h.hitung(); TB0 = h.tb(B)
pl = [r['id'] for r in csv.DictReader(open(D + 'POS-LAPORAN.csv', encoding='utf-8'))]
pr = [r['id'] for r in csv.DictReader(open(D + 'POS-RINCI.csv', encoding='utf-8'))]
def beda(a, b): return abs(float(a) - float(b)) > max(0.5, 1e-9 * abs(float(b)))
for r in csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')):
    X = h.hitung(frozenset([r['nama']])); TBx = h.tb(X)
    nl = sum(beda(X[(i, '')][t], B[(i, '')][t]) for i in pl for t in h.T)
    nt = sum(beda(TBx[k], TB0[k]) for k in TB0)
    nr = sum(beda(X[k][t], B[k][t]) for k in B if k[0] in pr for t in h.T)
    na = sum(beda(X[k][t], B[k][t]) for k in B for t in h.T)
    print(f"{r['nama']:<52} lap {nl:3d}  tb {nt:3d}  rinci {nr:3d}  semua {na:4d}")
