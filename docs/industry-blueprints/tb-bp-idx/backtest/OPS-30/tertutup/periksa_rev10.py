"""Revisi 10 (R-a03), paket OPS-30: membuktikan semua sel keluaran mesin sama sebelum dan sesudah revisi, dan mengapa.
Hanya membaca berkas; mesin hitung tidak dijalankan. Keluar dengan galat bila ada yang tidak cocok."""
import csv
from fractions import Fraction as F
K = 'OPS-30'; D = f'/home/claude/backtest/{K}/'
A, B = f'/tmp/dasar10/{K}/', f'/tmp/s7/f/{K}/'


def baca(p, kunci):
    d = {}
    for r in csv.DictReader(open(p, encoding='utf-8')):
        k = tuple(r[x] for x in kunci); assert k not in d, k
        d[k] = r['nilai']
    return d


gagal = 0
for f, kunci in (('hasil.csv', ('id', 'indeks', 'periode')), ('tb_akhir.csv', ('akun', 'periode'))):
    a, b = baca(A + f, kunci), baca(B + f, kunci)
    beda = [k for k in a.keys() | b.keys() if a.get(k) != b.get(k)]
    gagal += len(beda)
    print(f'{f}: {len(a)} sel sebelum, {len(b)} sesudah, {len(beda)} beda', beda[:5])
H = baca(B + 'hasil.csv', ('id', 'indeks', 'periode'))
PER = sorted({k[2] for k in H if k[0] == 'L2.E1.TRIP'})
JT = {}   # jam awak per trip dari masukan
for r in csv.DictReader(open(D + 'masukan/isian.csv', encoding='utf-8')):
    if r['id'] == f'L3.{K.replace("-", "")}.JAM_TRIP': JT[(r['indeks'], r['periode'])] = F(r['nilai'])


def jt(ix, t): return JT[(ix, t)] if (ix, t) in JT else JT[(ix, '*')]


for t in PER:
    ditangani = sum(F(x) for (i, ix, q), x in H.items() if i == 'L2.E1.UNIT_AKTIVITAS' and q == t and 's=muat dan kirim' in ix.split('|'))
    terkirim = sum(F(x) for (i, ix, q), x in H.items() if i == 'L2.E1.UNIT_KANAL' and q == t)
    trip = sum(F(x) * jt(ix, t) for (i, ix, q), x in H.items() if i == 'L2.E1.TRIP' and q == t)
    jo = F(H[('L2.E1.JAM_ORANG', 's=muat dan kirim', t)])
    ok = abs(ditangani - terkirim) < F(1, 10**9) and abs(trip - jo) < F(1, 10**9) and ditangani > 0
    gagal += not ok
    print(f'{t}: unit ditangani {float(ditangani):.4f} = unit terkirim {float(terkirim):.4f}; jam orang muat dan kirim {float(jo):.6f} = trip x jam {float(trip):.6f}: {"cocok" if ok else "BEDA"}')
REG = {}
for f in ('registry-L1.csv', 'registry-L2-E1.csv', 'registry-L2-IF.csv', f'registry-L3-{K}.csv'):
    for r in csv.DictReader(open(D + 'paket/' + f, encoding='utf-8')): REG[r['id']] = r['rumus']
M = list(csv.DictReader(open(D + 'tertutup/MUTASI.csv', encoding='utf-8')))
lepas = [m['nama'] for m in M if REG[m['id']].count(m['lama']) < 1 or REG[m['id']].replace(m['lama'], m['baru'], 1) == REG[m['id']]]
gagal += len(lepas)
print(f'mutasi terpasang: {len(M) - len(lepas)} dari {len(M)}; lepas: {lepas}')
print('HASIL:', 'semua cocok' if not gagal else f'{gagal} masalah')
raise SystemExit(bool(gagal))
